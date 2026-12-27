<h1 align="center"><img src="docs/branding/readme-cover.png" width="100%" alt="Community Payloads"></h1>

<p align="center"><strong>Community-maintained subscription adapters for <a href="https://github.com/quiitar/MonetBox">MonetBox</a>.</strong></p>
<p align="center"><strong>English</strong> · <a href="README.ru.md">Русский</a></p>
<p align="center">
  <a href="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml"><img src="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml/badge.svg?branch=main" alt="Catalog validation and publishing"></a>
  <a href="schema.json"><img src="https://img.shields.io/badge/Catalog-format_v1-BE715C?style=flat-square" alt="Catalog format v1"></a>
</p>
<p align="center"><strong><a href="https://raw.githubusercontent.com/quiitar/community-payloads/dist/bundle.json">Download bundle.json</a></strong> · <a href="https://cdn.jsdelivr.net/gh/quiitar/community-payloads@dist/bundle.json">jsDelivr mirror</a> · <a href="CONTRIBUTING.md">Contribute an adapter</a> · <a href="https://github.com/quiitar/community-payloads/issues/new?template=adapter_request.yml">Request an adapter</a></p>

## Available adapters

| Adapter | Version | When to use it |
| --- | --- | --- |
| [Forward VPN](payloads/forward-vpn.json) | `1.0.0` | Import a Forward VPN subscription using the Happ 3.8.0 Android request profile. |
| [Happ for Android](payloads/happ-android.json) | `1.0.1` | Try the default Happ 3.8.0 Android request profile with a compatible subscription. |

Both entries declare the `happ` scheme. In MonetBox, the import form lets you choose the adapter for a plain `happ://add/` link. Happ’s encrypted links are unsupported.

## Use an adapter in MonetBox

1. Open **Adapters** and select an entry. Use **Update catalog** to retrieve the latest published bundle. The built-in catalog is available offline.
2. Tap **Use this adapter** and paste the subscription URL supplied by your provider.
3. Review the selected adapter and confirm the import. For device headers, you can review or import the profile in the app’s device identity settings.

## What an adapter controls

An adapter is declarative JSON. It can set headers from a list of five allowed subscription request headers and declare deeplink schemes. The subscription address comes from the user. Adapters cannot run code, apply network settings, or change node credentials. Catalog format v1 imports all valid servers independently of their names.

## Repository map

| Path | Purpose |
| --- | --- |
| [`payloads/`](payloads/) | Editable adapter sources |
| [`schema.json`](schema.json) | JSON Schema for catalog format v1 adapters |
| [`scripts/validate.py`](scripts/validate.py) | Validates the schema and source adapters |
| [`scripts/build_index.py`](scripts/build_index.py) | Builds a deterministic bundle with full adapter objects |
| [`dist/bundle.json`](https://github.com/quiitar/community-payloads/blob/dist/bundle.json) | Published catalog consumed by MonetBox |

CI validates source files on pull requests. After a change reaches `main`, CI publishes the complete `bundle.json` to `dist`. See the [contribution guide](CONTRIBUTING.md) for header templates and validation commands.
