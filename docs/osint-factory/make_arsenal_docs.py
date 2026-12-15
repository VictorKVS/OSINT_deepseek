from pathlib import Path
import csv,json,subprocess
p=Path('dist/docs')
for n in ('tool-arsenal.md','tool-arsenal-tests.md'):
    (p/n).write_text((Path('content')/n).read_text(),encoding='utf-8')
rows=json.loads(subprocess.check_output(['node','-e',"console.log(JSON.stringify(require('./dist/arsenal-data.js').arsenalRows))"]))
with (p/'tool-arsenal.csv').open('w',encoding='utf-8-sig',newline='') as f:
    csv.writer(f,delimiter=';').writerows([['ID','Инструмент','Категория','Подключение','Режим','Назначение','Вход / выход','Документация','Статус'],*[r+['Не подключён'] for r in rows]])
def append(n,marker,content):
    f=p/n;s=f.read_text()
    if marker not in s:f.write_text(s+'\n'+content+'\n',encoding='utf-8')
append('idea.md','## Арсенал инструментов','## Арсенал инструментов\n\n[OSF-TOOL-001](tool-arsenal.md) — центр управления подключениями: Linux worker, API, внешние программы, ручные источники, реестр, проверка допуска, нормализация и доказательства. Единый каталог для всех доменов, отдельная квалификация каждого адаптера. Начальный реестр кандидатов — [CSV](tool-arsenal.csv).')
append('README.md','## Инструментальный контур','## Инструментальный контур\n\n- [OSF-TOOL-001 — арсенал инструментов и Linux](tool-arsenal.md)\n- [Реестр инструментов CSV](tool-arsenal.csv)\n- [План квалификации](tool-arsenal-tests.md)\n- [Портал](https://osint-factory-research.cocmosxx2.chatgpt.site/#arsenal)')
append('roadmap.md','## Инструментальный контур','## Инструментальный контур\n\n[Требования и архитектура подключения](tool-arsenal.md), [план квалификации](tool-arsenal-tests.md). Реестр → offline worker → API → расширение → промышленная квалификация. Повторное использование Tool Zoo/Source Adapter SDK требует ревизии. Затраты, лицензии и лимиты включить в WBS.')
append('diary.md','## 15.12.2026 — Tool Arsenal','## 15.12.2026 — Tool Arsenal\n\n- По запросу пользователя добавлена [страница подключения арсенала](tool-arsenal.md): 35 кандидатов, 4 профиля Linux, фильтры, CSV, черновик JSON.\n- Зафиксированы контракты ToolManifest/ToolRequest/ToolResult и изоляция исполнителя, ограничения сети, секретов и активных операций.\n- Ветки Tool Zoo и Source Adapter SDK найдены, дальнейшая ревизия обязательна.\n- Ограничения: не установлено ни одного инструмента и не подключена пользовательская машина; квалификация TBD. Следующий шаг: offline адаптеры, паспорта, модель угроз и WBS.')
append('sources.md','## Технические источники арсенала','## Технические источники арсенала\n\n- [Docker security](https://docs.docker.com/engine/security/), [rootless](https://docs.docker.com/engine/security/rootless/), [seccomp](https://docs.docker.com/engine/security/seccomp/).\n- [Python subprocess](https://docs.python.org/3/library/subprocess.html).\n- [OWASP SSRF](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), [Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet).\n- [Реестр 35 кандидатов с официальными указателями](tool-arsenal.csv), [метод и ограничения](tool-arsenal.md).')
