# -*- coding: utf-8 -*-
# (작성 중) KOGAS 연동·LNG 대체 판매
CAT = dict(id='kogas', icon='🔥', name='KOGAS 연동·LNG 대체 판매', sub='', what='', tracks=[('kogas1','월별 산업용 도매가 발표·손익 영향'),('kogas2','미수금 잔액·정산단가·도시가스 공급비'),('kogas3','KOGAS LNG Spot 대체 공급(JKM 연동)')], status=[])
I = []
def add(c,t,d,w,k,title,body,tags):
    I.append(dict(c=c,t=t,d=d,w=w,k=k,title=title,body=body,tags=tags))
add('kogas','kogas1','2025-12-29','12/29~1/2','info','KOGAS 1월 산업용 도매가 854.2원/kg(+21.7): 경영계획비 -38.2, 손익 -10억','partial','[]')
ITEMS = I
COVERAGE = ''
KOGAS_LOG = [('12/29~1/2','1월','854.2','+21.7','-38.2 / -35','경영계획비 -10억(30천톤), 동절기 前 Spot 선구매로 Spot 비중 축소')]
