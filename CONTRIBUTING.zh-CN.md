# 贡献适配器

<p align="center"><a href="CONTRIBUTING.md">English</a> · <a href="CONTRIBUTING.ru.md">Русский</a> · <strong>简体中文</strong></p>

[返回目录](README.zh-CN.md)

## 提交适配器

请仅提交你有权按 [AGPL-3.0-only](LICENSE) 分发的材料。

1. 在[目录](README.zh-CN.md)中检查是否已有所需的适配器。可以参考 [Forward VPN](payloads/forward-vpn.json) 示例，同时遵循 [Schema](schema.json)。
2. 使用 3–64 个字符的稳定小写 ID：首字符为英文字母或数字，后续允许英文字母、数字、点、下划线或连字符。将源文件命名为 `payloads/<id>.json`。订阅会保存所选适配器的 ID，因此未经迁移协调，请勿重命名或删除已发布的适配器。
3. 在 Pull Request 中说明兼容的客户端及版本、适配器作者或维护者、支持的链接协议，以及预期的请求头行为。保留 `schema_version: 1`。版本使用 `MAJOR.MINOR.PATCH` 格式；已发布适配器的内容发生实质性变化时应提高版本，仅修改文档或 JSON 格式时无需提高版本。
4. 在本地验证源文件并检查生成的目录。提交源文件及相应文档变更；添加适配器或修改版本时，请同步更新三种语言 README 中的适配器表格。合并后 CI 会将目录发布到 `dist`。不要提交自动生成的 `bundle.json`。

## 请求头模板

允许使用的请求头名称为 `User-Agent`、`x-hwid`、`x-device-os`、`x-ver-os` 和 `x-device-model`。仅使用 Schema 允许的静态文本和以下占位符。不得提供 URL、凭据、可执行代码或替换后的订阅地址。

| 值 | 占位符 |
| --- | --- |
| 设备标识 | `{{hwid_md5_32}}`, `{{hwid_uuid}}`, `{{device_model}}`, `{{device_os}}`, `{{ver_os}}`, `{{android_ver}}` |
| 应用及设备设置 | `{{app_version}}`, `{{app_build}}`, `{{locale}}`, `{{timezone}}` |

两个 HWID 占位符都会**原样返回**已存储的标识，不会生成新标识或其他哈希值。应用中的设备配置和请求策略仍然有效。v1 格式要求 `parser.exclude_name_regex` 为 `null`；可选的 `dpi_preset_ref` 字段仅用于旧版兼容性，不会应用网络设置。

## 本地验证

使用 Python 和 CI 所用的 JSON Schema 依赖：

```bash
python3 -m pip install jsonschema==4.23.0
python3 scripts/validate.py
python3 -m unittest discover -s tests
python3 scripts/build_index.py
```

验证器检查 Schema、源文件大小、JSON 键的唯一性、整数类型的 Schema 版本，以及 ID 与文件名是否一致。构建脚本会生成包含现有 `schema_version` 和 `payloads` 字段的 `bundle.json`。请保持此数据交换格式不变。本地生成文件已由 Git 忽略。

## 安全地提交反馈

[申请适配器](https://github.com/quiitar/community-payloads/issues/new?template=adapter_request.zh-CN.yml)时，请描述所需格式并提供虚构示例。不要发布真实订阅 URL、访问令牌、私钥、HWID 或未脱敏的日志。安全漏洞请通过 [MonetBox 安全策略](https://github.com/quiitar/MonetBox/security/policy)中的渠道私下报告。

适配器名称仅表示兼容性，不代表与服务商的隶属关系。在适用情况下，请为适配器作者及参考实现保留署名。
