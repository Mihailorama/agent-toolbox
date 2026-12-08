# Agent Toolbox

Working pieces from my own setup for AI coding agents (Claude Code and Codex across 20+ repositories and five machines). One folder per tool. Each one is something I run every day, published with the post that explains what it fixed.

Рабочие инструменты из моей схемы для ИИ-агентов. Одна папка на инструмент, к каждому есть пост с разбором.

| Tool | What it does | Language |
|---|---|---|
| [codex-reviewer](codex-reviewer/README.md) | Claude Code writes, Codex reviews every diff before commit, at most three rounds | RU, English summary at the bottom |
| [factcheck](factcheck/README.md) | Facts, numbers and citations cross-checked by three model families (Claude, Gemini, GPT); every source URL opened and searched for the exact quote | RU, English summary at the bottom |
| [close-session](close-session/README.md) | One phrase closes an agent session: open threads, client facts, content ideas, decisions and lessons saved to their folders, only own work verified, committed and pushed, merged session branches removed | RU, English summary at the bottom |
| [colab-gpu](colab-gpu/README.md) | Short heavy GPU jobs on Google Colab from the CLI: GPU picked by memory, capacity vs entitlement errors told apart, cost check before long runs, VM teardown verified after every run | English |
| [launch-compliance](launch-compliance/README.md) | 20-item legal and compliance check before a launch, a new page, a pricing change or a campaign: policies, consents, cookies, third-party scripts, claims, accessibility, unsubscribe. Evidence per item, fixes to your tracker | RU, English summary at the bottom |
| [setup-security-audit](setup-security-audit/README.md) | Security audit of the whole setup: what the internet reaches, where secrets leak, what agents can access, code audit via Cloudflare's skill. Red/yellow/green light per project | RU, English summary at the bottom |

New tools are added as they are published.

Posts: [Telegram, RU](https://t.me/ai_nuts_and_bolts) and [Substack, EN](https://mikesadofyev.substack.com).

## License

Texts (skill instructions, READMEs, prompt blocks): [CC BY 4.0](LICENSE-CC-BY-4.0). Use, change and share them, including commercially, with credit: "Mikhail Sadofyev, github.com/Mihailorama/agent-toolbox" and a note if you changed the text.

Code (scripts): [MIT](LICENSE).

Тексты навыков и описаний: CC BY 4.0, можно использовать, менять и распространять, в том числе в коммерческой работе, с указанием автора и ссылки на этот репозиторий. Код: MIT.
