<h1 align="center"><img src="docs/branding/readme-cover.png" width="100%" alt="Community Payloads"></h1>

<p align="center"><strong>Адаптеры подписок для <a href="https://github.com/quiitar/MonetBox">MonetBox</a>, которые поддерживает сообщество.</strong></p>
<p align="center"><a href="README.md">English</a> · <strong>Русский</strong></p>
<p align="center">
  <a href="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml"><img src="https://github.com/quiitar/community-payloads/actions/workflows/validate.yml/badge.svg?branch=main" alt="Проверка и публикация каталога"></a>
  <a href="schema.json"><img src="https://img.shields.io/badge/Catalog-format_v1-BE715C?style=flat-square" alt="Формат каталога v1"></a>
</p>
<p align="center"><strong><a href="https://raw.githubusercontent.com/quiitar/community-payloads/dist/bundle.json">Скачать bundle.json</a></strong> · <a href="https://cdn.jsdelivr.net/gh/quiitar/community-payloads@dist/bundle.json">Зеркало jsDelivr</a> · <a href="CONTRIBUTING.md#как-добавить-адаптер">Предложить адаптер</a> · <a href="https://github.com/quiitar/community-payloads/issues/new?template=adapter_request.yml">Запросить адаптер</a></p>

## Доступные адаптеры

| Адаптер | Версия | Когда использовать |
| --- | --- | --- |
| [Forward VPN](payloads/forward-vpn.json) | `1.0.0` | Для импорта подписки Forward VPN с профилем HTTP-запроса Happ 3.8.0 для Android. |
| [Happ for Android](payloads/happ-android.json) | `1.0.1` | Чтобы попробовать стандартный профиль запроса Happ 3.8.0 для Android с совместимой подпиской. |

Оба адаптера объявляют схему `happ`. Для обычной ссылки `happ://add/` MonetBox предложит выбрать адаптер в форме импорта. Зашифрованные ссылки Happ не поддерживаются.

## Как использовать адаптер в MonetBox

1. Откройте **Адаптеры** и выберите нужную запись. Кнопка **Обновить каталог** загрузит последний опубликованный файл. Встроенный каталог доступен офлайн.
2. Нажмите **Использовать адаптер** и вставьте URL подписки, полученный у провайдера.
3. Проверьте выбранный адаптер и подтвердите импорт. Заголовки устройства можно посмотреть или импортировать в настройках профиля устройства.

## Что задаёт адаптер

Адаптер — это декларативный JSON. Он задаёт заголовки запроса из списка пяти разрешённых и объявляет схемы ссылок. Адрес подписки передаёт пользователь. Адаптер не может выполнять код, менять сетевые настройки или учётные данные узлов. Формат v1 импортирует все валидные серверы независимо от их имён.

## Структура репозитория

| Путь | Назначение |
| --- | --- |
| [`payloads/`](payloads/) | Исходники адаптеров |
| [`schema.json`](schema.json) | JSON Schema для адаптеров формата v1 |
| [`scripts/validate.py`](scripts/validate.py) | Проверка схемы и исходных адаптеров |
| [`scripts/build_index.py`](scripts/build_index.py) | Повторяемая сборка каталога с полными объектами адаптеров |
| [`dist/bundle.json`](https://github.com/quiitar/community-payloads/blob/dist/bundle.json) | Опубликованный каталог для MonetBox |

CI проверяет исходники в pull request. Когда изменение попадает в `main`, CI публикует полный `bundle.json` в `dist`. Плейсхолдеры и команды проверки собраны в [руководстве по участию](CONTRIBUTING.md#как-добавить-адаптер).
