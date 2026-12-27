# Contributing an adapter

[Как добавить адаптер](#как-добавить-адаптер)

1. Use [Forward VPN](payloads/forward-vpn.json) as a starting point and check the [schema](schema.json). Use a stable, lowercase ID and name the file `payloads/<id>.json`.
2. Document the compatible client and version in your pull request. Use placeholder values and dummy data in examples. For changes to an existing adapter, keep its ID and bump its version.
3. Validate locally with `python3 scripts/validate.py` after installing the dependency with `python3 -m pip install jsonschema==4.23.0`. To inspect the generated catalog, also run `python3 scripts/build_index.py`. CI publishes the bundle after merge.
4. Keep subscription URLs, access tokens, private keys, HWIDs and unredacted logs out of the pull request. Report vulnerabilities in the app privately via the [MonetBox security policy](https://github.com/quiitar/MonetBox/security/policy).

## Header templates

Allowed headers are `User-Agent`, `x-hwid`, `x-device-os`, `x-ver-os`, and `x-device-model`.

| Values | Placeholders |
| --- | --- |
| Device identity | `{{hwid_md5_32}}`, `{{hwid_uuid}}`, `{{device_model}}`, `{{device_os}}`, `{{ver_os}}`, `{{android_ver}}` |
| App and device settings | `{{app_version}}`, `{{app_build}}`, `{{locale}}`, `{{timezone}}` |

Both HWID placeholders return the stored identifier verbatim. Version 1 requires `parser.exclude_name_regex` to be `null`. The optional `dpi_preset_ref` field is legacy metadata and does not apply network settings.

## Как добавить адаптер

1. Возьмите за основу [Forward VPN](payloads/forward-vpn.json) и сверяйтесь со [схемой](schema.json). Выберите стабильный ID в нижнем регистре и назовите файл `payloads/<id>.json`.
2. Укажите в pull request совместимый клиент и его версию. В примерах используйте плейсхолдеры и вымышленные данные. При обновлении существующего адаптера сохраните его ID и повысьте версию.
3. Установите зависимость командой `python3 -m pip install jsonschema==4.23.0` и проверьте файлы через `python3 scripts/validate.py`. Для проверки собранного каталога запустите `python3 scripts/build_index.py`. После слияния каталог опубликует CI.
4. Не включайте в pull request URL подписок, токены, приватные ключи, значения HWID и логи без очистки. Уязвимости клиента сообщайте в приватном порядке по [политике безопасности MonetBox](https://github.com/quiitar/MonetBox/security/policy).

Разрешённые заголовки и переменные перечислены в [таблице плейсхолдеров](#header-templates). Оба плейсхолдера HWID возвращают сохранённый идентификатор без изменений. В формате v1 поле `parser.exclude_name_regex` должно быть `null`. Необязательное поле `dpi_preset_ref` сохраняется для совместимости и не меняет сетевые настройки.
