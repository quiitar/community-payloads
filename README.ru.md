<h1 align="center"><img src="docs/branding/readme-cover.png" width="100%" alt="Пайлоады сообщества"></h1>

<p align="center"><strong>Адаптеры подписок для <a href="https://github.com/quiitar/MonetBox">MonetBox</a>, которые поддерживает сообщество.</strong></p>
<p align="center"><a href="README.md">English</a> · <strong>Русский</strong> · <a href="README.zh-CN.md">简体中文</a></p>
<p align="center">
  <a href="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml"><img src="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml/badge.svg?branch=main" alt="Проверка и публикация каталога"></a>
  <a href="schema.json"><img src="https://img.shields.io/badge/Catalog-format_v1-BE715C?style=flat-square" alt="Формат каталога v1"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-AGPL--3.0--only-925A47?style=flat-square" alt="AGPL-3.0-only"></a>
</p>
<p align="center"><strong><a href="https://raw.githubusercontent.com/quiitar/community-payloads/dist/bundle.json">Скачать bundle.json</a></strong> · <a href="https://cdn.jsdelivr.net/gh/quiitar/community-payloads@dist/bundle.json">Зеркало jsDelivr</a> · <a href="CONTRIBUTING.ru.md">Предложить адаптер</a> · <a href="https://github.com/quiitar/community-payloads/issues/new?template=adapter_request.ru.yml">Запросить адаптер</a></p>

## Какой каталог нужен?

- **Community Payloads** (`bundle.json`) — опубликованный каталог адаптеров запросов к подпискам. Он используется при импорте подписок и на экране адаптеров сообщества.
- **[Community Themes](https://github.com/quiitar/community-themes)** (`.monettheme`) — отдельный проект профилей оформления, пока с предварительным форматом v1. Файлы тем не являются ссылками подписок, каталогами адаптеров или сетевыми настройками. В [руководстве по студии тем](https://github.com/quiitar/MonetBox/blob/main/docs/THEME_STUDIO.ru.md) описан редактор оформления, ещё не вышедший в стабильной версии.

## Доступные адаптеры

| Адаптер | Версия | Профиль запроса |
| --- | --- | --- |
| [Forward VPN](payloads/forward-vpn.json) | `1.0.0` | Совместимость с подписками Forward VPN с использованием User-Agent Happ 3.8.0 для Android. |
| [Happ for Android](payloads/happ-android.json) | `1.0.1` | Общий профиль запроса Happ 3.8.0 для Android для совместимых подписок. |

Оба адаптера объявляют схему `happ`. При открытии обычной ссылки подписки `happ://add/` MonetBox может предложить выбрать адаптер. Проприетарные зашифрованные ссылки Happ не поддерживаются. Адаптер — это профиль запроса, а не VPN-провайдер: он не предоставляет доступ к подписке и не гарантирует совместимость с любым сервисом.

## Как использовать адаптер в MonetBox

1. Установите [MonetBox](https://github.com/quiitar/MonetBox/releases) и откройте **Настройки → Адаптеры сообщества**. Выбрать **Адаптеры сообщества** также можно из меню импорта серверов.
2. Нажмите **Обновить** (или **Обновить каталог** в форме импорта), чтобы получить последний опубликованный каталог. Встроенная версия доступна офлайн; неудачное обновление не заменяет последний корректный каталог.
3. Откройте нужную запись и нажмите **Использовать адаптер**. Вставьте URL подписки, выданный вашим провайдером, проверьте выбранный адаптер и подтвердите импорт.
4. Если сохранённая подписка явно сообщает о поддержке только Happ и MonetBox предлагает адаптер Happ, ознакомьтесь с предложением, сохраните адаптер и обновите **ту же подписку**. Не создавайте дубликат ради повторной попытки. Это рекомендация, а не гарантия успешного запроса.

Посмотреть, скопировать или импортировать профиль устройства можно в разделе **Настройки → Профиль устройства (HWID)**. Перед импортом подписки проверьте настройку **Отправлять HWID** и заголовки запроса. Используйте только подписки, к которым у вас есть разрешённый доступ.

## Что может и чего не может адаптер

Адаптер — это декларативный JSON. Он задаёт до пяти разрешённых заголовков запроса подписки и распознаваемые схемы ссылок. Адрес подписки всегда передаёт пользователь. Адаптер не выполняет код, не меняет учётные данные узлов или сетевые настройки и не подменяет адрес подписки. В формате v1 адаптер не может фильтровать серверы по именам; собственные правила импорта и лимиты клиента продолжают действовать.

Плейсхолдеры и правила совместимости описаны в [руководстве для авторов](CONTRIBUTING.ru.md). Не публикуйте в issue или pull request приватные URL подписок, токены, реальные значения HWID, закрытые ключи и неочищенные логи.

## Структура репозитория

| Путь | Назначение |
| --- | --- |
| [`payloads/`](payloads/) | Исходники адаптеров |
| [`schema.json`](schema.json) | JSON Schema формата v1 |
| [`scripts/validate.py`](scripts/validate.py) | Проверка схемы и исходников адаптеров |
| [`scripts/build_index.py`](scripts/build_index.py) | Повторяемая сборка самодостаточного каталога |
| [`tests/`](tests/) | Офлайн-проверки документации и языковых ссылок |
| [`dist/bundle.json`](https://github.com/quiitar/community-payloads/blob/dist/bundle.json) | Опубликованный каталог для MonetBox |

CI проверяет изменения перед публикацией. На ветке `main` он собирает `bundle.json` и публикует его в автоматически формируемой ветке `dist`, если содержимое изменилось. Не редактируйте `dist` вручную. Основной источник — GitHub raw; резервное зеркало jsDelivr может временно отставать.

## Проекты MonetBox

| Проект | Что внутри |
| --- | --- |
| [MonetBox](https://github.com/quiitar/MonetBox) | Клиент для Android и стабильные APK. |
| **Community Payloads** | Адаптеры HTTP-запросов к подпискам и опубликованный каталог. |
| [Community Themes](https://github.com/quiitar/community-themes) | Галерея примеров и предварительная спецификация переносимых профилей оформления. |

## Авторы и благодарности

Авторы адаптеров указаны в исходных JSON-файлах. Названия Forward VPN и Happ обозначают профили совместимости; каталог сообщества не является официальной интеграцией или одобрением этих провайдеров. Сведения об авторах и лицензировании проекта MonetBox доступны в [основном репозитории](https://github.com/quiitar/MonetBox).

Исходники адаптеров, каталог, инструменты и документация распространяются по [AGPL-3.0-only](LICENSE).
