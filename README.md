# community-payloads

Community-maintained, declarative client imitation payloads for LxBox.

The repository is intentionally data-only: a payload describes what headers,
deeplink schemes, name filter, and DPI preset reference to use. It contains no
executable code and cannot override the target subscription URL.

## Repository layout

| Path | Purpose |
| --- | --- |
| `schema.json` | Strict JSON Schema (draft 2020-12) for payload format v1 |
| `payloads/<id>.json` | One payload per file |
| `index.json` | Generated catalog of all payloads (built on merge to `main`) |
| `.github/workflows/validate.yml` | CI validation for PRs and index build for `main` |

## Payload format (v1)

All fields are required. Unknown fields are rejected.

```json
{
  "schema_version": 1,
  "id": "happ-android",
  "name": "Happ for Android",
  "author": "community",
  "version": "1.0.0",
  "deeplink_schemes": ["happ"],
  "request": {
    "headers": {
      "User-Agent": "Happ/3.8.0/android",
      "x-hwid": "{{hwid_md5_32}}",
      "x-device-os": "android",
      "x-ver-os": "{{ver_os}}",
      "x-device-model": "{{device_model}}"
    }
  },
  "parser": {
    "exclude_name_regex": "^(?:VPN|ADS|SPAM|EXPIRE).*$"
  },
  "dpi_preset_ref": "happ-android-v1"
}
```

### Fields

- `schema_version` — always `1`.
- `id` — globally unique lowercase identifier (`^[a-z0-9][a-z0-9._-]{2,63}$`).
- `name`, `author` — human-readable metadata; `version` is `MAJOR.MINOR.PATCH`.
- `deeplink_schemes` — non-empty list of URI schemes (identifiers, not URLs).
- `request.headers` — allowlisted header names only (for example `User-Agent`,
  `x-hwid`, `x-device-os`, `x-ver-os`, `x-device-model`). Values may contain
  static text and whitelisted placeholders only. Colons/URLs are rejected, and
  `Host` or subscription-target headers cannot be set.
- `parser.exclude_name_regex` — regular expression for excluding server names,
  or `null`. CI verifies that it compiles.
- `dpi_preset_ref` — identifier of a built-in DPI preset. Never a URL, path, or
  command.

### Safe placeholders

Only these placeholders are accepted, and only inside header values:

`{{app_version}}`, `{{app_build}}`, `{{hwid_md5_32}}`, `{{device_os}}`,
`{{ver_os}}`, `{{device_model}}`, `{{locale}}`, `{{timezone}}`.

## Contributing

1. Add or update `payloads/<id>.json`.
2. Follow `.github/PULL_REQUEST_TEMPLATE.md`.
3. Open a pull request. CI validates every payload against `schema.json`,
   checks unique `id` values, and compiles every non-null regex.
4. After merge to `main`, the workflow regenerates and commits `index.json`.

Local validation:

```bash
python -m pip install jsonschema==4.23.0
python scripts/validate.py
```
