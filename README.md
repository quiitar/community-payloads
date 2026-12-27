<h1 align="center"><img src="docs/branding/readme-cover.png" width="100%" alt="Community Payloads"></h1>

<p align="center"><strong>Community-maintained subscription adapters for <a href="https://github.com/quiitar/MonetBox">MonetBox</a>.</strong></p>
<p align="center"><strong>English</strong> · <a href="README.ru.md">Русский</a> · <a href="README.zh-CN.md">简体中文</a></p>
<p align="center">
  <a href="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml"><img src="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml/badge.svg?branch=main" alt="Catalog validation and publishing"></a>
  <a href="schema.json"><img src="https://img.shields.io/badge/Catalog-format_v1-BE715C?style=flat-square" alt="Catalog format v1"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-AGPL--3.0--only-925A47?style=flat-square" alt="AGPL-3.0-only"></a>
</p>
<p align="center"><strong><a href="https://raw.githubusercontent.com/quiitar/community-payloads/dist/bundle.json">Download bundle.json</a></strong> · <a href="https://cdn.jsdelivr.net/gh/quiitar/community-payloads@dist/bundle.json">jsDelivr mirror</a> · <a href="CONTRIBUTING.md">Contribute an adapter</a> · <a href="https://github.com/quiitar/community-payloads/issues/new?template=adapter_request.yml">Request an adapter</a></p>

## Which catalog do I need?

- **Community Payloads** (`bundle.json`) is the published catalog of subscription request adapters. It is used in the subscription import and community adapter screens.
- **[Community Themes](https://github.com/quiitar/community-themes)** (`.monettheme`) is a separate project for appearance profiles, currently a v1 format preview. Theme files are not subscription links, adapter bundles or network settings. The [Theme Studio development guide](https://github.com/quiitar/MonetBox/blob/main/docs/THEME_STUDIO.md) describes the unreleased appearance editor.

## Available adapters

| Adapter | Version | Request profile |
| --- | --- | --- |
| [Forward VPN](payloads/forward-vpn.json) | `1.0.0` | Forward VPN subscription compatibility using the Happ 3.8.0 Android user agent. |
| [Happ for Android](payloads/happ-android.json) | `1.0.1` | General Happ 3.8.0 Android request profile for compatible subscriptions. |

Both adapters declare the `happ` scheme. MonetBox can offer an adapter choice when opening a plain `happ://add/` subscription link. Happ's proprietary encrypted links are unsupported. An adapter is a request profile, not a VPN provider; installation does not grant access to a subscription or guarantee provider compatibility.

## Use an adapter in MonetBox

1. Install [MonetBox](https://github.com/quiitar/MonetBox/releases) and open **Settings → Community adapters**. You can also choose **Community adapters** from the server import menu.
2. Select **Update** (or **Update catalog** in the import form) to retrieve the latest published catalog. The included snapshot works offline; a failed refresh does not replace the last valid catalog.
3. Open an adapter and tap **Use this adapter**. Enter the subscription URL provided to you by your service, review the selection and confirm the import.
4. If a saved subscription explicitly reports Happ-only support and MonetBox offers the Happ adapter, review the offer, save it and refresh the **same subscription**. Do not duplicate the source just to retry. The suggestion is not a guarantee that the provider will accept the request.

You can review, copy or import your device identity in **Settings → Device profile (HWID)**. Check the **Send HWID** setting and the request headers before importing a subscription. Use only subscriptions you are authorized to access.

## What an adapter can (and cannot) do

Each adapter is declarative JSON. It specifies up to five allowlisted subscription request headers and recognized link schemes. The subscription address always comes from the user. An adapter cannot execute code, change node credentials, apply network settings or supply a different subscription address. Format v1 does not let an adapter filter servers by name; the client’s own import rules and limits still apply.

The placeholders and compatibility rules are documented in [Contributing](CONTRIBUTING.md). Never post a private subscription URL, token, actual HWID, private key or unredacted log in an issue or pull request.

## Repository map

| Path | Purpose |
| --- | --- |
| [`payloads/`](payloads/) | Editable adapter sources |
| [`schema.json`](schema.json) | JSON Schema for format v1 |
| [`scripts/validate.py`](scripts/validate.py) | Validates the schema and source adapters |
| [`scripts/build_index.py`](scripts/build_index.py) | Builds the deterministic, self-contained catalog |
| [`tests/`](tests/) | Offline documentation and language-link checks |
| [`dist/bundle.json`](https://github.com/quiitar/community-payloads/blob/dist/bundle.json) | Published catalog consumed by MonetBox |

CI validates contributions before publishing. On `main`, it builds `bundle.json` and publishes it to the generated `dist` branch if its contents have changed. Do not edit `dist` manually. GitHub raw is the primary download; jsDelivr is a fallback mirror and may temporarily lag.

## MonetBox projects

| Project | What you’ll find |
| --- | --- |
| [MonetBox](https://github.com/quiitar/MonetBox) | Android client and stable APK releases. |
| **Community Payloads** | Subscription request adapters and the published catalog. |
| [Community Themes](https://github.com/quiitar/community-themes) | Preview gallery and specification for portable appearance profiles. |

## Credits

Adapter authors are identified in the source JSON. Forward VPN and Happ are named only to identify compatibility profiles; this community project is not an official integration or endorsement by those providers. MonetBox's upstream credits and licensing are documented in the [main project](https://github.com/quiitar/MonetBox).

The source files, catalog, tooling, and documentation in this repository are distributed under [AGPL-3.0-only](LICENSE).
