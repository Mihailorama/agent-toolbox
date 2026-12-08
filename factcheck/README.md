# factcheck

Навык для Claude Code и Codex: проверяет факты, цифры и ссылки до того, как текст уйдет дальше. Каждое утверждение перепроверяют модели трех разных семейств (Claude, Gemini, GPT), а каждую ссылку агент открывает сам и ищет цитату на странице.

## Зачем

Агент, который искал в интернете, приносит цифры уверенным тоном, и часть из них выдумана: не тот год, не та компания, ссылка ведет на страницу без этой цитаты. Попросить ту же модель перепроверить мало, она ошибается там же. Несколько запусков Claude это одно семейство с одними данными обучения, их согласие ничего не доказывает.

Навык устроен по трем правилам:

1. **Вес доказательства важнее числа голосов.** Одна первичная ссылка, на которой найдена точная цитата, сильнее согласия трех моделей без источника.
2. **Независимость считается честно.** В отчете написано, сколько независимых семейств реально ответило. Если Gemini или GPT недоступны, навык пишет «проверка одним семейством» и не выдает это за согласие моделей.
3. **Флаги и параметры команд проверяются только по `--help` и документации производителя.** Здесь модели ошибаются чаще всего.

## Что на выходе

Отчет по каждому утверждению: подтверждено первичным источником, только согласие моделей без источника, спорно, не проверяется или выдумано, с исправлением. К каждому пункту ссылка и короткая цитата со страницы. В конце видно, какие модели ответили и сколько ссылок прошло проверку.

## Установка

Скопируйте `SKILL.md` в папку навыков:

```bash
mkdir -p ~/.claude/skills/factcheck
curl -fsSL https://raw.githubusercontent.com/Mihailorama/agent-toolbox/main/factcheck/SKILL.md \
  -o ~/.claude/skills/factcheck/SKILL.md
```

Для Codex та же папка в `~/.codex/skills/`. После этого перезапустите сессию.

Без дополнительных программ навык работает в режиме одного семейства и прямо об этом говорит. Для полной проверки поставьте один или оба инструмента и один раз войдите в аккаунт:

- Codex CLI (GPT): `npm install -g @openai/codex`, затем `codex login`.
- Antigravity CLI (Gemini): команда `agy`, установка с antigravity.google. Чтобы Gemini открывал страницы, а не только искал, один раз подключите сервер `fetch`, команда есть в `SKILL.md`.

Ключи API не нужны, хватает входа в каждый инструмент.

## Как запускать

```
/factcheck <утверждение или текст>
```

Подойдут и «проверь», «перепроверь», "verify", "fact-check this". Я запускаю его после любой задачи, где агент брал факты из интернета, до того как показать результат.

Модели в `SKILL.md` закреплены те, которыми пользуюсь я. Поменяйте их на те, что доступны в вашем аккаунте.

## English summary

A skill for Claude Code and Codex that fact-checks claims, numbers and citations before a text goes any further. Each claim is cross-checked by independent model families (Claude, Gemini through the Antigravity CLI, GPT through the Codex CLI), and every source URL is opened and searched for the exact quote. One primary source that passes that mechanical check outweighs any number of agreeing models with no source. The report states how many independent families actually answered, so a single-family run is never presented as cross-model agreement. CLI flags and API parameters are verified only against `--help` output or vendor documentation. Works with no extra setup in single-family mode and says so.

## Лицензия

Автор: Михаил Садофьев. Канал о том, как это устроено изнутри: [Гайки и Болты AI](https://t.me/ai_nuts_and_bolts). Где ИИ даст эффект именно в вашей компании: [ИИ Департамент](https://aidept.pro/?utm_source=github&utm_medium=social&utm_campaign=factcheck&utm_content=readme).

Texts (skill instructions, READMEs, prompt blocks): [CC BY 4.0](../LICENSE-CC-BY-4.0). Use, change and share them, including commercially, with credit: "Mikhail Sadofyev, github.com/Mihailorama/agent-toolbox" and a note if you changed the text.

Code (scripts): [MIT](../LICENSE).

Тексты навыков и описаний: CC BY 4.0, можно использовать, менять и распространять, в том числе в коммерческой работе, с указанием автора и ссылки на этот репозиторий. Код: MIT.
