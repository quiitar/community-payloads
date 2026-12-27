<h1 align="center"><img src="docs/branding/readme-cover.png" width="100%" alt="社区适配器目录"></h1>

<p align="center"><strong>由社区维护的 <a href="https://github.com/quiitar/MonetBox">MonetBox</a> 订阅适配器目录。</strong></p>
<p align="center"><a href="README.md">English</a> · <a href="README.ru.md">Русский</a> · <strong>简体中文</strong></p>
<p align="center">
  <a href="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml"><img src="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml/badge.svg?branch=main" alt="目录验证与发布状态"></a>
  <a href="schema.json"><img src="https://img.shields.io/badge/Catalog-format_v1-BE715C?style=flat-square" alt="目录格式 v1"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-AGPL--3.0--only-925A47?style=flat-square" alt="AGPL-3.0-only"></a>
</p>
<p align="center"><strong><a href="https://raw.githubusercontent.com/quiitar/community-payloads/dist/bundle.json">下载 bundle.json</a></strong> · <a href="https://cdn.jsdelivr.net/gh/quiitar/community-payloads@dist/bundle.json">jsDelivr 镜像</a> · <a href="CONTRIBUTING.zh-CN.md">贡献适配器</a> · <a href="https://github.com/quiitar/community-payloads/issues/new?template=adapter_request.zh-CN.yml">申请适配器</a></p>

## 我需要哪个目录？

- **Community Payloads**（`bundle.json`）是已发布的订阅请求适配器目录，用于订阅导入和社区适配器页面。
- **[Community Themes](https://github.com/quiitar/community-themes)**（`.monettheme`）是独立的外观配置项目，目前仅为 v1 格式预览。主题文件并非订阅链接、适配器目录或网络设置。[主题工作室开发指南](https://github.com/quiitar/MonetBox/blob/main/docs/THEME_STUDIO.zh-CN.md)介绍尚未在稳定版发布的外观编辑器。

## 可用适配器

| 适配器 | 版本 | 请求配置 |
| --- | --- | --- |
| [Forward VPN](payloads/forward-vpn.json) | `1.0.0` | 使用 Happ 3.8.0 Android User-Agent 兼容 Forward VPN 订阅。 |
| [Happ for Android](payloads/happ-android.json) | `1.0.1` | 通用 Happ 3.8.0 Android 请求配置，适用于兼容订阅。 |

两个适配器均声明 `happ` 链接协议。当打开普通的 `happ://add/` 订阅链接时，MonetBox 可以提供适配器选择。不支持 Happ 的专有加密链接。适配器是请求配置，不是 VPN 服务，不会授予订阅访问权限，也无法保证与所有服务商兼容。

## 在 MonetBox 中使用适配器

1. 安装 [MonetBox](https://github.com/quiitar/MonetBox/releases)，打开 **设置 → 社区适配器**。也可以在服务器导入菜单中选择 **社区适配器**。
2. 点按 **更新**（导入界面中的 **更新目录**），获取最新发布的目录。内置目录支持离线使用；刷新失败不会覆盖上一次有效的目录。
3. 打开所需的适配器，点按 **使用此适配器**。输入服务商提供的订阅 URL，核对适配器后确认导入。
4. 如果已保存的订阅明确提示仅支持 Happ，且 MonetBox 提供了 Happ 适配器建议，请查看建议、保存适配器，再刷新**同一条订阅**。不必为重试创建重复订阅。这是兼容性建议，并不保证请求成功。

可以在 **设置 → 设备配置（HWID）** 中查看、复制或导入设备配置。导入订阅前，请检查 **发送 HWID** 设置和请求头。请仅使用有权访问的订阅。

## 适配器可以做什么、不可以做什么

每个适配器都是声明式 JSON，指定最多五个允许的订阅请求头和可识别的链接协议。订阅地址始终由用户提供。适配器无法执行代码、修改节点凭据或网络设置，也不能替换订阅地址。v1 格式不允许适配器按节点名称筛选，客户端自身的导入规则和限制仍然有效。

占位符及兼容性规则请参阅[贡献指南](CONTRIBUTING.zh-CN.md)。请勿在 Issue 或 Pull Request 中发布私人订阅 URL、访问令牌、真实 HWID、私钥或未脱敏的日志。

## 仓库结构

| 路径 | 用途 |
| --- | --- |
| [`payloads/`](payloads/) | 可编辑的适配器源文件 |
| [`schema.json`](schema.json) | v1 格式的 JSON Schema |
| [`scripts/validate.py`](scripts/validate.py) | 验证 Schema 和适配器源文件 |
| [`scripts/build_index.py`](scripts/build_index.py) | 生成可复现的完整目录 |
| [`tests/`](tests/) | 离线文档和语言链接测试 |
| [`dist/bundle.json`](https://github.com/quiitar/community-payloads/blob/dist/bundle.json) | MonetBox 使用的已发布目录 |

CI 会在发布前验证贡献内容。在 `main` 分支上，CI 生成 `bundle.json`，并在内容发生变化时发布到自动生成的 `dist` 分支。请勿手动编辑 `dist`。GitHub raw 为主要下载源，jsDelivr 为备用镜像，镜像内容可能暂时滞后。

## MonetBox 项目

| 项目 | 内容 |
| --- | --- |
| [MonetBox](https://github.com/quiitar/MonetBox) | Android 客户端与稳定版 APK。 |
| **Community Payloads** | 订阅请求适配器与已发布的目录。 |
| [Community Themes](https://github.com/quiitar/community-themes) | 外观配置画廊与便携主题格式预览。 |

## 致谢

适配器作者标注在源 JSON 文件中。Forward VPN 和 Happ 的名称仅用于标识兼容性请求配置；此社区项目并非这些服务商的官方集成，也不代表其认可。MonetBox 的上游项目致谢和许可信息请参阅[主项目仓库](https://github.com/quiitar/MonetBox)。

适配器源文件、目录、工具和文档采用 [AGPL-3.0-only](LICENSE)。
