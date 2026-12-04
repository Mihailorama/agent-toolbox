# launch-compliance: юридическая проверка перед запуском

Перед запуском попросите агента проверить, какие счетчики на сайте включаются до согласия посетителя. Это один из 20 пунктов чек-листа для Claude Code и Codex. По каждому пункту агент ставит статус и прикладывает подтверждение: строку кода, URL или HTTP-заголовок.

*English summary at the bottom.*

## Какую проблему решает

В форме подписки уже стоит галочка согласия. Баннер cookies есть, а счетчик включается до того, как посетитель нажал кнопку. На странице загружается счетчик, которого нет в политике конфиденциальности. В письме нет ссылки для отписки. Все это видно в коде или в сетевых запросах, если знать, куда смотреть.

## Что делает, по шагам

1. Спрашивает, что, как и кому вы продаете, где находятся пользователи (ЕС, Великобритания, США, Россия, Испания), могут ли среди них быть дети и есть ли рассылка. От ответов зависит, какие нормы проверять.
2. Проверяет формы и ссылки внизу страниц, смотрит, какие данные сайт сохраняет в браузере и к каким сторонним доменам обращается при загрузке. Отдельно ищет, есть ли в письмах ссылка для отписки и какие лицензии у шрифтов и изображений.
3. Проходит все 20 пунктов [чек-листа](references/checklist.md): политики, согласия, cookies, сторонние скрипты, честность обещаний, доступность интерфейса, реквизиты, отписка. Для каждого ставит статус (`pass`, `fail`, `partial`, `n/a` или `needs lawyer`) и приводит подтверждение: строку в файле, URL, HTTP-заголовок или вывод команды. Если код и поведение сайта расходятся, ориентируется на сайт.
4. По выбранным странам приводит конкретную норму из [справочника по юрисдикциям](references/jurisdictions.md). Нормы сверены с первоисточниками 10 ноября 2026 года. Перед важным решением откройте ссылку и проверьте, что редакция не поменялась.
5. Готовит отчет с кратким итогом и таблицей по всем 20 пунктам. Каждое исправление записывает отдельным пунктом в трекер или TODO проекта.

Это не юридическая консультация. Тексты политик и спорные места помечаются `needs lawyer` и уходят юристу отдельной задачей. Запуск из-за них не останавливается.

## Установка

Скачайте репозиторий agent-toolbox и откройте терминал в его корневой папке.

Claude Code, для всех проектов:

```bash
mkdir -p ~/.claude/skills
cp -R launch-compliance ~/.claude/skills/
```

Codex:

```bash
mkdir -p ~/.agents/skills
cp -R launch-compliance ~/.agents/skills/
```

## Как вызвать

```
проверь сайт перед запуском
```

Если вы меняете только рассылку, счетчик или цены, агент проверит только нужные пункты чек-листа:

| Изменение | Какие пункты проверить |
|---|---|
| Рассылка | 1, 6, 16, 18 |
| Новый SDK или счетчик | 4, 5, 8 |
| Изменение цен | 2, 3, 10, 11, 12 |

В отчете агент пишет, какие пункты пропустил и почему.

## English summary

A 20-item legal and compliance launch checklist for Claude Code and Codex: privacy, terms, refund and cookie policies, consent banner behaviour, form consents, data minimisation, third-party SDK inventory, dark patterns, hidden fees, fake reviews, unsupported claims, alt text, contrast, keyboard access, business details, children's consent, unsubscribe link and headers, font and image licences, data deletion. Every item gets a status and checkable evidence (file:line, URL, header, command output). Each fix becomes one task in your tracker. Jurisdiction notes (EU, UK, US/California, Russia, Spain) cite primary sources checked on 2026-11-10. Not legal advice: texts and judgement calls are flagged `needs lawyer` and go to a separate legal review that does not block the launch.
