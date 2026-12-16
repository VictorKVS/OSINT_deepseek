# OSINT Factory — универсальная поисково-аналитическая система

**Защищённая платформа поиска, верификации, исследования и подготовки доказательных знаний для людей и AI-агентов.**

[Главный README](../../README.md) · [Полное оглавление](NAVIGATION.md) · [Портал проекта](https://osint-factory-research.cocmosxx2.chatgpt.site) · [ALINA Knowledge Studio](https://github.com/VictorKVS/alina-knowledge-worker)

## 1. Идея проекта

**[Паспорт идеи OSF-IDEA-001](dist/docs/idea.md)** — проблема, цели, пользователи, источники, ценность, ограничения, связь с ALINA.
OSINT Factory принимает исследовательский вопрос, строит план, выбирает допущенные инструменты и источники, фиксирует наблюдения и их происхождение, выявляет противоречия и формирует доказательный материал. Решение о принятии знаний остаётся за человеком/ALINA в отдельной разрешённой процедуре.

![Концептуальный цикл исследования](dist/assets/process.png)

## 2. Product Manager

**[Главная страница продуктового менеджера — PM-01…15](product-manager/README.md)** — потребности, сегменты, рынок труда, альтернативы, технологии, экономика, риски, решение. [Академический альбом](product-manager/academic/README.md) · [Интервью](product-manager/interviews/README.md) · [Ревизия](product-manager/research-review-2026-12-15.md) · [План Discovery](product-manager/discovery-plan.md).

Продуктовые линии: [Competitive Intelligence](dist/docs/commercial-intelligence.md), [Business Risk Intelligence](product-manager/business-risk-intelligence/README.md), научные/инженерные/нормативные исследования, корпоративный анализ, [Person Intelligence](dist/docs/person-intelligence.md) с отдельным допуском, CTI/DRP, подготовка знаний для ALINA. [Референс Масаловича](research/masalovich-avalanche/README.md) и [дополнительный CyberED](research/cybered/README.md) являются исследовательскими ориентирами, не внедрёнными системами.

## 3. Системное ТЗ и архитектура

[ТЗ OSF-TZ-001 v1.0](dist/docs/technical-specification.md) · [RTM](dist/docs/requirements-traceability.csv) · [Арсенал и Linux](dist/docs/tool-arsenal.md) · [Концептуальный остов](research/masalovich-avalanche/02-reference-architecture.md) · [План приёмки](dist/docs/acceptance-plan.md).

Проект содержит 53 FR, 14 NFR, 10 логических компонентов; архитектурные контракты и полная квалификация впереди. [Дорожная карта](dist/docs/roadmap.md) · [Дневник](dist/docs/diary.md).

## 4. Демонстрация и исходные материалы

[Инженерное досье](dist/docs/README.md) · [Статическая локальная демонстрация](dist/index.html) · [Отчёт исторических проверок](TEST_REPORT.md). Открыть локально dist/index.html; это не рабочий поисковый backend. Изображения — концептуальные схемы, не скриншоты готовой OSINT-системы.

**Внимание:** make_docs.py и связанные генераторы относятся к раннему статическому комплекту. Они могут перезаписать dist/docs, включая более свежие ручные материалы и навигацию. До отдельной синхронизации шаблонов не запускать их поверх канонической ветки: выгружать/пересобирать только в отдельной рабочей копии, проверять diff. Исторический ZIP и портал не обновлялись этим изменением.

## 5. Текущее состояние

- Целевая платформа: Discovery (M0), подготовлены идея, 15 PM-материалов и проект ТЗ.
- Реальные интервью, разрешённый пилот, детальная архитектура, экономика инвестиций и промышленная квалификация не завершены.
- DEV v1 OSINT-агента и его M5 Telegram Radar — отдельная утверждённая инженерная линия. Не присваивать показатели DEV всему будущему продукту.

## Сведения о первоначальной сборке портала

<details>
<summary>Исторический README портала (команды сборки — см. предупреждение выше)</summary>

Открыть `dist/index.html` локально. Документы — [dist/docs/README.md](dist/docs/README.md). Графические материалы — dist/assets/. Статическая версия без backend, авторизованных источников или реального поиска. Для обновления оригинальных диаграмм: Python 3 с Pillow и DejaVu Sans; `python make_assets.py`. Для пересборки документов и архива: Node.js и Python 3, `python make_docs.py`. Исходные данные в `dist/data.js`.

## Product Manager — исследования и экономика

**[Business Risk Intelligence — коммерческая разведка и бизнес-угрозы](product-manager/business-risk-intelligence/README.md)** — отдельный продукт с PIR, тематическим мониторингом, доказательствами и реакцией; пример деревянного домостроения, Discovery.

**[README продуктового менеджера](product-manager/README.md)** — реестр PM-01…15, проверяемые источники и ссылки на исходные материалы. [Ревизия исследований 15.12.2026](product-manager/research-review-2026-12-15.md) · [План Discovery, пилота и сметы WBS](product-manager/discovery-plan.md). Статус: GO к Discovery и ограниченному пилоту, не к промышленной разработке. [Системное ТЗ](dist/docs/technical-specification.md) — проект для согласования.

**[Академический альбом Product Discovery PM-01…15](product-manager/academic/README.md)** — v1.0, все 15 документов, библиография, смета и проверенная арифметика. Эмпирическая валидация предстоит.

## Профессиональный остов аналитического центра

**[Андрей Масалович (КиберДед) — Avalanche](research/masalovich-avalanche/README.md)** — уточнённый основной референс: ситуационная аналитика, опубликованные отраслевые кейсы, собственная модель OSF и план квалификации. Не утверждённая архитектура, закупка или интеграция.

[Дополнительный образовательный референс CyberED / Сайберус (не КиберДед)](research/cybered/README.md) — учебно-организационный ориентир, четыре уровня аналитической продукции, профили LAB/TEAM/CORPORATE/PUBLIC-SECTOR, привязка к компонентам, сценарии квалификации, предложения CR. ТЗ и согласованный scope не изменены.

</details>

[На главную](../../README.md) · [Полное оглавление](NAVIGATION.md)
