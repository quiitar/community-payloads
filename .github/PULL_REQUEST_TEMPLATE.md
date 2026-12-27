## Adapter and compatibility · Адаптер и совместимость · 适配器与兼容性

<!--
English: Share the adapter ID, compatible client/version, and what changed. Use dummy data.
Русский: Укажите ID адаптера, совместимый клиент и версию, опишите изменения. Используйте вымышленные данные.
简体中文：请注明适配器 ID、兼容客户端及版本，并说明改动。请使用虚构数据。
-->

## Verification · Проверка · 验证

- [ ] I can distribute the submitted material under [AGPL-3.0-only](../LICENSE). / У меня есть право распространять материалы по AGPL-3.0-only. / 我有权按 AGPL-3.0-only 分发投稿材料。

- [ ] `python3 scripts/validate.py`, `python3 -m unittest discover -s tests`, `python3 scripts/build_index.py` pass / проходят / 均通过。
- [ ] Existing adapter ID is retained; the version increases for a semantic change. / ID существующего адаптера сохраняется, версия повышается при содержательном изменении. / 保留现有适配器 ID，实质性变更时提高版本。
- [ ] Only allowlisted headers and placeholders are used. / Используются только разрешённые заголовки и плейсхолдеры. / 仅使用允许的请求头及占位符。
- [ ] `parser.exclude_name_regex` is `null` / равен `null` / 为 `null`。
- [ ] No private subscription URLs, credentials, actual HWIDs, private logs or generated bundle. / Нет приватных URL подписок, учётных данных, реальных HWID, приватных логов или сгенерированного каталога. / 不含私人订阅 URL、凭据、真实 HWID、私人日志或生成的目录文件。

Contribution guide · Руководство для авторов · 贡献指南:
[English](https://github.com/quiitar/community-payloads/blob/main/CONTRIBUTING.md) · [Русский](https://github.com/quiitar/community-payloads/blob/main/CONTRIBUTING.ru.md) · [简体中文](https://github.com/quiitar/community-payloads/blob/main/CONTRIBUTING.zh-CN.md)
