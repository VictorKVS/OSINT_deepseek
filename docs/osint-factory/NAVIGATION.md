# OSINT Factory — единое оглавление проекта

[Главный README](../../README.md) · [Описание проекта](README.md) · [Идея](dist/docs/idea.md) · [Product Manager](product-manager/README.md) · [ТЗ](dist/docs/technical-specification.md) · [Дневник](dist/docs/diary.md) · [ALINA](https://github.com/VictorKVS/alina-knowledge-worker)

**16.12.2026 · Индекс документации целевой платформы (Discovery)**. Документы перечислены по смысловым блокам; каждый Markdown-документ ниже имеет путь возврата. CSV, скрипты и изображения открываются из соответствующих страниц, а возвращаться к этим страницам можно через оглавление или браузер. Не смешивать проект целевой платформы и замороженный DEV v1 существующего OSINT-агента.

## Маршрут проектирования

| Шаг | Вход | Результат / ворота |
|---|---|---|
| 1. Идея | [Паспорт](dist/docs/idea.md) | Согласование целей, пользователей и границ |
| 2. Продуктовый менеджер | [PM-01…15](product-manager/README.md) | Интервью, аналоги, WBS, экономика, риски, GO/PIVOT/NO-GO; пока GO к Discovery |
| 3. Бизнес-анализ | [OSF-BA-001](business-analysis/README.md) | 36 областей, 108 задач, BR и процессы; проект для согласования |
| 4. Системное ТЗ | [OSF-TZ-001](dist/docs/technical-specification.md), [RTM](dist/docs/requirements-traceability.csv) | Проект для согласования, не утверждённые новые требования |
| 5. Архитектурный проект | [Концептуальный остов](research/masalovich-avalanche/02-reference-architecture.md), [арсенал](dist/docs/tool-arsenal.md) | Детализация C4/UML, ADR, информационные и API-контракты; предстоит для полной платформы |
| 6. Реализация и квалификация | [План приёмки](dist/docs/acceptance-plan.md), [дорожная карта](dist/docs/roadmap.md) | Реализация по согласованному подмножеству; не выдавать проектные проверки за результаты |
| 7. Эксплуатация и развитие | [Дневник](dist/docs/diary.md) | Доказательства, обратная связь; промышленная квалификация впереди |

## Идея, предмет, регламент и контур проекта

- [OSINT Factory — research portal](README.md)
- [Паспорт идеи OSF-IDEA-001 v0.5](dist/docs/idea.md)
- [Регламент доказательности OSF-REG-001](dist/docs/evidence-standard.md)
- [OSF-PI-001 — Исследования физических лиц (Person Intelligence) v0.1](dist/docs/person-intelligence.md)
- [OSF-CI-001 — Коммерческая разведка и сравнительные исследования v0.1](dist/docs/commercial-intelligence.md)
- [Инженерный план](dist/docs/roadmap.md)
- [Дневник разработчика](dist/docs/diary.md)

## Product Manager — исследование рынка, экономика и решение

- [OSINT Factory · Product Manager](product-manager/README.md)
- [OSF-PM-REV-001 — Ревизия исследований и доказательств](product-manager/research-review-2026-12-15.md)
- [OSF-PM-PLAN-001 — Следующий Discovery, пилот и критерии решения](product-manager/discovery-plan.md)
- [Рынок и потребности OSF-PM-01/03](dist/docs/market.md)
- [OSF-PM-02 — Сегментация и оценка целевого рынка v0.2](dist/docs/segments.md)
- [OSF-PM-06 — Исследование реальных закупок v0.2](dist/docs/procurement.md)
- [Конкуренты OSF-PM-04](dist/docs/competitors.md)
- [TAM / SAM / SOM OSF-PM-06](dist/docs/market-size.md)
- [Финансовая модель OSF-PM-09/12](dist/docs/economy.md)
- [Научные источники и реестр доказательств](dist/docs/sources.md)

## Академический альбом PM-01…15

- [OSINT Factory — академический альбом Product Discovery](product-manager/academic/README.md)
- [OSF-PM-01 — Исследование потребностей](product-manager/academic/PM-01-needs.md)
- [OSF-PM-02 — Сегментация, ICP и позиционирование](product-manager/academic/PM-02-segmentation.md)
- [OSF-PM-03 — Рынок труда и требования к функциям](product-manager/academic/PM-03-labor.md)
- [OSF-PM-04 — Конкурентная среда и сравнительное исследование](product-manager/academic/PM-04-competitors.md)
- [OSF-PM-05 — Технологии, арсенал и make/buy/reuse](product-manager/academic/PM-05-technology.md)
- [OSF-PM-06 — TAM / SAM / SOM, смежные бюджеты](product-manager/academic/PM-06-market-size.md)
- [OSF-PM-07 — Ценностное предложение и измерение полезности](product-manager/academic/PM-07-value.md)
- [OSF-PM-08 — Бизнес-модель, тарифы и продажи](product-manager/academic/PM-08-business-model.md)
- [OSF-PM-09 — Оценка инвестиций разработки (WBS)](product-manager/academic/PM-09-capex.md)
- [OSF-PM-10 — Эксплуатационные затраты, unit economics и TCO](product-manager/academic/PM-10-opex.md)
- [OSF-PM-11 — Прогноз выручки по когортам](product-manager/academic/PM-11-revenue.md)
- [OSF-PM-12 — Финансовая модель и движение денежных средств](product-manager/academic/PM-12-cashflow.md)
- [OSF-PM-13 — Безубыточность, окупаемость, NPV и ROI](product-manager/academic/PM-13-returns.md)
- [OSF-PM-14 — Реестр продуктовых, экономических и технологических рисков](product-manager/academic/PM-14-risks.md)
- [OSF-PM-15 — Меморандум GO / PIVOT / NO-GO](product-manager/academic/PM-15-decision.md)
- [Библиография и нормативно-методическая основа](product-manager/academic/bibliography.md)
- [OSF-PM-MODEL-TEST-001 — протокол воспроизводимости](product-manager/academic/models/verification.md)

## Интервью и методики клиента

- [OSF-PM-INTERVIEW-001 — Комплект опросных листов OSINT Factory](product-manager/interviews/README.md)
- [OSF-Q-00 — Общий опросник — задача, процесс, ценность и пользовательские требования](product-manager/interviews/00-common.md)
- [OSF-Q-01 — Коммерческие исследования и конкуренты](product-manager/interviews/01-commercial.md)
- [OSF-Q-02 — Медиа, видео, тренды и контент](product-manager/interviews/02-media.md)
- [OSF-Q-03 — Научные и патентно-технологические исследования](product-manager/interviews/03-science.md)
- [OSF-Q-04 — Инженерный анализ и технические решения](product-manager/interviews/04-engineering.md)
- [OSF-Q-05 — Нормативно-правовые исследования и комплаенс](product-manager/interviews/05-legal.md)
- [OSF-Q-06 — Корпоративная разведка, контрагенты и antifraud](product-manager/interviews/06-corporate.md)
- [OSF-Q-07 — Проверка разрешённых профессиональных сведений о физлице](product-manager/interviews/07-person.md)
- [OSF-Q-08 — Киберразведка, DRP и защитный анализ инфраструктуры](product-manager/interviews/08-cti.md)
- [OSF-Q-09 — ALINA — поиск и подготовка знаний для AI-агентов](product-manager/interviews/09-alina.md)
- [OSF-Q-10 — Интеграции, Linux, инструменты и управление арсеналом](product-manager/interviews/10-arsenal.md)
- [OSF-Q-11 — Покупатель, руководитель и согласующие подразделения](product-manager/interviews/11-buyer.md)
- [OSF-Q-RTM-001 — Матрица трассировки пользовательских карточек к ТЗ](product-manager/interviews/feature-traceability.md)
- [OSF-PM-INTERVIEW-METHOD-001 — Методика исследования и обращения с требованиями клиента](product-manager/interviews/methodology.md)

## Business Risk Intelligence — отдельная продуктовая линия

- [OSF-BRI-001 — Business Risk Intelligence](product-manager/business-risk-intelligence/README.md)
- [01. Паспорт и операционная модель BRI](product-manager/business-risk-intelligence/01-operating-model.md)
- [02. Отраслевой пакет: деревянное домостроение](product-manager/business-risk-intelligence/02-wood-construction.md)
- [03. Кандидатное ТЗ и квалификация OSF-BRI](product-manager/business-risk-intelligence/03-requirements-and-tests.md)
- [04. Продуктовое исследование: потребности, интервью, экономика](product-manager/business-risk-intelligence/04-discovery-economics.md)
- [05. Источники BRI](product-manager/business-risk-intelligence/sources.md)

## Референс — Масалович / Avalanche

- [OSF-REF-002 — Андрей Масалович и Avalanche («Лавина»)](research/masalovich-avalanche/README.md)
- [01. Андрей Масалович, Avalanche и ситуационные центры](research/masalovich-avalanche/01-research.md)
- [02. OSF — проект ситуационно-аналитического центра](research/masalovich-avalanche/02-reference-architecture.md)
- [03. План квалификации и кандидаты изменений OSF-REF-002](research/masalovich-avalanche/03-qualification-and-cr.md)
- [04. Реестр источников OSF-REF-002](research/masalovich-avalanche/sources.md)

## Дополнительный образовательный референс — CyberED

- [OSF-CYBERED-001 — Профессиональная модель OSINT / CTI центра](research/cybered/README.md)
- [OSF-CYBERED-RES-001 — Исследование CyberED и экосистемы «Сайберус»](research/cybered/01-research.md)
- [OSF-OPS-CONCEPT-001 — Организационная модель аналитического центра OSINT Factory](research/cybered/02-operating-model.md)
- [OSF-ARCH-OSTOV-001 — Архитектурный остов OSINT Factory на основе профессионального процесса](research/cybered/03-architecture-skeleton.md)
- [OSF-QL-LAB-001 — Учебно-квалификационный полигон аналитического центра](research/cybered/04-qualification.md)
- [OSF-CYBERED-CR-001 — Кандидаты изменений ТЗ и реестр решений](research/cybered/05-requirement-candidates.md)
- [OSF-CYBERED-SOURCES-001 — Реестр проверенных открытых источников](research/cybered/sources.md)

## Бизнес-анализ (проект OSF-BA-001)

- [OSF-BA-001 — Бизнес-анализ универсальной поисково-аналитической платформы](business-analysis/README.md)
- [01. Бизнес-контекст, цели и участники](business-analysis/01-business-context.md)
- [02. Таксономия исследовательских задач и предметных профилей](business-analysis/02-search-task-catalog.md)
- [03. AS-IS / TO-BE, бизнес-процессы и RACI](business-analysis/03-business-processes.md)
- [04. Кандидатные бизнес-требования и RTM](business-analysis/04-business-requirements.md)
- [05. Бизнес-ценность, KPI, риски и пилот](business-analysis/05-value-kpi-pilot.md)
- [06. Источники, область допустимости и границы применения](business-analysis/06-source-and-risk-policy.md)
- [07. Методологические источники и применимость](business-analysis/sources.md)
- [search-task-register.csv](business-analysis/search-task-register.csv)
- [business-requirements.csv](business-analysis/business-requirements.csv)
- [domain-traceability.csv](business-analysis/domain-traceability.csv)

## Системное ТЗ, арсенал и испытания

- [OSINT Factory — инженерное досье](dist/docs/README.md)
- [OSF-TZ-001 — Техническое задание на создание OSINT Factory](dist/docs/technical-specification.md)
- [OSF-TZ-TEST-001 — План квалификации и приёмки](dist/docs/acceptance-plan.md)
- [OSF-TOOL-001 — Центр подключения арсенала инструментов v0.1](dist/docs/tool-arsenal.md)
- [OSF-TOOL-TEST-001 — план квалификации инструментального контура](dist/docs/tool-arsenal-tests.md)
- [OSF-CI-TEST-001 — критерии приёмки коммерческого контура](dist/docs/commercial-tests.md)
- [Локальная проверка портала](TEST_REPORT.md)

## Данные, модели и иллюстрации

- [dist/assets/research-network.png](dist/assets/research-network.png) — [OSINT Factory — инженерное досье](dist/docs/README.md)
- [dist/docs/vacancies.csv](dist/docs/vacancies.csv) — [OSINT Factory — инженерное досье](dist/docs/README.md)
- [dist/docs/competitors.csv](dist/docs/competitors.csv) — [OSINT Factory — инженерное досье](dist/docs/README.md)
- [dist/docs/sources.csv](dist/docs/sources.csv) — [OSINT Factory — инженерное досье](dist/docs/README.md)
- [dist/docs/financial-assumptions.csv](dist/docs/financial-assumptions.csv) — [OSINT Factory — инженерное досье](dist/docs/README.md)
- [dist/docs/procurement.csv](dist/docs/procurement.csv) — [OSINT Factory — инженерное досье](dist/docs/README.md)
- [dist/docs/segment-assumptions.csv](dist/docs/segment-assumptions.csv) — [OSINT Factory — инженерное досье](dist/docs/README.md)
- [dist/docs/tool-arsenal.csv](dist/docs/tool-arsenal.csv) — [OSINT Factory — инженерное досье](dist/docs/README.md)
- [dist/docs/requirements-traceability.csv](dist/docs/requirements-traceability.csv) — [OSINT Factory — инженерное досье](dist/docs/README.md)
- [dist/assets/process.png](dist/assets/process.png) — [Паспорт идеи OSF-IDEA-001 v0.5](dist/docs/idea.md)
- [product-manager/interviews/templates/change-register-template.csv](product-manager/interviews/templates/change-register-template.csv) — [OSINT Factory · Product Manager](product-manager/README.md)
- [product-manager/academic/models/wbs.csv](product-manager/academic/models/wbs.csv) — [OSINT Factory — академический альбом Product Discovery](product-manager/academic/README.md)
- [product-manager/academic/models/scenarios.csv](product-manager/academic/models/scenarios.csv) — [OSINT Factory — академический альбом Product Discovery](product-manager/academic/README.md)
- [product-manager/academic/models/monthly-cashflow.csv](product-manager/academic/models/monthly-cashflow.csv) — [OSINT Factory — академический альбом Product Discovery](product-manager/academic/README.md)
- [product-manager/academic/models/calculate.py](product-manager/academic/models/calculate.py) — [OSINT Factory — академический альбом Product Discovery](product-manager/academic/README.md)
- [product-manager/interviews/templates/feature-catalog.csv](product-manager/interviews/templates/feature-catalog.csv) — [OSF-PM-INTERVIEW-001 — Комплект опросных листов OSINT Factory](product-manager/interviews/README.md)
- [product-manager/interviews/templates/interview-log-template.csv](product-manager/interviews/templates/interview-log-template.csv) — [OSF-PM-INTERVIEW-001 — Комплект опросных листов OSINT Factory](product-manager/interviews/README.md)
- [product-manager/interviews/templates/response-template.csv](product-manager/interviews/templates/response-template.csv) — [OSF-PM-INTERVIEW-001 — Комплект опросных листов OSINT Factory](product-manager/interviews/README.md)
- [product-manager/interviews/templates/pilot-metrics-template.csv](product-manager/interviews/templates/pilot-metrics-template.csv) — [OSF-PM-INTERVIEW-001 — Комплект опросных листов OSINT Factory](product-manager/interviews/README.md)
- [product-manager/business-risk-intelligence/templates/pir-register.csv](product-manager/business-risk-intelligence/templates/pir-register.csv) — [OSF-BRI-001 — Business Risk Intelligence](product-manager/business-risk-intelligence/README.md)
- [product-manager/business-risk-intelligence/templates/wood-pir-example.csv](product-manager/business-risk-intelligence/templates/wood-pir-example.csv) — [OSF-BRI-001 — Business Risk Intelligence](product-manager/business-risk-intelligence/README.md)
- [product-manager/business-risk-intelligence/templates/signal-register.csv](product-manager/business-risk-intelligence/templates/signal-register.csv) — [OSF-BRI-001 — Business Risk Intelligence](product-manager/business-risk-intelligence/README.md)
- [product-manager/business-risk-intelligence/templates/action-register.csv](product-manager/business-risk-intelligence/templates/action-register.csv) — [OSF-BRI-001 — Business Risk Intelligence](product-manager/business-risk-intelligence/README.md)

## Исходные шаблоны генератора (технические исходники)

Не использовать как отдельные редакции требований. Относительные ссылки внутри исходников рассчитаны на копирование в dist/docs. В качестве читательских документов используйте правую колонку; шаблоны сохранены без изменений, чтобы не нарушить сборку.

| Исходник | Читательская версия |
|---|---|
| [content/acceptance-plan.md](content/acceptance-plan.md) | [acceptance-plan.md](dist/docs/acceptance-plan.md) |
| [content/commercial-intelligence.md](content/commercial-intelligence.md) | [commercial-intelligence.md](dist/docs/commercial-intelligence.md) |
| [content/commercial-tests.md](content/commercial-tests.md) | [commercial-tests.md](dist/docs/commercial-tests.md) |
| [content/person-intelligence.md](content/person-intelligence.md) | [person-intelligence.md](dist/docs/person-intelligence.md) |
| [content/technical-specification.md](content/technical-specification.md) | [technical-specification.md](dist/docs/technical-specification.md) |
| [content/tool-arsenal-tests.md](content/tool-arsenal-tests.md) | [tool-arsenal-tests.md](dist/docs/tool-arsenal-tests.md) |
| [content/tool-arsenal.md](content/tool-arsenal.md) | [tool-arsenal.md](dist/docs/tool-arsenal.md) |

## Технические файлы и исторический архив

- [Архив первоначального портала (ZIP)](dist/docs/OSINT_FACTORY_PROJECT.zip) — историческая сборка, не текущий комплект документов.
- [Локальная статическая демонстрация](dist/index.html) · [исторический отчёт проверок](TEST_REPORT.md).

<details>
<summary>Скрипты сборки, статические исходники и тесты</summary>

- [dist/app.js](dist/app.js)
- [dist/arsenal-data.js](dist/arsenal-data.js)
- [dist/arsenal.js](dist/arsenal.js)
- [dist/commercial.js](dist/commercial.js)
- [dist/data.js](dist/data.js)
- [dist/person.js](dist/person.js)
- [dist/procurement.js](dist/procurement.js)
- [dist/style.css](dist/style.css)
- [dist/tz-data.js](dist/tz-data.js)
- [dist/tz.js](dist/tz.js)
- [make_arsenal_docs.py](make_arsenal_docs.py)
- [make_assets.py](make_assets.py)
- [make_commercial_docs.py](make_commercial_docs.py)
- [make_docs.py](make_docs.py)
- [make_market_docs.py](make_market_docs.py)
- [make_person_docs.py](make_person_docs.py)
- [make_tz_docs.py](make_tz_docs.py)
- [test_arsenal.js](test_arsenal.js)
- [test_commercial.js](test_commercial.js)
- [test_tz.py](test_tz.py)

</details>

## ALINA и существующая инженерная линия

- [ALINA Knowledge Studio](https://github.com/VictorKVS/alina-knowledge-worker) — самостоятельная система подготовки знаний, промптов, RAG и испытаний агентов; OSF поставляет утверждённые доказательные материалы, а не утверждает знания вместо ALINA.
- [Проектный портал](https://osint-factory-research.cocmosxx2.chatgpt.site) — статическая концептуальная демонстрация.
- [Исходное ТЗ DEV-агента](../OSINT_AGENT_TZ_V1.md) · [Дорожная карта DEV](../PROJECT_ROADMAP_AND_CONTROL.md) · [Инженерный журнал DEV](../DEVELOPMENT_JOURNAL.md) · [Коммерческий реестр возможностей](../PRODUCT_OPPORTUNITY_REGISTRY.md). Отдельная линия, не подмена будущей платформы.

**Предел проверки:** индекс охватывает все Markdown-документы, данные, иллюстрации и технические файлы каталога OSINT Factory по рекурсивному дереву ветки; исходные шаблоны отделены от читательской документации. Внешние сайты/актуальность публикаций и промышленный функционал здесь не проверялись. Ранее сформированный ZIP и статический портал могут отставать от ветки документации. Сохранить правки перед повторным запуском исторических генераторов.

## Академический альбом продукции — дашборд
[Альбом 50 продуктов](product-manager/academic-album/README.md) · [Том I](product-manager/academic-album/volume-01-corporate-intelligence/README.md) · [Контроль полноты PM](product-manager/academic-album/GATE-PM-001.md) · [Стандарт навигации](product-manager/academic-album/DOC-NAV-001.md)

**6/50 индивидуальных черновиков · 0/50 квалифицированных продуктов.** Discovery; не промышленная готовность.

Последний паспорт: [PRD-006 — динамическая карта внешних бизнес-рисков](product-manager/academic-album/volume-01-corporate-intelligence/PRD-006.md). Следующий: PRD-007 (PLANNED).

- [OSF-PM-CTI-001 — внешние киберугрозы и применение OSINT](product-manager/CTI_DR_PRACTICE.md) — отдельное дополнение Product Manager.

- [OSF-PM-MR-002 — исследование рынка CTI/DRP, волна 1](product-manager/market-research-cti-2026-12-21.md) — актуальный срез 21.12.2026, маршрут к интервью и пилоту.

- [OSF-RESEARCH-001 — стандарт живых исследований и первичных доказательств](product-manager/RESEARCH_EVIDENCE_STANDARD.md) — обязательный контроль для всех исследований и паспортов.

- [OSF-PM-OI-001 — разведка возможностей и поиск заказов](product-manager/OPPORTUNITY_INTELLIGENCE.md) — самостоятельное направление практической монетизации.

- [OSF-BA-CHAIN-001 — сквозные бизнес-цепочки](business-analysis/04a-business-chains.md) · [108 задач](business-analysis/task-to-chain.csv) · [50 продуктов](business-analysis/product-to-chain.csv).
- [OSF-BA-SCHEME-001 — детальные бизнес-схемы, выпуск 01](business-analysis/05a-priority-process-schemes.md): CH-04, CH-06, CH-01; 3/15.
- [OSF-BA-AI-001 — научно-технологическая разведка AI/DL для FATHER](business-analysis/06a-ai-science-technology-intelligence.md) (CH-09/10, профиль проектирования).
- [OSF-BA-IDE-001 — интеллектуальный поиск, бизнес-схемы](business-analysis/07a-intelligent-discovery-process.md) · [Дополнение ТЗ](dist/docs/technical-specification-ide.md) · [RTM IDE](dist/docs/requirements-traceability-ide.csv) — 15 способностей, 21 проверка-кандидат.
