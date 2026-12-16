# -*- coding: utf-8 -*-
"""Build the Eco Energy본부 dashboard panel (9 categories) into index.html. Idempotent.
Run: python3 에코에너지본부weekly/dashboard_data/ee_build.py   (from repo root or anywhere)
"""
import json, os, importlib.util, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
INDEX = os.path.join(ROOT, 'index.html')

def load(name):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        print('MISSING', name); return None
    spec = importlib.util.spec_from_file_location(name[:-3], p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

# 업무주차(월~금) 라벨. '25.12/8~12 ~ '26.12/7~11, 48주 (미수록: 6/8~12, 8/24~28, 9/21~25, 9/28~10/2, 11/2~6)
WEEKS = ['12/8~12','12/15~19','12/22~26','12/29~1/2','1/5~9','1/12~16','1/19~23','1/26~30','2/2~6','2/9~13','2/16~20','2/23~27',
         '3/3~6','3/9~13','3/16~20','3/23~27','3/30~4/3','4/6~10','4/13~17','4/20~24','4/27~30','5/4~8','5/11~15','5/18~22','5/25~29',
         '6/1~5','6/15~19','6/22~26','6/29~7/3','7/6~10','7/13~17','7/20~24','7/27~31','8/3~7','8/10~14','8/17~21','8/31~9/4','9/7~11','9/14~18',
         '10/5~9','10/12~16','10/19~23','10/26~30','11/9~13','11/16~20','11/23~27','11/30~12/4','12/7~11']
KINDS = {'done','prog','plan','risk','mile','info'}
def validate(cat, items):
    tr = {t[0] for t in cat['tracks']}
    for it in items:
        assert it['t'] in tr, (cat['id'], it['t'], it['title'])
        assert it['w'] in WEEKS, (cat['id'], it['w'], it['title'])
        assert it['k'] in KINDS, (cat['id'], it['k'])
        assert re.match(r'^\d{4}-\d{2}-\d{2}$', it['d']), it['d']
        for key in ('title','body'):
            assert '<script' not in it[key].lower(), it['title']
        it['c'] = cat['id']; it['p'] = cat['id']

ORDER = ['ee_sales.py','ee_nw.py','ee_wego.py','ee_mkt.py','ee_cust.py','ee_src.py','ee_kogas.py','ee_naph.py','ee_ind.py']
projects, all_items, sales_log, kogas_log = [], [], [], []
for fn in ORDER:
    m = load(fn)
    if not m: continue
    cat = dict(m.CAT); items = [dict(x) for x in m.ITEMS]
    validate(cat, items)
    cat['n'] = len(items); projects.append(cat); all_items += items
    if hasattr(m, 'SALES_LOG'): sales_log = [list(r) for r in m.SALES_LOG]
    if hasattr(m, 'KOGAS_LOG'): kogas_log = [list(r) for r in m.KOGAS_LOG]
for r in sales_log + kogas_log:
    assert r[0] in WEEKS, ('log week', r[0])

summary = load('ee_summary.py')
data = {'projects': [{k: v for k, v in p.items() if k != 'n'} for p in projects], 'items': all_items,
        'glossary': summary.GLOSSARY if summary else [], 'sales': sales_log, 'kogas': kogas_log}
js_data = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
INTRO = summary.INTRO if summary else ''
OVERVIEW = summary.OVERVIEW if summary else ''
CHIPS = summary.CHIPS if summary else []

s = open(INDEX, encoding='utf-8').read()

# ── 1) panel bounds
OPEN = '<div class="div-panel active" id="div-ecoenergy">'
mi = re.search(r'\n *' + re.escape(OPEN) + r'\n', s); mj = re.search(r'\n *<div class="div-panel" id="div-gnp">', s)
assert mi and mj and mj.start() > mi.start()
panel_old = s[mi.end():mj.start()+1]
hero_m = re.match(r'( *<div class="div-hero">.*?</div></div>\n)', panel_old, flags=re.S); assert hero_m
hero = hero_m.group(1)
old_path = os.path.join(HERE, 'ee_old_overview.html')
if '<!-- EE-DASH START -->' not in panel_old:
    body_old = panel_old[hero_m.end():]
    body_old = re.sub(r'\n *</div>\n\s*$', '\n', body_old)   # drop panel closing div
    open(old_path, 'w', encoding='utf-8').write(body_old)
old_ov = open(old_path, encoding='utf-8').read()
hero = re.sub(r'<p>.*?</p>', "<p>주요 역할: LPG 민수(대리점) 판매·프로판 N/W·wego 수송/SCM, Autogas 시장 창출·고객 선점(행복1톤), TSP 직매(소싱·Optionality·KOGAS 연동·납사대체/PDH·정유사 교환·산업체/자가발전), 충전소 자산·안전 관리</p>", hero, count=1, flags=re.S)

CSS = r"""
/* ═══ EcoEnergy본부 업무 대시보드 (ee-) ═══ */
.ee-cards { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:12px; margin-bottom:14px; }
@media (max-width:1000px){ .ee-cards { grid-template-columns:repeat(2,minmax(0,1fr)); } }
@media (max-width:600px){ .ee-cards { grid-template-columns:minmax(0,1fr); } }
.ee-cards .bk-card .bk-letter { border-radius:6px; background:#2E7D32; }
.ee-cards .bk-card .bk-name { font-size:13px; }
.ee-log-wrap { overflow-x:auto; }
.ee-log { width:100%; border-collapse:collapse; font-size:10.5px; margin:6px 0 2px; }
.ee-log th { background:#E3F0E4; color:#1B3D1E; padding:3px 6px; border:1px solid #D4D6D9; text-align:left; white-space:nowrap; }
.ee-log td { padding:3px 6px; border:1px solid #D4D6D9; color:#385269; vertical-align:top; }
.ee-log td.nw { white-space:nowrap; }
"""

PANEL = hero + """   <!-- EE-DASH START -->
   <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:#E3F0E4;border:1px solid #A5CFA8;border-radius:8px;padding:8px 14px;margin:-4px 0 14px;font-size:12px;color:#1B3D1E;">
    <span style="background:#2E7D32;color:white;border-radius:4px;padding:2px 8px;font-size:11px;font-weight:700;">최종 업데이트: '26.12 (12/7~11 주)</span>
    <span>Source: Eco Energy본부 CEO Weekly 48주분('25.12/8~12 주 ~ '26.12/7~11 주) · 업무 카드를 누르면 <strong>이 업무는? → 현재 핵심 상태 → 일자별 진행(최신순)</strong>이 펼쳐집니다</span>
   </div>
   <div class="bk-intro" id="ee-intro">__INTRO__</div>
   __OVERVIEW__
   <div class="bk-search">
    <span style="font-size:13px;font-weight:800;color:#142446;white-space:nowrap;">🔍 키워드 검색</span>
    <input type="search" id="ee-q" placeholder="예: 태광, 용달협회, Optionality, 도매가, 샤힌, 서산, 성림, LT2, 멤버십 …" oninput="eeSearch(this.value)" autocomplete="off">
    <span style="font-size:10.5px;color:#385269;">9개 업무 통합 검색 · 여러 단어는 띄어쓰기 (모두 포함된 항목만)</span>
    <div style="width:100%;display:flex;gap:5px;flex-wrap:wrap;" id="ee-chips"></div>
   </div>
   <div class="bk-results" id="ee-results"></div>
   <div class="ee-cards" id="ee-cards"></div>
   <div class="bk-detail" id="ee-detail"></div>
   <details class="bk-gloss" id="ee-gloss">
    <summary>📖 용어 풀이 — C3/C4, M/S, 무폴, B/L, wego, TSP, FEI·MB·MOPJ·CP, NV/CV, Optionality, Unwind, JKM, 납사대체, PDH, 교환, 산안법, MBWA … (클릭해서 펼치기)</summary>
    <table id="ee-gloss-table"></table>
   </details>
   <details class="bk-gloss st-arch" style="margin-top:10px;">
    <summary>🗂 아카이브 — '26.5 기준 EcoEnergy본부 개요 (핵심업무 1~5월 타임라인 · 주요 이슈)</summary>
""" + old_ov + """   </details>
   <!-- EE-DASH END -->
  </div>

"""
PANEL = PANEL.replace('__INTRO__', INTRO).replace('__OVERVIEW__', OVERVIEW)

JS = r"""
/* ═══ EcoEnergy본부 업무 대시보드 JS (ee-) ═══ */
var EE = __DATA__;
var eeOpen = null, eeTrack = {};
function eeProj(id){ for (var i=0;i<EE.projects.length;i++) if (EE.projects[i].id===id) return EE.projects[i]; return null; }
function eeItems(pid){ return EE.items.filter(function(x){return x.p===pid;}).sort(byDate); }
function eeInit(){
  var cards=document.getElementById('ee-cards'); if(!cards||cards.children.length) return;
  EE.projects.forEach(function(p,idx){
    var its=eeItems(p.id); var last=its[0];
    var b=document.createElement('button'); b.type='button'; b.className='bk-card'; b.id='ee-card-'+p.id; b.setAttribute('onclick',"eeToggle('"+p.id+"')");
    b.innerHTML='<div><span class="bk-letter">'+(idx+1)+'</span><span class="bk-name">'+p.icon+' '+p.name+'</span></div><div class="bk-sub">'+p.sub+'</div>'
      +'<div class="bk-meta"><span class="bk-last">최근: '+(last?bkFmt(last.d)+' '+last.title.slice(0,22)+(last.title.length>22?'…':''):'-')+'</span><span class="bk-cnt">'+its.length+'건</span></div>';
    cards.appendChild(b);
  });
  var chips=__CHIPS__;
  document.getElementById('ee-chips').innerHTML=chips.map(function(k){return '<button type="button" class="bk-chip" onclick="eeChip(\''+k.replace(/'/g,"\\'")+'\')">'+k+'</button>';}).join('');
  document.getElementById('ee-gloss-table').innerHTML=EE.glossary.map(function(g){return '<tr><th>'+g[0]+'</th><td>'+g[1]+'</td></tr>';}).join('');
}
function eeChip(k){ var q=document.getElementById('ee-q'); q.value=k; eeSearch(k); q.focus(); }
function eeToggle(pid, keep){
  var d=document.getElementById('ee-detail');
  document.querySelectorAll('#ee-cards .bk-card').forEach(function(x){x.classList.remove('active');});
  if (eeOpen===pid && !keep){ eeOpen=null; d.classList.remove('open'); d.innerHTML=''; return; }
  eeOpen=pid; document.getElementById('ee-card-'+pid).classList.add('active');
  eeRender(pid); d.classList.add('open');
  var top=d.getBoundingClientRect().top; if (top<0||top>window.innerHeight*0.6){ d.scrollIntoView({behavior:'smooth',block:'start'}); }
}
function eeSetTrack(pid,t){ eeTrack[pid]=t; eeRender(pid); }
function eeStatusHtml(obj){ return '<div class="bk-status"><h4>📌 현재 핵심 상태 <span style="font-size:10.5px;font-weight:600;color:#8E9398;">(최신 Weekly 기준, 12/7~11 주)</span></h4><ul>'+obj.status.map(function(s){return '<li class="bk-k-'+s[0]+'">'+s[1]+'</li>';}).join('')+'</ul></div>'; }
function eeLogHtml(rows, title, heads){
  if(!rows||!rows.length) return '';
  var body=rows.slice().reverse().map(function(r){ return '<tr>'+r.map(function(c,i){ return '<td'+(i<2?' class="nw"':'')+'>'+c+'</td>'; }).join('')+'</tr>'; }).join('');
  return '<details class="bk-gloss" style="margin:0 0 12px;"><summary>'+title+'</summary><div class="ee-log-wrap"><table class="ee-log"><tr>'+heads.map(function(h){return '<th>'+h+'</th>';}).join('')+'</tr>'+body+'</table></div></details>';
}
function eeRender(pid){
  var p=eeProj(pid), d=document.getElementById('ee-detail'); var its=eeItems(pid); var sel=eeTrack[pid]||'all';
  var h='<div class="bk-dhead"><h3>'+p.icon+' '+p.name+'</h3><button type="button" class="bk-close" onclick="eeToggle(\''+pid+'\')">접기 ▲</button></div>';
  h+='<div class="bk-what"><span class="bk-tag">이 업무는?</span>'+p.what+'</div>';
  h+=eeStatusHtml(p);
  if (pid==='sales') h+=eeLogHtml(EE.sales,'📊 주간 판매 로그 — '+EE.sales.length+'주 (최신이 위 · 월 판매/누적, 괄호는 전년비·목표비, 단위 천톤)',['주차','월(기준일)','C3 월','C4 월','C3 누적','C4 누적 · 메모']);
  if (pid==='kogas') h+=eeLogHtml(EE.kogas,'📊 KOGAS 산업용 도매가·미수금 로그 — '+EE.kogas.length+'건 (최신이 위 · 원/kg)',['보고주차','적용월','원/kg','전월비','경영계획비 / Formula비','손익 영향·원인']);
  h+=stTracksHtml(p,its,sel,'eeSetTrack');
  var list=its.filter(function(x){return sel==='all'||x.t===sel;});
  h+='<ul class="bk-tl">'+list.map(function(x,i){ return itemHtml(p,x,i===0?'<span class="bk-new">최신</span>':'',null); }).join('')+'</ul>';
  d.innerHTML=h;
}
function eeOpenFromSearch(pid){ eeToggle(pid,true); }
function eeSearch(q){
  var r=document.getElementById('ee-results'); q=(q||'').trim();
  if(!q){ r.classList.remove('open'); r.innerHTML=''; return; }
  var toks=q.toLowerCase().split(/\s+/).filter(Boolean);
  var strip=function(s){return s.replace(/<[^>]+>/g,'').toLowerCase();};
  var hits=EE.items.filter(function(x){ var p=eeProj(x.p); var hay=strip(x.title+' '+x.body+' '+x.tags.join(' ')+' '+p.name+' '+trName(p,x.t)+' '+x.w); return toks.every(function(t){return hay.indexOf(t)>=0;}); }).sort(byDate);
  var byP={}; hits.forEach(function(x){ byP[x.p]=(byP[x.p]||0)+1; });
  var h='<h4>🔎 "'+q.replace(/</g,'&lt;')+'" 검색 결과 <span style="color:#C62828;">'+hits.length+'건</span> (전 업무 · 최신순)';
  EE.projects.forEach(function(p){ if(byP[p.id]) h+='<span class="bk-cat" onclick="eeOpenFromSearch(\''+p.id+'\')" title="업무 상세 열기">'+p.icon+' '+p.name+' '+byP[p.id]+'</span>'; });
  h+='<button type="button" class="bk-close" style="margin-left:auto;" onclick="document.getElementById(\'ee-q\').value=\'\';eeSearch(\'\')">지우기 ✕</button></h4>';
  if(!hits.length){ h+='<div style="font-size:12px;color:#8E9398;">일치하는 항목이 없습니다. 다른 표기(예: 가스공사 → KOGAS, 프로판 → C3, 현대차 → HMC, 태광 → T사)로 검색해 보세요.</div>'; }
  else { h+='<ul class="bk-tl">'+hits.map(function(x){ var p=eeProj(x.p); return itemHtml(p,x,'<span class="bk-trk" style="background:#2E7D32;color:#fff;margin-left:6px;cursor:pointer;" onclick="eeOpenFromSearch(\''+x.p+'\')">'+p.icon+' '+p.name+'</span>',toks); }).join('')+'</ul>'; }
  r.innerHTML=h; r.classList.add('open');
}
document.addEventListener('DOMContentLoaded', eeInit);
/* ═══ EcoEnergy END ═══ */
"""
JS = JS.replace('__DATA__', js_data).replace('__CHIPS__', json.dumps(CHIPS, ensure_ascii=False))

# ── 2) panel
s = s[:mi.end()] + PANEL + '  ' + s[mj.start()+1:].lstrip(' ')
# ── 3) JS (idempotent): remove previous EE JS block, insert before the G&P JS block
assert len(re.findall(r'/\* ═══ EcoEnergy본부 업무 대시보드 JS \(ee-\) ═══ \*/', s)) <= 1
s = re.sub(r'\n/\* ═══ EcoEnergy본부 업무 대시보드 JS \(ee-\) ═══ \*/\nvar EE = .*?/\* ═══ EcoEnergy END ═══ \*/\n', '\n', s, flags=re.S)
assert '/* ═══ EcoEnergy END ═══ */' not in s
GPJS = '/* ═══ G&P본부 업무 대시보드 JS (gp-) ═══ */'
k = s.find(GPJS); assert k > 0
s = s[:k] + JS.lstrip('\n') + '\n' + s[k:]
# ── 4) CSS (idempotent): remove previous EE CSS block, insert before the G&P CSS block
s = re.sub(r'\n/\* ═══ EcoEnergy본부 업무 대시보드 \(ee-\) ═══ \*/\n\.ee-cards .*?(?=\n/\* ═══ G&P본부 업무 대시보드 \(gp-\) ═══ \*/)', '', s, flags=re.S)
assert s.count('/* ═══ EcoEnergy본부 업무 대시보드 (ee-) ═══ */') == 0
k = s.find('/* ═══ G&P본부 업무 대시보드 (gp-) ═══ */'); assert k > 0
s = s[:k] + CSS.lstrip('\n') + '\n' + s[k:]
# ── sanity: nothing structural lost
for must in ('id="div-ecoenergy"', 'id="div-gnp"', 'id="div-trading"', 'id="div-strategy"', '<!-- ST-DASH START -->', '<!-- GP-DASH START -->',
             '<!-- EE-DASH START -->', 'var ST = ', 'var GP = ', 'var EE = ', GPJS, '/* ═══ G&P END ═══ */',
             '/* ═══ LNG 벙커링 업무 대시보드 (bk-) ═══ */', '</body>'):
    assert s.count(must) == 1, (must, s.count(must))
open(INDEX, 'w', encoding='utf-8').write(s)
print('built:', [(q['id'], q['n']) for q in projects], 'items', len(all_items), 'sales_log', len(sales_log), 'kogas_log', len(kogas_log))
