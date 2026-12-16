# -*- coding: utf-8 -*-
"""Build the G&P본부 dashboard panel (11 categories) into index.html. Idempotent.
Run: python3 GnP본부weekly/dashboard_data/gp_build.py   (from repo root or anywhere)
"""
import json, sys, os, importlib.util, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
INDEX = os.path.join(ROOT, 'index.html')

def load(name):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        print('MISSING', name); return None
    spec = importlib.util.spec_from_file_location(name[:-3], p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

WEEKS = ['12/8~12','12/15~19','12/22~26','12/29~1/2','1/5~9','1/12~16','1/19~23','1/26~30','2/2~6','2/9~13','2/16~20','2/23~27',
         '3/2~6','3/9~13','3/16~20','3/23~27','3/30~4/3','4/6~10','4/13~17','4/20~24','4/27~5/1','5/4~8','5/11~15','5/18~22','5/25~29',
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

ORDER = ['gp_mi.py','gp_ops.py','gp_ket.py','gp_ewp.py','gp_dem.py','gp_pipe.py','gp_pw.py','gp_cold.py','gp_ess.py','gp_bgd.py','gp_enr.py']
projects, all_items, jkm_log = [], [], []
for fn in ORDER:
    m = load(fn)
    if not m: continue
    cat = dict(m.CAT); items = [dict(x) for x in m.ITEMS]
    validate(cat, items)
    cat['n'] = len(items); projects.append(cat); all_items += items
    if hasattr(m, 'JKM_LOG'): jkm_log = list(m.JKM_LOG)

summary = load('gp_summary.py')
data = {'projects': [{k: v for k, v in p.items() if k != 'n'} for p in projects], 'items': all_items,
        'glossary': summary.GLOSSARY if summary else [], 'jkm': jkm_log}
js_data = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
INTRO = summary.INTRO if summary else ''
OVERVIEW = summary.OVERVIEW if summary else ''
CHIPS = summary.CHIPS if summary and hasattr(summary, 'CHIPS') else ['JKM','옵셔널리티','#3 Tank','CEC','KNOC','동서발전','환상망','한화임팩트','한주','유니드','LS MnM','롯데케미칼','SKGC','500MW','냉열','AWS','FID','Great Kiskadee','Raven','FCB','방글라데시','에너루트','사할린','S-OIL','MSPA','IUA','Tariff','블렌딩','ISDA','PCG']

s = open(INDEX, encoding='utf-8').read()

# ── 1) old panel content → archive (saved once for idempotency)
mi = re.search(r'\n *<div class="div-panel" id="div-gnp">\n', s); mj = re.search(r'\n *<div class="div-panel" id="div-trading">', s)
assert mi and mj and mj.start() > mi.start()
panel_old = s[mi.end():mj.start()+1]
hero_m = re.match(r'( *<div class="div-hero">.*?</div></div>\n)', panel_old, flags=re.S); assert hero_m
hero = hero_m.group(1)
old_path = os.path.join(HERE, 'gp_old_overview.html')
if '<!-- GP-DASH START -->' not in panel_old:
    body_old = panel_old[hero_m.end():]
    body_old = re.sub(r'\n *</div>\n\s*$', '\n', body_old)   # drop panel closing div
    open(old_path, 'w', encoding='utf-8').write(body_old)
old_ov = open(old_path, encoding='utf-8').read()
hero = re.sub(r'<p>.*?</p>', "<p>주요 역할: LNG 소싱·시황·Optionality, 통합재고 운영, KET 터미널(#3 Tank·CEC 연계) 사업관리, 동서발전 KAM, 울산 수요개발·배관, 500MW 구역전기·냉열, 미국 ESS, 방글라데시 신규사업</p>", hero, count=1, flags=re.S)

CSS = r"""
/* ═══ G&P본부 업무 대시보드 (gp-) ═══ */
.gp-cards { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:12px; margin-bottom:14px; }
@media (max-width:1100px){ .gp-cards { grid-template-columns:repeat(2,minmax(0,1fr)); } }
@media (max-width:600px){ .gp-cards { grid-template-columns:minmax(0,1fr); } }
.gp-cards .bk-card .bk-letter { border-radius:6px; }
.gp-cards .bk-card .bk-name { font-size:13px; }
.gp-jkm { width:100%; border-collapse:collapse; font-size:10.5px; margin:6px 0 2px; }
.gp-jkm th { background:#DBE6F1; color:#142446; padding:3px 6px; border:1px solid #D4D6D9; text-align:left; white-space:nowrap; }
.gp-jkm td { padding:3px 6px; border:1px solid #D4D6D9; color:#385269; vertical-align:top; }
.gp-jkm td.up { color:#C62828; font-weight:700; } .gp-jkm td.dn { color:#1D6FB8; font-weight:700; }
"""

PANEL = hero + """   <!-- GP-DASH START -->
   <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:#DBE6F1;border:1px solid #A9C8E8;border-radius:8px;padding:8px 14px;margin:-4px 0 14px;font-size:12px;color:#142446;">
    <span style="background:#172A55;color:white;border-radius:4px;padding:2px 8px;font-size:11px;font-weight:700;">최종 업데이트: '26.12 (12/12 보고)</span>
    <span>Source: G&amp;P본부 CEO Weekly 보고 48주분('25.12/15~'26.12/12) · 업무 카드를 누르면 <strong>이 업무는? → 현재 핵심 상태 → 일자별 진행(최신순)</strong>이 펼쳐집니다</span>
   </div>
   <div class="bk-intro" id="gp-intro">__INTRO__</div>
   __OVERVIEW__
   <div class="bk-search">
    <span style="font-size:13px;font-weight:800;color:#142446;white-space:nowrap;">🔍 키워드 검색</span>
    <input type="search" id="gp-q" placeholder="예: 옵셔널리티, #3 Tank, KNOC, 환상망, 한화임팩트, AWS, Raven, 사할린, FID …" oninput="gpSearch(this.value)" autocomplete="off">
    <span style="font-size:10.5px;color:#385269;">11개 업무 통합 검색 · 여러 단어는 띄어쓰기 (모두 포함된 항목만)</span>
    <div style="width:100%;display:flex;gap:5px;flex-wrap:wrap;" id="gp-chips"></div>
   </div>
   <div class="bk-results" id="gp-results"></div>
   <div class="gp-cards" id="gp-cards"></div>
   <div class="bk-detail" id="gp-detail"></div>
   <details class="bk-gloss" id="gp-gloss">
    <summary>📖 용어 풀이 — JKM, FEI, Optionality, ADP/AUP/NDS, TUA/IUA, MSPA, PCG/ISDA, RRT/BOR, FM, Tank Top/Bottom, PUE, COD/SC … (클릭해서 펼치기)</summary>
    <table id="gp-gloss-table"></table>
   </details>
   <details class="bk-gloss st-arch" style="margin-top:10px;">
    <summary>🗂 아카이브 — '26.5 기준 G&amp;P본부 개요 (5대 추진과제 1~5월 · 500MW 구역전기 상세 · 주요 이슈)</summary>
""" + old_ov + """   </details>
   <!-- GP-DASH END -->
  </div>

"""
PANEL = PANEL.replace('__INTRO__', INTRO).replace('__OVERVIEW__', OVERVIEW)

JS = r"""
/* ═══ G&P본부 업무 대시보드 JS (gp-) ═══ */
var GP = __DATA__;
var gpOpen = null, gpTrack = {};
function gpProj(id){ for (var i=0;i<GP.projects.length;i++) if (GP.projects[i].id===id) return GP.projects[i]; return null; }
function gpItems(pid){ return GP.items.filter(function(x){return x.p===pid;}).sort(byDate); }
function gpInit(){
  var cards=document.getElementById('gp-cards'); if(!cards||cards.children.length) return;
  GP.projects.forEach(function(p,idx){
    var its=gpItems(p.id); var last=its[0];
    var b=document.createElement('button'); b.type='button'; b.className='bk-card'; b.id='gp-card-'+p.id; b.setAttribute('onclick',"gpToggle('"+p.id+"')");
    b.innerHTML='<div><span class="bk-letter">'+(idx+1)+'</span><span class="bk-name">'+p.icon+' '+p.name+'</span></div><div class="bk-sub">'+p.sub+'</div>'
      +'<div class="bk-meta"><span class="bk-last">최근: '+(last?bkFmt(last.d)+' '+last.title.slice(0,22)+(last.title.length>22?'…':''):'-')+'</span><span class="bk-cnt">'+its.length+'건</span></div>';
    cards.appendChild(b);
  });
  var chips=__CHIPS__;
  document.getElementById('gp-chips').innerHTML=chips.map(function(k){return '<button type="button" class="bk-chip" onclick="gpChip(\''+k.replace(/'/g,"\\'")+'\')">'+k+'</button>';}).join('');
  document.getElementById('gp-gloss-table').innerHTML=GP.glossary.map(function(g){return '<tr><th>'+g[0]+'</th><td>'+g[1]+'</td></tr>';}).join('');
}
function gpChip(k){ var q=document.getElementById('gp-q'); q.value=k; gpSearch(k); q.focus(); }
function gpToggle(pid, keep){
  var d=document.getElementById('gp-detail');
  document.querrySelectorAll && 0;
  document.querySelectorAll('#gp-cards .bk-card').forEach(function(x){x.classList.remove('active');});
  if (gpOpen===pid && !keep){ gpOpen=null; d.classList.remove('open'); d.innerHTML=''; return; }
  gpOpen=pid; document.getElementById('gp-card-'+pid).classList.add('active');
  gpRender(pid); d.classList.add('open');
  var top=d.getBoundingClientRect().top; if (top<0||top>window.innerHeight*0.6){ d.scrollIntoView({behavior:'smooth',block:'start'}); }
}
function gpSetTrack(pid,t){ gpTrack[pid]=t; gpRender(pid); }
function gpStatusHtml(obj){ return '<div class="bk-status"><h4>📌 현재 핵심 상태 <span style="font-size:10.5px;font-weight:600;color:#8E9398;">(최신 Weekly 기준, 12/12 보고 = 12/7~11 주)</span></h4><ul>'+obj.status.map(function(s){return '<li class="bk-k-'+s[0]+'">'+s[1]+'</li>';}).join('')+'</ul></div>'; }
function gpJkmHtml(){
  if(!GP.jkm||!GP.jkm.length) return '';
  var rows=GP.jkm.slice().reverse().map(function(r){ var c=(r[4]||'').indexOf('+')===0?'up':((r[4]||'').indexOf('-')===0||(r[4]||'').indexOf('△')===0||(r[4]||'').indexOf('−')===0?'dn':''); return '<tr><td style="white-space:nowrap;">'+r[0]+'</td><td style="white-space:nowrap;">'+r[1]+'</td><td style="white-space:nowrap;">'+r[2]+' → '+r[3]+'</td><td class="'+c+'">'+r[4]+'</td><td>'+r[5]+'</td></tr>'; }).join('');
  return '<details class="bk-gloss" style="margin:0 0 12px;"><summary>📊 주간 JKM 로그 — 47주 전부 (최신이 위 · 보고된 월물·시작가→종가·변동)</summary><table class="gp-jkm"><tr><th>주차</th><th>월물</th><th>JKM</th><th>변동</th><th>한 줄 코멘트</th></tr>'+rows+'</table></details>';
}
function gpRender(pid){
  var p=gpProj(pid), d=document.getElementById('gp-detail'); var its=gpItems(pid); var sel=gpTrack[pid]||'all';
  var h='<div class="bk-dhead"><h3>'+p.icon+' '+p.name+'</h3><button type="button" class="bk-close" onclick="gpToggle(\''+pid+'\')">접기 ▲</button></div>';
  h+='<div class="bk-what"><span class="bk-tag">이 업무는?</span>'+p.what+'</div>';
  h+=gpStatusHtml(p);
  if (pid==='mi') h+=gpJkmHtml();
  h+=stTracksHtml(p,its,sel,'gpSetTrack');
  var list=its.filter(function(x){return sel==='all'||x.t===sel;});
  h+='<ul class="bk-tl">'+list.map(function(x,i){ return itemHtml(p,x,i===0?'<span class="bk-new">최신</span>':'',null); }).join('')+'</ul>';
  d.innerHTML=h;
}
function gpOpenFromSearch(pid){ gpToggle(pid,true); }
function gpSearch(q){
  var r=document.getElementById('gp-results'); q=(q||'').trim();
  if(!q){ r.classList.remove('open'); r.innerHTML=''; return; }
  var toks=q.toLowerCase().split(/\s+/).filter(Boolean);
  var strip=function(s){return s.replace(/<[^>]+>/g,'').toLowerCase();};
  var hits=GP.items.filter(function(x){ var p=gpProj(x.p); var hay=strip(x.title+' '+x.body+' '+x.tags.join(' ')+' '+p.name+' '+trName(p,x.t)); return toks.every(function(t){return hay.indexOf(t)>=0;}); }).sort(byDate);
  var byP={}; hits.forEach(function(x){ byP[x.p]=(byP[x.p]||0)+1; });
  var h='<h4>🔎 "'+q.replace(/</g,'&lt;')+'" 검색 결과 <span style="color:#C62828;">'+hits.length+'건</span> (전 업무 · 최신순)';
  GP.projects.forEach(function(p){ if(byP[p.id]) h+='<span class="bk-cat" onclick="gpOpenFromSearch(\''+p.id+'\')" title="업무 상세 열기">'+p.icon+' '+p.name+' '+byP[p.id]+'</span>'; });
  h+='<button type="button" class="bk-close" style="margin-left:auto;" onclick="document.getElementById(\'gp-q\').value=\'\';gpSearch(\'\')">지우기 ✕</button></h4>';
  if(!hits.length){ h+='<div style="font-size:12px;color:#8E9398;">일치하는 항목이 없습니다. 다른 표기(예: 고려아연 → KZ, 동서발전 → EWP, 옵셔널리티 → Optionality)로 검색해 보세요.</div>'; }
  else { h+='<ul class="bk-tl">'+hits.map(function(x){ var p=gpProj(x.p); return itemHtml(p,x,'<span class="bk-trk" style="background:#172A55;color:#fff;margin-left:6px;cursor:pointer;" onclick="gpOpenFromSearch(\''+x.p+'\')">'+p.icon+' '+p.name+'</span>',toks); }).join('')+'</ul>'; }
  r.innerHTML=h; r.classList.add('open');
}
document.addEventListener('DOMContentLoaded', gpInit);
/* ═══ G&P END ═══ */
"""
JS = JS.replace('__DATA__', js_data).replace('__CHIPS__', json.dumps(CHIPS, ensure_ascii=False)).replace("  document.querrySelectorAll && 0;\n", '')

# ── 2) panel
s = s[:mi.end()] + PANEL + '  ' + s[mj.start()+1:].lstrip(' ')
# ── 3) remove previous GP JS block first (idempotent; header distinct from the CSS header)
n_js = len(re.findall(r'/\* ═══ G&P본부 업무 대시보드 JS \(gp-\) ═══ \*/', s)); assert n_js <= 1, n_js
s = re.sub(r'\n/\* ═══ G&P본부 업무 대시보드 JS \(gp-\) ═══ \*/\nvar GP = .*?/\* ═══ G&P END ═══ \*/\n', '\n', s, flags=re.S)
assert '/* ═══ G&P END ═══ */' not in s
# ── 4) CSS (idempotent): remove previous GP CSS block, re-insert before the bk- CSS block
s = re.sub(r'\n/\* ═══ G&P본부 업무 대시보드 \(gp-\) ═══ \*/\n\.gp-cards .*?(?=\n/\* ═══ LNG 벙커링 업무 대시보드 \(bk-\) ═══ \*/)', '', s, flags=re.S)
assert s.count('/* ═══ G&P본부 업무 대시보드 (gp-) ═══ */') == 0
k = s.find('/* ═══ LNG 벙커링 업무 대시보드 (bk-) ═══ */'); assert k > 0
s = s[:k] + CSS.lstrip('\n') + '\n' + s[k:]
# ── 5) JS (after ST block, before last </script>)
b = s.rfind('</script>'); assert b > 0
s = s[:b] + JS.lstrip('\n') + s[b:]
# ── sanity: nothing structural lost
for must in ('id="div-gnp"', 'id="div-trading"', 'id="div-strategy"', '<!-- ST-DASH START -->', 'var ST = ', '<!-- GP-DASH START -->', '/* ═══ LNG 벙커링 업무 대시보드 (bk-) ═══ */', '</body>'):
    assert s.count(must) == 1, (must, s.count(must))
open(INDEX, 'w', encoding='utf-8').write(s)
print('built:', [(q['id'], q['n']) for q in projects], 'items', len(all_items), 'jkm', len(jkm_log))
