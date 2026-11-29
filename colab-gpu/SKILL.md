---
name: colab-gpu
description: Run short heavy jobs (large-model inference, batch processing, Whisper, image generation) on Google Colab GPUs (T4, L4, A100, G4) from the CLI with the compute units of a Colab or Google AI subscription, and always tear the VM down afterwards. Covers install, owner-only OAuth, balance check, GPU choice by VRAM, ephemeral `colab run`, persistent sessions with ssh tunnels, capacity-vs-entitlement error triage, cost checks and mandatory teardown verification. Use when a task needs a GPU the local machines lack, or mentions Colab, compute units or renting a GPU.
allowed-tools: Bash
---

# Colab GPU from the CLI

Colab GPUs are paid for with compute units (CU) from your Colab or Google AI subscription. A VM
left running burns CU until it is stopped, so every run ends with the teardown check below.
Colab is not a server: assignment is not guaranteed, sessions are temporary, the disk is
wiped on stop. Use it for jobs of minutes to a few hours, never for a service.

Facts below were verified on macOS on 2026-11-29 with `google-colab-cli` 0.8.0, unless
marked third-party.

## Install

```bash
uv tool install google-colab-cli==0.8.0   # official org googlecolab/google-colab-cli -> ~/.local/bin/colab
~/.local/bin/colab version
```

Pinned to the version this skill was verified with; recheck the commands before upgrading.
Linux and macOS only.

## Auth: the human does it, never the agent

The first call (for example `colab usage`) prints a Google OAuth URL and waits for
`Enter the authorization code:` on stdin. Scopes: openid, userinfo.profile, userinfo.email,
cloud-platform, colaboratory, drive.file.

- Run non-interactively (background, piped) it fails with EOF, and the code printed by
  that run is useless: PKCE binds it to the process that exited.
- So ask the user to run `~/.local/bin/colab usage` in his own terminal, approve in the browser
  with the account that holds the Google AI subscription, and paste the code into that
  terminal. The code never goes into chat, and the agent never types it.
- After that, agent calls reuse the cached token.

## Preflight: balance and what is already running

```bash
C=~/.local/bin/colab
$C usage      # Current balance, Usage rate, Active assignments
$C sessions   # save this output: the baseline for the teardown check
```

`sessions` and `usage` are account-wide. Another agent or the user may have a VM up: never stop
a session this run did not create. Several 1-minute probes
on 2026-11-29 did not visibly move the balance.

## Pick the GPU by VRAM

Measured with `scripts/gpu_probe.py` (8192^3 matmul x20):

| `--gpu` | GPU memory | CPUs | RAM | Matmul | Notes |
|---|---|---|---|---|---|
| `T4` | 15 GB | 2 | 13 GiB | ~2 TFLOPS in bf16 (emulated) | Use fp16; the probe now does. Whisper, small models. |
| `L4` | 23 GB (24 GB card) | 12 | 53 GiB | ~40 TFLOPS bf16 | Default pick for 7-13B inference, SDXL, Whisper large. |
| `A100` | 40 GB (A100-SXM4-40GB) | 12 | 83 GiB | ~66 TFLOPS bf16 | 30B-class models in 4/8-bit, heavy batches. |
| `G4` | 96 GB (RTX PRO 6000 Blackwell) | - | - | - | Not obtained: 503 on 4 tries in a European morning. |
| `H100` | - | - | - | - | Rejected on the plan tested: quota or entitlement. |

Measured rates and workloads (2026-11-29, a Google AI Pro subscription; rate read from `colab usage`
while the VM was up): T4 1.24 CU/hr, L4 2.33 CU/hr, A100 8.16 CU/hr.
- A100: vLLM 0.34.0 + `Qwen/Qwen3.8-27B-FP8`, 300 synthetic 1.3K-token invoices -> 8-field
  JSON with schema-guided output: 41.3 docs/min, 300/300 valid JSON, 98.6% field accuracy.
  Cold start: install 80 s, 31 GB download in parallel, model load 199 s.
- T4: faster-whisper large-v3 int8_float16, batched (batch 16): 31x real time
  (sequential beam 5: 6.5x).
- L4: SDXL base 1.0 fp16 1024x1024, 30 steps: 4.9 images/min.

Take the smallest GPU whose memory fits the weights plus activations with headroom. T4 is
cheapest, but its 2 CPUs and 13 GiB RAM bottleneck data loading.

Third-party, not verified by us (github.com/alesha-pro/tools, `colab-g4-glm53`): G4 costs
about 10.05 CU/hr and H100 about 18.05 CU/hr; a G4 VM has about 176 GiB RAM, 48 vCPU and a
236 GB ephemeral `/content` disk; do not pass `--high-mem` with G4.

## Cost guard

- Before any run expected to exceed about an hour, or any G4/A100 run of unknown length,
  ask the user: GPU, expected hours, rate x hours, current balance. Use a rate already measured
  for that GPU (note it here when you measure one) or the third-party figure, labelled. With
  no rate known, ask for a short calibration run first.
- Apply the same gate to any job of unknown duration without a wall-clock cap in the script.
- To measure a rate: compare `colab usage` while the VM is up against the preflight rate;
  the difference is this VM only if the other assignments did not change (the figure is
  account-wide).

## Ephemeral job: `colab run` (preferred when the result fits stdout)

```bash
~/.local/bin/colab run -s "run-$(uuidgen | tr A-Z a-z | cut -c1-8)" --gpu L4 --timeout 600 job.py arg1 > out.txt
```

- = new VM + run the local script + stop, also when the script fails. Exit code propagates.
  `[colab] ...` messages go to stderr, the script's stdout to stdout, but an update banner
  can land on stdout too: frame machine-readable results (for example one line starting
  `RESULT ` per record) and parse only those lines.
- Only the script and its arguments are sent. Input files are not staged: the script must
  download its inputs itself, or use a persistent session with `colab upload`.
- The VM is gone as soon as the script returns, so results must be in stdout. Jobs that
  produce files go to a persistent session.
- `--timeout` is seconds **without output** before failing (default 30), not a wall clock.
  Print progress, or raise it. Enforce a wall-clock limit on the VM: run the heavy work as
  a subprocess with `subprocess.run([...], timeout=SECONDS, check=True)` so the script
  fails cleanly and the CLI still runs its teardown. Not `signal.alarm`, which can kill the
  kernel. Never kill the local `colab` process with a signal: the VM can survive it.
- Probe first when unsure what you will get: `colab run --gpu L4 --timeout 300 scripts/gpu_probe.py`.

## Persistent session (files, several steps, a server port)

Use a unique name, so an existing local session record is not overwritten, and stop only
when every step passed:

```bash
C=~/.local/bin/colab; S="job-$(uuidgen | tr A-Z a-z | cut -c1-8)"; OUT="./result-$S.jsonl"
$C new -s "$S" --gpu A100 || exit 1
$C log -s "$S" -t session_created   # note the endpoint: proof of ownership at teardown
if $C upload -s "$S" ./input.wav /content/input.wav \
   && $C exec -s "$S" --timeout 900 -f step1.py \
   && $C ssh -s "$S" -- 'test -f /content/out/DONE' </dev/null \
   && $C download -s "$S" /content/out/result.jsonl "$OUT" && test -s "$OUT"; then
  $C stop -s "$S"
else
  echo "FAILED: $S is still running (billing). Recover outputs or decide with the user, then colab stop -s $S"; exit 1
fi
```

- `exec` can print a Python exception and still exit 0. Have the job write a marker
  (`/content/out/DONE`) as its last step and check the marker, not the exit code.
- `exec --timeout` is also an idle-output limit: when it fires, the remote kernel may still
  be running the job. Check `colab status -s "$S"` and the marker before rerunning, or the
  job runs twice.
- `upload`/`download` errors can print a request URL that carries a runtime proxy token.
  Never quote those raw lines in chat or reports; summarize the HTTP status instead.
- On failure, retry the failed step a few times at most; the VM is billing meanwhile. If the
  output cannot be recovered within minutes, tell the user what will be lost, then stop.
- Write checkpoints during long jobs so a reclaimed VM loses minutes, not hours.

Tunnel a server port over ssh (the job's server listens on the VM; port 8080 is taken there,
third-party note). Add a per-run block to `~/.ssh/config` only for the session's lifetime:

```
Host colab-<session-name>
  User root
  IdentityFile ~/.ssh/id_ed25519
  ExitOnForwardFailure yes
  UserKnownHostsFile ~/.ssh/known_hosts_colab
  StrictHostKeyChecking accept-new
  ProxyCommand ~/.local/bin/colab ssh --proxy-mode -s <session-name> -i ~/.ssh/id_ed25519.pub
```

then `ssh -N -L 8000:localhost:8000 colab-<session-name>`. Colab ssh accepts ed25519/ecdsa keys only
(third-party note). Opening this alias **creates a CPU VM** if the named session does not
exist, so check that `colab sessions` lists it right before each connect, check again after
disconnect that no extra CPU VM appeared, and remove the block afterwards. A session that
vanishes between that check and the connect still triggers a new CPU VM (0.8.0 race, not
fixed here), so use the tunnel only when a server port is really needed. Closing the tunnel does not stop the VM; `colab stop -s NAME` does.

## Error triage

- `ColabRequestError ... assign ... accelerator=G4: Service Unavailable` (503): the service
  could not assign it now; the cause is not stated, most likely capacity. Retry later or
  off-peak, or fall back to the next GPU that fits. Do not conclude it is outside the plan.
- `Backend rejected accelerator 'H100'. You may not have quota or entitlement`: the CLI's
  wording for an HTTP 400 on assignment. It persisted for H100 on the plan tested; treat it as
  quota or entitlement, do not retry in a loop, pick another GPU.
- 401/403: first check which account and scopes the CLI holds (`colab whoami`, a hidden
  debug command). Re-auth is the user's step above.
- 404 / "session not found": the local record is gone, but a server-side VM may survive.
  Check `colab sessions` before creating a new one.

Workload pitfalls seen on Colab:
- vLLM spawns its engine in a fresh process that re-imports the script: keep all work under
  `if __name__ == "__main__":` or start fails with "Engine core initialization failed".
- faster-whisper with the newest PyAV fails on `open()` (`metadata_errors`), and pinning an
  old `av` has no wheel for the VM's Python. Decode with `ffmpeg` to a 16 kHz float32 numpy
  array and pass that to `transcribe`.
- FLUX.1-schnell in bf16 does not fit L4 (22 GB usable) even with `enable_model_cpu_offload()`:
  the 12B transformer alone is ~24 GB and OOMs at the first step. An 8-bit transformer
  (`BitsAndBytesConfig(load_in_8bit=True)`) plus model offload still OOMed on 2026-11-29:
  the quantized transformer stays on the GPU and the bf16 T5-XXL encoder (~9.5 GB) is
  moved in next to it. Not yet verified on L4: quantize the T5 encoder too, or
  `enable_sequential_cpu_offload()` (slow). Verified-to-fit choice: A100. After an OOM the process
  still holds the VRAM, so a fallback model in the same process OOMs too: run it in a new one.
- Gated Hugging Face repos (e.g. FLUX.1-schnell) need the account owner to accept terms and a token
  on the VM; never pass it through `--env` or arguments. Fall back to an ungated model.

## Mandatory teardown and verification

After every run, success or failure, including interrupted and timed-out ones:

```bash
~/.local/bin/colab sessions   # this run's session name must be gone; compare with the preflight list
~/.local/bin/colab usage      # supporting evidence: rate at or below the preflight value
```

- The teardown check is that this run's own session is gone. The account-wide rate only
  supports it (0.00/hr is expected only when nothing else runs).
- If this run's session is still listed, `colab stop -s NAME` and check again.
- `colab run` can report "Session terminated" and drop its local record even when the
  server did not release the VM. If an unnamed `[?]` assignment is listed that was not in
  the preflight list, do not stop or terminate it yourself: report it to the user with the
  endpoint from this run's `session_created` log event and the live list, and mark teardown
  pending until they confirm.
- Do not report done before these checks pass.

## Safety

- Do not run third-party launch scripts (gists, READMEs, notebooks) blindly; read them
  first. They run under your Google account.
- Model weights from unknown repositories are untrusted: prefer safetensors, never
  `trust_remote_code=True` or pickle checkpoints from an unvetted source.
- No secrets through `--env`, script arguments, code or printed output: they show in local
  process arguments and are saved in plaintext CLI history (`~/.config/colab-cli/history`). `--env` is for non-secret
  settings. A job that needs credentials needs the user's sign-off on how they get to the VM.
