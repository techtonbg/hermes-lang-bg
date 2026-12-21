"""hermes-lang-bg — manifest-only Bulgarian language pack for Hermes Agent.

No code runs at runtime. This no-op register() exists only so the
Desktop "Install from Git" flow accepts the pack (same pattern as
hermes-lang-pl / hermes-lang-cs). Locale catalogs are registered
automatically from ``locales/`` via ``provides_locales`` in plugin.yaml.

Registering the pack NEVER changes display.language; the user opts in
with:  hermes config set display.language bg
"""


def register(ctx):
    return None
