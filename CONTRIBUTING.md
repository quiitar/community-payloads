# Contributing an adapter

<p align="center"><strong>English</strong> · <a href="CONTRIBUTING.ru.md">Русский</a> · <a href="CONTRIBUTING.zh-CN.md">简体中文</a></p>

[Back to the catalog](README.md)

## Submit an adapter

Submit materials you have permission to distribute under [AGPL-3.0-only](LICENSE).

1. Check the [catalog](README.md) for an existing adapter. Use [Forward VPN](payloads/forward-vpn.json) as a small example and follow the [schema](schema.json).
2. Keep a stable lowercase ASCII ID of 3–64 characters: the first must be a letter or digit, followed by letters, digits, dots, underscores or hyphens. Name the source `payloads/<id>.json`. Subscriptions store the selected ID, so don't rename or remove a published adapter without coordinating a migration.
3. Include the compatible client and version, adapter author or maintainer, recognized link schemes, and intended header behavior in your pull request. Keep `schema_version: 1`. Use a `MAJOR.MINOR.PATCH` version; increase it for a semantic change to a published adapter, not a documentation-only edit or JSON reformatting.
4. Validate the source and inspect the generated bundle locally. Submit changes to source files and matching documentation; update the adapter table in all three READMEs when adding an adapter or changing its version. CI publishes the catalog to `dist` after merge. Do not commit the generated `bundle.json`.

## Header templates

Allowed header names are `User-Agent`, `x-hwid`, `x-device-os`, `x-ver-os`, and `x-device-model`. Use only static text accepted by the schema and the following placeholders. Do not supply a URL, credentials, executable code, or replacement subscription target.

| Values | Placeholders |
| --- | --- |
| Device identity | `{{hwid_md5_32}}`, `{{hwid_uuid}}`, `{{device_model}}`, `{{device_os}}`, `{{ver_os}}`, `{{android_ver}}` |
| App and device settings | `{{app_version}}`, `{{app_build}}`, `{{locale}}`, `{{timezone}}` |

Both HWID placeholders return the stored identifier **verbatim**, not a newly generated identifier or a different hash. The app's device profile and request policy still apply. Version 1 requires `parser.exclude_name_regex` to be `null`. The optional `dpi_preset_ref` field is preserved for legacy compatibility and does not apply network settings.

## Validate locally

Use Python and the JSON Schema dependency used by CI:

```bash
python3 -m pip install jsonschema==4.23.0
python3 scripts/validate.py
python3 -m unittest discover -s tests
python3 scripts/build_index.py
```

The validator checks the schema, source sizes, unique JSON keys, integer schema version and IDs matching file names. The builder produces `bundle.json` with the existing `schema_version` and `payloads` fields. Keep this wire format unchanged. Local generated files are ignored by Git.

## Report safely

[Request an adapter](https://github.com/quiitar/community-payloads/issues/new?template=adapter_request.yml) with a description of the required format and synthetic examples. Do not publish actual subscription URLs, access tokens, private keys, HWIDs, or unredacted logs. Report vulnerabilities privately via the [MonetBox security policy](https://github.com/quiitar/MonetBox/security/policy).

Adapter names describe compatibility, not provider affiliation. Give credit to the adapter authors and any referenced implementation as appropriate.

## Как добавить адаптер

Полное руководство на русском: [CONTRIBUTING.ru.md](CONTRIBUTING.ru.md).
