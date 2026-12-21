# hermes-lang-bg — Български езиков пакет за Hermes Agent

Българска локализация на **Hermes Agent** — интерфейса на Desktop приложението/Webapp и ядрото
на Python (CLI съобщения, отговори на gateway, подкани за одобрение, съвети).

Пакетът е **manifest-only**: статични YAML каталози с текстове и празен `register()`. Не изпълнява
код по време на работа, не прави мрежови заявки, не чете файлове извън собствената си папка, не
стартира процеси и не събира телеметрия. Инсталирането никога не сменя `display.language` —
потребителят избира езика изрично.

| | |
|---|---|
| Версия на пакета | 1.0.0 |
| Съвместимост | `requires_hermes: ">=1.0.0"` (проверено на Hermes Agent v1.0.6, 2026.9.24) |
| Езиков код | `bg` (endonym: Български), LTR |
| Лиценз | MIT (вж. `LICENSE`) |

## Обхват на превода

| Файл | Повърхност | Ключове |
|------|-----------|---------|
| `locales/bg.desktop.yaml` | Hermes Desktop / Webapp интерфейс | 7 656 / 7 663 (99,9 %) |
| `locales/bg.yaml` | Ядро (CLI, gateway, одобрения, display, slash отговори) | 3 592 / 3 592 (100 %) |
| `locales/bg.tui.yaml` | TUI (`hermes --tui`) | не е включен — пада на английски |

- 7 desktop ключа не са презаписани, защото стойностите им на английски са масиви/функции, които
  връщат обект — форматът на overlay не може да ги носи: `settings.backup.replaces`,
  `settings.backup.keeps`, `composer.newSessionPlaceholders`, `composer.followUpPlaceholders`,
  `composer.portalPlaceholders`, `sidebar.projects.branchOff`, `intro.custom`. Те продължават да
  работят с английските си стойности.
- Нови ключове от по-нови версии на Hermes падат на английски, докато пакетът не се обнови.
- Всички placeholders (`{0}`, `{1}`, `{name}`, `%s`, `%d`, …), markdown/HTML тагове, нови редове и
  водещи/крайни интервали са проверени ключ по ключ срещу английския източник.

## Инсталация

### От GitHub (препоръчително)

```bash
hermes plugins install https://github.com/<OWNER>/hermes-lang-bg
hermes config set display.language bg
```

Рестартирай Hermes Desktop / gateway. След рестарта в **Settings → Language** се появява
„Български“. За Python ядрото `display.language: bg` важи от следващото стартиране на CLI /
рестарт на gateway.

### Ръчно

```bash
git clone https://github.com/<OWNER>/hermes-lang-bg ~/.hermes/plugins/hermes-lang-bg
hermes config set display.language bg
```

### Без плъгин (личен overlay)

Копирай двата файла директно в Hermes home:

```bash
cp locales/bg.yaml locales/bg.desktop.yaml ~/.hermes/locales/
```

### Проверка

```bash
hermes plugins list                 # hermes-lang-bg 1.0.0, enabled
hermes config get display.language  # bg
hermes plugins validate ./hermes-lang-bg
```

## Актуализация

```bash
hermes plugins update hermes-lang-bg
```

## Разкриване на поведението (за ревюъри в каталога)

- Статични YAML каталози (`locales/bg.yaml`, `locales/bg.desktop.yaml`) + празен `__init__.py`.
- Без мрежови заявки, без фонови процеси, без идентификационни данни, без телеметрия, без четене
  на файлове извън папката на плъгина.
- Без замяна на функции на ядрото на Hermes; единствената декларация в манифеста е
  `provides_locales`.

## Публикуване и принос

Стъпки за публикуване в GitHub: [docs/PUBLISH.md](docs/PUBLISH.md).
Речник на термините: [docs/GLOSSARY.md](docs/GLOSSARY.md).
QA контролен списък: [docs/QA.md](docs/QA.md).
Чернова за запис в каталога на Hermes: [docs/catalog-entry.yaml](docs/catalog-entry.yaml).

## Лиценз

MIT — вж. `LICENSE`.
