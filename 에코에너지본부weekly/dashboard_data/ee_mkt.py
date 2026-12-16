# -*- coding: utf-8 -*-
# Autogas 시장 창출 진척 데이터 (Eco Energy본부 CEO Weekly '25.12/8~12 ~ '26.12/7~11 주 보고 기준)
# k: done(완료/확정) prog(진행) plan(계획/예정) risk(이슈/리스크) mile(마일스톤) info(정보/시사점)

CAT = dict(
  id='mkt', icon='🚛', name='Autogas 시장 창출',
  sub='1톤 트럭 판매·현대/기아 협력 · 정책·보조금·법규 · 농어촌 수요 · 인프라(소형충전소·고속도로 휴게소·면세충전소) · 신차·R&D',
  what="(작성 중)",
  tracks=[('mkt1','1톤 트럭 판매 실적·현대/기아 협력(프로모션·LT2·PV5)'),
          ('mkt2','정책·보조금·법규(셀프충전·도넛탱크·면세유·EV 보조금·국회)'),
          ('mkt3','농어촌 수요(한농연 MOU·지자체 보조금·홍보)'),
          ('mkt4','인프라(스마트 소형충전소·고속도로 휴게소·면세충전소 오피넷)'),
          ('mkt5','신차·R&D(르노 LPG HEV·EREV·택시)')],
  status=[],
)

I = []
def add(c,t,d,w,k,title,body,tags):
    I.append(dict(c=c,t=t,d=d,w=w,k=k,title=title,body=body,tags=tags))

ITEMS = I
COVERAGE = "(작성 중)"
