# community-payloads

Community-maintained subscription adapters for [MonetBox](https://github.com/quiitar/MonetBox). Each adapter describes HTTP
headers and the deeplink schemes it can handle. An adapter cannot set a subscription
URL, run code, filter servers by name, or apply network settings.

| Path | Purpose |
| --- | --- |
| `schema.json` | JSON Schema 2020-12 for adapter format v1 |
| `payloads/<id>.json` | One adapter per file, with an ID matching its filename |
| `scripts/validate.py` | Validates the schema and source adapters |
| `scripts/build_index.py` | Builds a deterministic catalog with full adapters |

## Catalog

After a change reaches `main`, CI publishes `bundle.json` to the `dist` branch.
It contains `schema_version` and a `payloads` array with the full adapter objects.
The app can fetch it in one request. Authors submit changes to the source files.

- [GitHub download](https://raw.githubusercontent.com/quiitar/community-payloads/dist/bundle.json)
- [jsDelivr mirror](https://cdn.jsdelivr.net/gh/quiitar/community-payloads@dist/bundle.json)

## Request headers

Templates are limited to `User-Agent`, `x-hwid`, `x-device-os`, `x-ver-os`,
and `x-device-model`. The available placeholders are
`{{app_version}}`, `{{app_build}}`, `{{device_model}}`, `{{device_os}}`,
`{{ver_os}}`, `{{android_ver}}`, `{{locale}}`, `{{timezone}}`,
`{{hwid_md5_32}}`, and `{{hwid_uuid}}`.

Both HWID placeholders return the stored identifier verbatim. Version 1 requires
`parser.exclude_name_regex` to be null, so valid servers are imported independently
of their names. The optional `dpi_preset_ref` field is legacy metadata.

## Local validation

```bash
python3 -m pip install jsonschema==4.23.0
python3 scripts/validate.py
python3 scripts/build_index.py
```
