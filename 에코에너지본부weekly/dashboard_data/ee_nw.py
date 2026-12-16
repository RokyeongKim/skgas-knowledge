# -*- coding: utf-8 -*-
# 프로판 N/W 운영 최적화 (Eco Energy본부 Weekly '25.12/8~12 ~ '26.12/7~11) — 작성 중
CAT = dict(
  id='nw', icon='🏭', name='프로판 N/W 운영 최적화',
  sub='강원권 통합(동해·삼척·코스모·대일) · 충청권(좋은에너지·서산·한유에너지) · 기타 N/W·임대차·채권 관리 · 충전소 안전·자산 관리',
  what="작성 중",
  tracks=[('nw1','강원권 통합(동해·삼척·코스모·대일)'),('nw2','충청권(좋은에너지·서산·한유에너지)'),('nw3','기타 N/W·임대차·채권 관리(신성·D사·잔여 9개소·엘림)'),('nw4','충전소 안전·자산 관리(요약)')],
  status=[],
)
I = []
def add(c,t,d,w,k,title,body,tags):
    I.append(dict(c=c,t=t,d=d,w=w,k=k,title=title,body=body,tags=tags))
ITEMS = I
COVERAGE = "작성 중"
