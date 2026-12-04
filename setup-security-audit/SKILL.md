---
name: setup-security-audit
description: Security audit of your own agent setup and projects - what is reachable from the internet, where secrets leak (code, git history, .env, agent configs, shell history), what credentials your agents can reach, plus a code audit through Cloudflare's security-audit skill - ending in a red/yellow/green light per project with fixes. Use it when you ask "проверь безопасность", "security audit", "что у меня торчит наружу", "где лежат секреты", "можно ли меня взломать", before opening a new server or service, after giving an agent new access, and on a regular schedule.
---

# Setup security audit

Checks the whole setup, not one repository: servers, domains, repositories and the agents that
work with them. Read-only by default. Only for systems you own or are authorised to test.

## Boundaries

- Scan and test only your own hosts, domains and repositories. Never point any step at a third
  party, a shared host you do not control, or a provider's infrastructure.
- Read-only: no fixes, firewall changes, key rotation or deletions without explicit approval.
- Never print secret values. Report the file, line, type and a masked prefix (`sk-...4f`) only.
- Do not run the audited project's code outside a sandbox (see step 5).

## 1. Inventory

Record before checking anything:

- Repositories to audit (local paths) and which are public.
- Hosts: every server and its public IP; how you log in (SSH key, private network, panel).
- Domains and subdomains, and where each record points (`dig +short <name>`). Note which ones
  sit behind a CDN or proxy and which expose the origin IP directly.
- Services on each host: web apps, databases, admin panels, dashboards, queues, agent runners.
- Agents: which agents run where (CLI sessions, bots, scheduled jobs) and under which user.

## 2. Exposure: what the internet sees

Outside view, from a machine that is not on your private network:

- `nmap -Pn --top-ports 1000 <public-ip>` for every host. Any open port other than 80/443 (and
  SSH if you deliberately keep it) needs a reason.
- For each domain: open it, then try common admin and tooling paths (`/admin`, `/dashboard`,
  database UIs, monitoring, CI, the agent or workflow UI). Reachable without a login = red.
- If a domain is behind a CDN, check the origin IP directly: a service that answers on the origin
  bypasses the CDN's protection.

Inside view, on each host:

- `ss -tlnp`: services listening on `0.0.0.0` or `[::]` instead of `127.0.0.1` or the private
  network interface.
- Firewall state (`ufw status verbose`, `nft list ruleset`). Docker publishes ports past ufw:
  check `docker ps --format '{{.Names}} {{.Ports}}'` for `0.0.0.0:` bindings.

Target state: only the web entry points are public; databases, admin panels, dashboards and SSH
are reachable only over a private network (WireGuard, Tailscale or similar).

## 3. Secrets: where they leak

- Repositories, including history: `gitleaks detect --source <repo> --redact` (or
  `trufflehog git file://<repo> --only-verified`). A secret in history is live until rotated,
  deleting the file does not help.
- Tracked env files: `git ls-files | grep -E '(^|/)\.env'`; `.env.example` with real values counts.
- Agent configuration: MCP server configs, agent settings files and hooks often hold API keys in
  plain text. Check the agent's config directories and any `mcp*.json`.
- Shell history and logs: `grep -E 'token|key|secret|password' ~/.bash_history ~/.zsh_history`
  (count matches, do not print them), and job logs that echo environment variables.
- File permissions: secret files readable by other users (`find ~ -name '*.env' -perm -o+r`).

Target state: secrets live in a password manager; agents fetch them through its CLI at run time;
nothing secret sits in git, in agent configs or in history.

## 4. Agent access: what an agent can reach

For each agent from the inventory, list what it can actually use: SSH keys, cloud and API
tokens, browser sessions, password-manager access, write access to repositories and production.
Mark each as needed or not. Common findings:

- One broad token where a scoped one exists (full-account API key instead of a per-project key).
- An agent that can deploy or touch production data without an approval step.
- A coding agent with network and credentials while it runs untrusted code.
- Long-lived keys shared between agents and people.

## 5. Code audit with Cloudflare's skill

Run Cloudflare's security-audit skill (MIT) on each repository:

```bash
npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit
```

It maps the architecture, hunts by vulnerability class, records what code went unchecked, and
has every finding re-checked by an agent that did not find it. It runs target code only in a
sandbox; without one, leads stay `needs_validation`. Report only confirmed findings as findings
and list `needs_validation` separately. It spends a lot of tokens: start with the public-facing
repositories.

## 6. Optional: attack yourself

Give an agent only the public URL of your own site and ask it to reach data it should not see.
Record the path it found and close it. One success here outranks a long list of theoretical
findings.

## 7. Traffic light and report

One row per project:

| Project | Light | Exposure | Secrets | Agent access | Code (confirmed) | Top fix |
|---|---|---|---|---|---|---|

- 🔴 red: any confirmed critical or high code finding, a database, admin panel or dashboard
  reachable from the internet without login, or a live secret in git or history.
- 🟡 yellow: medium findings, open `needs_validation` leads, extra open ports behind a login,
  broad tokens, secrets outside the password manager.
- 🟢 green: none of the above.

Below the table: what could not be checked and why (no outside machine, no sandbox, no access).
Each fix goes to the project's tracker as one actionable item: what, where, how to fix. Rotate
any leaked secret before cleaning history.

Re-run after any new server, service, domain or agent access, and on a schedule (weekly works).
