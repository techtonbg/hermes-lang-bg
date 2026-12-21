# QA контролен списък — `hermes-lang-bg`

## Какво е проверено при генерирането (v1.1.0)

- [x] TUI каталог `bg.tui.yaml`: 1 471/1 471 ключа (3/3 парчета валидни, placeholders съвпадат,
      ключовете съвпадат с `locales/_keys.tui.json`), зарежда се през `i18n_layers.overlay_layer`
      с пълен паритет.

- [x] Всяко от 22-те парчета (14 desktop + 8 core) премина автоматична валидация:
  - същият набор от ключове като английския източник (няма липсващи/допълнителни);
  - всяка стойност е непразен низ (празна стойност само където и източникът е празен);
  - placeholders (`{0}`, `{name}`, `%s`, `%d`, `%(name)s`, `{{var}}`, `${VAR}`), HTML тагове,
    markdown, нови редове и интервали съвпадат с източника ключ по ключ.
- [x] Всички desktop ключове съществуват в `locales/_keys.desktop.json` на Hermes v1.0.6 (0 непознати).
- [x] YAML файловете се зареждат през реалния loader (`agent.i18n_layers.overlay_layer`):
  7 656 desktop + 3 592 core ключа, без загубени стойности (всички стойности са в кавички, така че
  `y`/`no`/числа не се тълкуват като bool/int).
- [x] `hermes plugins validate` минава без грешки (вж. по-долу).
- [x] Ръчни spot-check проби на извадка от преводите (desktop и core).

## Известни ограничения

- 7 desktop ключа остават на английски (стойностите в English са масиви/функции, връщащи обект —
  overlay форматът е само текст):
  `settings.backup.replaces`, `settings.backup.keeps`, `composer.newSessionPlaceholders`,
  `composer.followUpPlaceholders`, `composer.portalPlaceholders`, `sidebar.projects.branchOff`,
  `intro.custom`.
- TUI каталогът (`locales/bg.tui.yaml`) е включен от v1.1.0 (1 471/1 471 ключа).
- Преводът е машинно генериран (LLM) и валидиран програмно; желателно е ревю от носител на езика.

## Повторна проверка

```bash
hermes plugins validate ~/hermes-lang-bg
```

Очаквано: `✓ Valid` (или еквивалентният успех), без warnings за непознати ключове.
