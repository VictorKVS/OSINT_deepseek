from pathlib import Path
import csv, json, re, html
from collections import Counter
p=Path('dist/docs')
for n in ('technical-specification.md','acceptance-plan.md'):
    (p/n).write_text((Path('content')/n).read_text(),encoding='utf-8')
doc=(p/'technical-specification.md').read_text()
rows=[]
def component(id):
    k=int(id.split('-')[1])
    if id.startswith('NFR'):
        return {1:'02',2:'02',3:'02',4:'02,04,06',5:'10',6:'03,04',7:'06,08',8:'07,10',9:'10',10:'10',11:'10',12:'01',13:'10',14:'02,05'}[k]
    if k in (1,49,50,52):return '01'
    if k in (2,3,7,15,48):return '03'
    if k in (4,5,6,16,17,18,19,20,35,36,37,38,39,40,41,42,51):return '04'
    if k in (9,43,44):return '05'
    if k in (8,10,11,12):return '06'
    if k in (13,14,46):return '08'
    if k==30:return '02'
    if k in (34,45,47):return '09'
    if k==53:return '10'
    return '07'
for line in doc.splitlines():
    if re.match(r'^\| (FR|NFR)-\d{3} \|',line):
        rid, req, expected, stage=[x.strip() for x in line.strip('|').split('|')]
        cmp=', '.join('CMP-'+x for x in component(rid).split(','))
        rows.append([rid,req,cmp,stage,'TEST-'+rid,expected,'PLANNED','TBD'])
assert len(rows)==67 and len({r[0] for r in rows})==67
with (p/'requirements-traceability.csv').open('w',encoding='utf-8-sig',newline='') as f:
    csv.writer(f,delimiter=';').writerows([['ID','Требование','Компонент','Этап','Тест','Ожидаемый результат','Статус','Evidence'],*rows])

def append(n,marker,content):
    f=p/n;s=f.read_text()
    if marker not in s:f.write_text(s+'\n'+content+'\n',encoding='utf-8')
append('README.md','## Системное техническое задание','## Системное техническое задание\n\n- [OSF-TZ-001 — ТЗ v1.0](technical-specification.md): 53 FR, 14 NFR, 10 логических компонентов, M0–M4 (проект).\n- [RTM, 67 требований](requirements-traceability.csv) · [План приёмки](acceptance-plan.md) · [Портал ТЗ](https://osint-factory-research.cocmosxx2.chatgpt.site/#tz).\n- [Исходное ТЗ агента](https://github.com/VictorKVS/OSINT_deepseek/blob/docs/osint-factory-product-research-v0.1/docs/OSINT_AGENT_TZ_V1.md) — контракт DEV-компонента сбора, не полноценное ТЗ платформы.')
for n in ['idea.md','roadmap.md','tool-arsenal.md','commercial-intelligence.md','person-intelligence.md','evidence-standard.md']:
    append(n,'## Системное ТЗ','## Системное ТЗ\n\n[OSF-TZ-001 v1.0](technical-specification.md) — общие требования платформы, [RTM](requirements-traceability.csv), [план приёмки](acceptance-plan.md). Предметные документы уточняют требования соответствующего контура; при конфликте требуется согласование и версия.')
append('diary.md','## 15.12.2026 — Системное ТЗ','## 15.12.2026 — Системное ТЗ\n\n- Разработано [ТЗ платформы v1.0](technical-specification.md): 53 FR, 14 NFR, 10 логических компонентов, 67 строк RTM, план приёмки.\n- Исходное ТЗ DEV агента сохранено отдельным контрактом, включая семантику MaterialPackage, provenance и 13 AC.\n- Предметные сценарии и инструментальный контур связаны общими требованиями.\n- Ограничения: ТЗ не утверждено, архитектура и сроки не зафиксированы, стоимость и производительность не измерены, реальные подключения не квалифицированы.\n- Следующий шаг: согласование, ревизия SDK/Tool Zoo, системный анализ, модели и контракты первого M1.')
append('sources.md','## Источники ТЗ','## Источники ТЗ\n\n- [ГОСТ 34.602-2020](https://protect.gost.ru/gost/details/5876f733-ee91-431a-8cb6-9e02ea2436ac) — структура ТЗ на АС.\n- [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) — инженерия требований.\n- [PRISMA 2020](https://doi.org/10.1136/bmj.n71) — прозрачность отбора научных публикаций.\n- [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final), [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) — безопасная разработка, управление рисками ИИ.\n- [ТЗ](technical-specification.md) содержит ссылки по месту требований.')

# Render the deliberately limited, authored Markdown format to static safe HTML.
def inline(t,base='docs/'):
    t=html.escape(t)
    def dest(url):
        return url if url.startswith(('https://','http://','#')) else base+url
    t=re.sub(r'!\[([^\]]+)\]\(([^)]+)\)',lambda m:'<img class="diagram" src="'+dest(m[2])+'" alt="'+m[1]+'">',t)
    t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:'<a href="'+dest(m[2])+'"'+(' target="_blank" rel="noopener noreferrer"' if m[2].startswith('https://') else '')+'>'+m[1]+'</a>',t)
    t=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',t)
    t=re.sub(r'`([^`]+)`',r'<code>\1</code>',t)
    return t

def render(md):
    out=[]; lines=md.splitlines(); i=0
    while i<len(lines):
        s=lines[i]
        if not s.strip():i+=1;continue
        if s.startswith('# '):i+=1;continue
        if s.startswith('## '):
            out.append('<h2>'+inline(s[3:])+'</h2>');i+=1;continue
        if s.startswith('### '):
            out.append('<h3>'+inline(s[4:])+'</h3>');i+=1;continue
        if s.startswith('|'):
            ts=[]
            while i<len(lines) and lines[i].startswith('|'):
                ts.append([x.strip() for x in lines[i].strip('|').split('|')]);i+=1
            if len(ts)>=2:
                out.append('<div class="tablewrap"><table class="table"><thead><tr>'+''.join('<th>'+inline(x)+'</th>' for x in ts[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+inline(x)+'</td>' for x in row)+'</tr>' for row in ts[2:])+'</tbody></table></div>')
            continue
        if s.startswith('- '):
            out.append('<ul class="bullet">')
            while i<len(lines) and lines[i].startswith('- '):
                out.append('<li>'+inline(lines[i][2:])+'</li>');i+=1
            out.append('</ul>');continue
        out.append('<p>'+inline(s)+'</p>');i+=1
    return ''.join(out)

# Split by major section; each is a readable standalone card in portal.
parts=re.split(r'(?m)^## ',doc)
intro=render(parts[0])
sections=[{'title':part.splitlines()[0],'html':render('## '+part)} for part in parts[1:]]
data={'intro':intro,'sections':sections,'counts':dict(Counter(r[3] for r in rows)),'rows':rows}
Path('dist/tz-data.js').write_text('const tzData='+json.dumps(data,ensure_ascii=False)+';\n',encoding='utf-8')
print('RTM:',len(rows),'requirements,', data['counts'], 'sections:',len(sections))
