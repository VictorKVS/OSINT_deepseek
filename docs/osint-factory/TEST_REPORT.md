# Локальная проверка портала
Дата: 15.12.2026.
- Node.js syntax checks for dist/app.js and dist/data.js: pass.
- Managed browser: overview and diagrams loaded; visual inspection desktop pass.
- Market filter «Сбер»: 1 of 12, pass.
- Competitor filter «Наука»: 5 of 25, pass.
- Optimistic financial scenario: monthly revenue 680000, costs 276000, operating result 404000, payback 4.5 months, first-year result 3048000 (after CAPEX), pass.
- Documentation page navigation: pass.
- ZIP integrity: pass.
Limits: browser checks cover selected desktop use cases only; no comprehensive mobile, security, or load qualification. Financial calculations are illustrative. No live search backend.

## PM-02/PM-06 — закупки и сегменты (15.12.2026)
- Проверка Node.js: app.js, procurement.js — PASS.
- Браузер: новый раздел, переходы и отображение 12 строк — PASS.
- Фильтры: «Договор» — 10/12; дополнительно «Научный поиск» — 2/12 — PASS.
- Цена 600000 ₽/год при остальных базовых параметрах: TAM 214800000, SAM 42960000, SOM 2148000, 3.58 клиента — PASS.
- Ограничения: не проверены первичные карточки ЕИС; расчёты сценарные; промышленная квалификация не проводилась.

## CI — коммерческая разведка, 15.12.2026
- Синтаксис app.js, commercial.js: PASS.
- 14 проверок синтетических скоростей, нулевой медианы, недостаточной когорты, временного окна: PASS (test_commercial.js).
- Live-коннекторы, реальный контент, источники, прогноз, безопасность и экономика продукта не квалифицированы.
- Desktop browser: раздел отображается, девять классов источников, выбор «Продукт / приложение» доступен. Пустая ниша блокирует формирование; валидное задание вызывает экспорт (сообщение о черновике). Окно 5/7 → риск запаздывания, 5/3 → запас 2 дня — PASS. Содержимое скачанного JSON отдельно не проверялось; интеграция с ALINA не выполнялась.

## Концепция v0.5 и PI — 15.12.2026
- Синтаксис app.js, person.js: PASS.
- Спецификация и проектные критерии PI-T01–08; промышленное выполнение не проверено. Данные в примере искусственные.
- Desktop browser: раздел PI, таблица трёх искусственных утверждений, ссылка на спецификацию и переходы PI ↔ концепция отображаются — PASS. Проверки PI-T01–08 запланированы, не исполнены.
