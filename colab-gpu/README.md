# colab-gpu: Colab GPUs from the terminal, without a forgotten VM

A skill for Claude Code and Codex. It lets an agent run a short heavy job (large-model inference, batch processing, Whisper, image generation) on a Google Colab GPU through the official `google-colab-cli`, paid for with the compute units of a Colab or Google AI subscription, and makes it tear the VM down and prove that nothing is left running.

## What problem it solves

Many subscriptions come with Colab compute units that mostly go unused, because the Colab notebook UI does not fit an agent workflow. The CLI fixes that, but it brings three ways to lose money or time:

- **A VM left running.** A persistent session keeps burning compute units until someone stops it. Closing an ssh tunnel or a terminal does not stop it.
- **Lost results.** The VM disk is wiped on stop. Outputs that were not downloaded first are gone.
- **Misread errors.** "No capacity right now" and "not in your plan" look alike in a stack trace. One means retry later, the other means pick another GPU.

There is also an auth trap: the CLI's OAuth flow waits for a code on stdin, and the code is bound to the process that printed the URL. An agent that runs it in the background gets an EOF and a useless code. The skill makes the human do the one-time login in their own terminal and keeps the code out of chat.

## What it does

1. Checks the balance and any leftover sessions before provisioning.
2. Picks the smallest GPU that fits the job by memory, using the measured table below.
3. Prefers `colab run` (new VM, run a local script, stop, even on failure). Uses a named persistent session only when the job needs files, several steps or a server port, and tunnels the port over ssh.
4. Treats `--timeout` as what it is: seconds without output, not a wall clock. Caps wall time inside the job on the VM, so the CLI can still tear down.
5. Stops a persistent session only after the job's done marker is found and the outputs are downloaded and checked locally.
6. Separates temporary assignment failures (503, most likely capacity, retry later) from quota or entitlement rejects (do not retry, pick another GPU).
7. Asks before runs longer than about an hour: GPU, expected hours, a measured (or labelled third-party) rate x hours against the live balance.
8. After every run, verifies with a live `colab sessions` listing that its own session is gone (by name, or by the endpoint logged at creation), uses `colab usage` as supporting evidence, and never stops a session it did not create.

## Measured results (2026-11-29, google-colab-cli 0.8.0)

One-minute probe (`colab run`, macOS) with [scripts/gpu_probe.py](scripts/gpu_probe.py): nvidia-smi, CPU count, RAM, 8192^3 bf16 matmul x20.

| `--gpu` | GPU memory | CPUs | RAM | bf16 |
|---|---|---|---|---|
| T4 | 15 GB | 2 | 13 GiB | ~2 TFLOPS in bf16, emulated (the probe now uses fp16 there) |
| L4 | 23 GB | 12 | 53 GiB | ~40 TFLOPS |
| A100 | 40 GB (A100-SXM4-40GB) | 12 | 83 GiB | ~66 TFLOPS |
| G4 | 96 GB (RTX PRO 6000 Blackwell) | not obtained: 503 Service Unavailable on 4 tries in a European morning | | |
| H100 | | rejected: "You may not have quota or entitlement" on that plan | | |

Several one-minute probes did not visibly move the compute-unit balance.

Third-party figures, not verified by us ([alesha-pro/tools](https://github.com/alesha-pro/tools), `colab-g4-glm53`): G4 about 10.05 compute units per hour, H100 about 18.05; a G4 VM has about 176 GiB RAM, 48 vCPU and a 236 GB ephemeral disk; `--high-mem` should not be passed with G4; port 8080 is taken on Colab; Colab ssh accepts ed25519 and ecdsa keys only.

## Install

```bash
uv tool install google-colab-cli==0.8.0   # the version tested; official: github.com/googlecolab/google-colab-cli
```

Then the skill. Claude Code:

```bash
cp -r colab-gpu ~/.claude/skills/
```

Codex: copy the folder to `~/.agents/skills/` (older versions read `~/.codex/skills/`).

First login, once, in your own terminal: `~/.local/bin/colab usage`, open the printed URL with the Google account that holds the subscription, paste the code back into that terminal.

## How to use

Ask the agent for the job, for example "transcribe this audio with Whisper large-v3 on a Colab GPU" or "probe what Colab L4 gives me". To check the hardware yourself:

```bash
colab run --gpu L4 --timeout 300 colab-gpu/scripts/gpu_probe.py
```

## What to adapt

- The cost threshold for asking (about an hour by default) in the "Cost guard" section of `SKILL.md`.
- The GPU table, if your plan or region gives different results. Rerun the probe and replace the numbers.

## License

Texts (skill instructions, READMEs, prompt blocks): [CC BY 4.0](../LICENSE-CC-BY-4.0). Use, change and share them, including commercially, with credit: "Mikhail Sadofyev, github.com/Mihailorama/agent-toolbox" and a note if you changed the text.

Code (scripts): [MIT](../LICENSE).
