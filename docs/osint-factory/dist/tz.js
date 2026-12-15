function renderTZ(){
  return head('OSF-TZ-001 · редакция 1.0','Техническое задание','Целевая универсальная поисково-исследовательская платформа. Проект для согласования, не промышленный релиз.')+
    grid(stat('Функциональные требования','53','FR-001 — FR-053')+stat('Нефункциональные требования','14','NFR-001 — NFR-014')+stat('Логические компоненты','10','CMP-01 — CMP-10')+stat('Зрелость','M0 → M4','Приёмка по доказательствам'),4)+
    card('<div class="buttonrow"><a class="primary" href="docs/technical-specification.md" download>ТЗ Markdown</a><a class="outline" href="docs/requirements-traceability.csv" download>Матрица RTM CSV</a><a class="outline" href="docs/acceptance-plan.md" download>План приёмки</a><a class="outline" href="#docs">Все документы</a></div>'+tzData.intro)+
    section('Разделы технического задания',card('<div class="tz-toc">'+tzData.sections.map((s,i)=>'<button class="outline tz-jump" data-section="'+i+'">'+s.title+'</button>').join('')+'</div>'))+
    section('Фильтр требований',card('<div class="tools"><input type="search" id="tzSearch" placeholder="Найти требование, компонент, слово"><select id="tzStage"><option value="">Все этапы</option>'+Object.keys(tzData.counts).sort().map(k=>'<option>'+k+'</option>').join('')+'</select></div><p id="tzCount" class="small"></p><div id="tzRows"></div>'),'67 требований; все испытания целевой системы имеют статус PLANNED.')+
    tzData.sections.map((s,i)=>'<section id="tz-section-'+i+'" class="section tz-doc">'+card(s.html)+'</section>').join('');
}
function setupTZ(){
  const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
  function draw(){
    const q=$('#tzSearch').value.toLowerCase(), stage=$('#tzStage').value;
    const rows=tzData.rows.filter(r=>r.join(' ').toLowerCase().includes(q)&&(!stage||r[3]===stage));
    $('#tzCount').textContent='Показано '+rows.length+' из '+tzData.rows.length+' · испытания запланированы';
    $('#tzRows').innerHTML=rows.length?table(['ID','Требование','Компонент','Этап','Критерий приёмки'],rows.map(r=>[r[0],r[1],r[2],r[3],r[5]].map(esc))):'<p>Совпадений нет.</p>';
  }
  $('#tzSearch').oninput=draw;$('#tzStage').onchange=draw;
  document.querySelectorAll('.tz-jump').forEach(b=>b.onclick=()=>document.getElementById('tz-section-'+b.dataset.section).scrollIntoView({block:'start'}));
  draw();
}
