from pathlib import Path
import csv,re,json
from collections import Counter
p=Path('dist/docs')
doc=(p/'technical-specification.md').read_text()
with (p/'requirements-traceability.csv').open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f,delimiter=';'))
ids={r['ID'] for r in rows}
assert ids=={f'FR-{i:03d}' for i in range(1,54)}|{f'NFR-{i:03d}' for i in range(1,15)}
assert len(rows)==67
assert all(r['Статус']=='PLANNED' and r['Evidence']=='TBD' for r in rows)
assert all(r['Компонент'] and r['Тест']=='TEST-'+r['ID'] and r['Ожидаемый результат'] for r in rows)
assert len({r['Тест'] for r in rows})==67
assert all(id in doc for id in ids)
assert all(re.fullmatch(r'CMP-(0[1-9]|10)(, CMP-(0[1-9]|10))*',r['Компонент']) for r in rows)
assert set(r['Этап'] for r in rows)=={'M1','M2','M3','M4'}
assert (p/'acceptance-plan.md').exists()
assert len(re.findall(r'^\| E2E-\d\d \|',(p/'acceptance-plan.md').read_text(),re.M))==10
for name in ['technical-specification.md','acceptance-plan.md','README.md','idea.md','roadmap.md','tool-arsenal.md','commercial-intelligence.md','person-intelligence.md','evidence-standard.md','sources.md','diary.md']:
    for url in re.findall(r'\]\(([^)]+)\)',(p/name).read_text()):
        if not url.startswith(('https://','http://','#')):
            assert (p/url).exists(),(name,url)
js=Path('dist/tz-data.js').read_text()
data=json.loads(js.removeprefix('const tzData=').strip().rstrip(';'))
assert len(data['sections'])==12
assert len(data['rows'])==67
assert sum(data['counts'].values())==67
assert 'renderTZ' in Path('dist/app.js').read_text()
assert 'setupTZ()' in Path('dist/app.js').read_text()
print('PASS: 67 уникальных требований, 67 тестовых критериев, 10 E2E, 12 разделов, корректные относительные ссылки, 4 этапа, статусы PLANNED. Проверка документации, НЕ тест платформы.')
