# hermes-lang-bg — Bulgarian (Български) language pack for Hermes Agent

Bulgarian localization for **Hermes Agent** — Desktop (Webapp / Desktop app) and the Python core
(CLI messages, gateway replies, approval prompts, tips).

The pack is **manifest-only**: static YAML text catalogs plus a no-op `register()`. No code runs at
runtime, no network calls, no file access outside the plugin, no shell commands, no telemetry.
Installing it never changes `display.language`; the user opts in explicitly.

| | |
|---|---|
| Package version | 1.0.0 |
| Hermes compatibility | `requires_hermes: ">=1.0.0"` (validated on Hermes Agent v1.0.6, 2026.9.24) |
| Locale id | `bg` (endonym: Български), LTR |
| License | MIT (see `LICENSE`) |
| Bulgarian docs | [README.bg.md](README.bg.md) |

## Coverage

| File | Surface | Keys |
|------|---------|------|
| `locales/bg.desktop.yaml` | Hermes Desktop / Webapp UI | 7 656 / 7 663 (99.9 %) |
| `locales/bg.yaml` | Core (CLI, gateway, approvals, display, slash replies) | 3 592 / 3 592 (100 %) |
| `locales/bg.tui.yaml` | TUI (`hermes --tui`) | not included — falls back to English |

- 7 desktop keys are not overridden because their English values are arrays / object-returning
  functions that the YAML overlay format cannot carry (`settings.backup.replaces`,
  `settings.backup.keeps`, `composer.newSessionPlaceholders`, `composer.followUpPlaceholders`,
  `composer.portalPlaceholders`, `sidebar.projects.branchOff`, `intro.custom`). They keep working
  with their English values.
- Keys added in newer Hermes releases fall back to English until the pack is updated.
- All placeholders (`{0}`, `{1}`, `{name}`, `%s`, `%d`, …), markup, newlines and leading/trailing
  spaces were verified to match the English source key-by-key.
- Initial translation is machine-assisted (LLM) and programmatically validated; corrections from
  native speakers are welcome via Issues / Pull requests.

## Install

### From GitHub (recommended)

```bash
hermes plugins install https://github.com/techtonbg/hermes-lang-bg
hermes config set display.language bg
```

Restart Hermes Desktop / the gateway. After restart, **Settings → Language** lists „Български“.
For the Python core, `display.language: bg` takes effect on the next CLI start / gateway restart.

### Manually

```bash
git clone https://github.com/<OWNER>/hermes-lang-bg ~/.hermes/plugins/hermes-lang-bg
hermes config set display.language bg
```

### Without a plugin (personal overlay)

Copy the two files into your Hermes home instead of installing a plugin:

```bash
cp locales/bg.yaml locales/bg.desktop.yaml ~/.hermes/locales/
```

### Verify

```bash
hermes plugins list                 # hermes-lang-bg 1.0.0, enabled
hermes config get display.language  # bg
hermes plugins validate ./hermes-lang-bg
```

## Updating

```bash
hermes plugins update hermes-lang-bg
```

## Disclosure (for catalog reviewers)

- Static YAML catalogs (`locales/bg.yaml`, `locales/bg.desktop.yaml`) + no-op `__init__.py`.
- No network calls, no background processes, no credentials, no telemetry, no files read outside
  the plugin directory.
- No runtime overrides of Hermes core; the only manifest declaration is `provides_locales`.

## Publishing / contributing

Step-by-step GitHub publishing instructions (in Bulgarian): [docs/PUBLISH.md](docs/PUBLISH.md).
Translation glossary: [docs/GLOSSARY.md](docs/GLOSSARY.md). QA checklist: [docs/QA.md](docs/QA.md).
Catalog entry draft for the Hermes plugin catalog PR: [docs/catalog-entry.yaml](docs/catalog-entry.yaml).

## License

MIT — see `LICENSE`.
