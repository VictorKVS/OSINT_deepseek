# OSF-PM-MODEL-TEST-001 — протокол воспроизводимости

[Главный README](../../../../../README.md) · [Оглавление проекта](../../../NAVIGATION.md) · [К разделу](../README.md) · [Идея](../../../dist/docs/idea.md) · [Product Manager](../../README.md)

15.12.2026 · Python 3, стандартная библиотека · запуск на временной копии ровно этих CSV и calculate.py.

[Альбом](../README.md) · [Скрипт](calculate.py) · [Вход WBS](wbs.csv) · [Сценарии](scenarios.csv) · [Помесячный выход](monthly-cashflow.csv)

Код завершился с exit code 0. Перепроверено 108 строк (36 на сценарий) × 8 полей = 864 сравнения; WBS, сумма и медиана закупок, средняя середин зарплатных вилок. Допускается погрешность 0,011 ₽ для округлённого CSV. Это арифметическая проверка, не подтверждение предпосылок, тест системы или независимая финансовая экспертиза.

```text
Investment 2263621.67 hours 951.0
low active12 14 BE 31 revenue12 506000 opex12 1402400 payback None NPV -3979707.98 ROI -1.9664
base active12 42 BE 16 revenue12 1834000 opex12 1484000 payback 27 NPV 179584.72 ROI 0.5329
high active12 73 BE 27 revenue12 3816500 opex12 2968200 payback 17 NPV 3561787.14 ROI 2.652
base 179585 27
price-10% -470673 33
variable+40% -563567 35
fixed+25% -370789 32
investment+20% -273140 31
discount30% -162388 27
PASS: 864 monthly field comparisons; WBS, procurement and salary arithmetic
```

[← Библиография и нормативно-методическая основа](../bibliography.md)

---

[Вернуться к разделу](../README.md) · [Полное оглавление](../../../NAVIGATION.md) · [На главную](../../../../../README.md)
