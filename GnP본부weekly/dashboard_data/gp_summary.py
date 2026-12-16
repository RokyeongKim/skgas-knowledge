# -*- coding: utf-8 -*-
INTRO = """<div style="font-weight:800;font-size:13.5px;margin-bottom:4px;">🧭 처음 보는 분을 위한 30초 요약 — G&amp;P본부(LNG본부)는 무슨 일을 하나</div>
G&amp;P본부는 SK가스의 <b>LNG를 사서(Procurement) 들여오고(Operations) 울산 터미널(KET·CEC)에 저장해 발전소·산업체에 공급하며, 그 자산을 바탕으로 전력·냉열·해외 인프라로 사업을 넓히는</b> 조직입니다. '25.12월부터 '26.12월까지 48주 CEO Weekly를 기준으로 보면 일은 11개 과제로 묶입니다.
<b>LNG 본업 4개</b> — ① LNG 시황(MI)·Optionality 실행(JKM 시황 판단과 카고 되팔기 수익), ② LNG Operations·통합재고 관리(ADP/NDS 수립·카고 입항·Tank Top/Bottom), ③ KET 사업관리(#3 Tank 상업운전·CEC 연계운영·KNOC 협상), ④ 동서발전 KAM(직수입 전환·MSPA·환상망).
<b>울산 수요·인프라 2개</b> — ⑤ 울산 산업체 수요개발(한화임팩트·한주·유니드·LS MnM·롯데), ⑥ 석화단지 배관·인프라 확장(SKGC 수출입업·NG/C3 배관·KDEH).
<b>전력·냉열 신사업 2개</b> — ⑦ AIDC향 500MW 구역전기·VPP, ⑧ AIDC 냉열공급(AWS·SKB, 11/14 FID 승인).
<b>해외·자회사 3개</b> — ⑨ 미국 ESS GridFlex(Great Kiskadee 운영·Raven 건설), ⑩ 방글라데시 LNG/LPG 인프라 신규사업, ⑪ 롯데SK에너루트(연료전지·열활용).
카드를 누르면 "이 과제는?" 설명, 현재 핵심 상태, 세부 업무(Track)별 일자별 진행(최신순)이 펼쳐지고, ① 시황 카드에는 47주 JKM 로그가 함께 붙어 있습니다. 글로벌 파트너십·대외·조직 이슈는 별도 카드 없이 관련 카드 안에 ℹ️ info로 들어가 있습니다."""

OVERVIEW = """<div class="bk-overview">
<div class="bk-ov"><div class="t">📈 시황·Optionality</div><div class="v">JKM 12/12 <b>$23.15</b>(-6.5%) · 연중 최고 $31.42(10/24)</div>중동 긴장 완화로 Brent·JKM·TTF 동반 하락, HH 급등 디커플링 · '26.11월 Unwind $7.4M · '27 옵셔널리티 4카고 계획</div>
<div class="bk-ov"><div class="t">🚢 Operations</div><div class="v">'27 AUP 확정 <b>12/30</b>으로 조정</div>Final ADP 지연(고려아연·SKE) · 동서발전 모의훈련 12/14~18·시운전 12/29~31 · 샤힌 12/10 현장 미팅</div>
<div class="bk-ov"><div class="t">🏗️ KET</div><div class="v">연계송출 <b>12/15 개시 재검토</b>(송출량 감소)</div>#3 Tank 7/1 상업운전 · CEC 4탱크 RRT 10/26~29 · 12/31 종합준공 목표 · 블렌딩 3년 계약</div>
<div class="bk-ov"><div class="t">🤝 동서발전 · 🏭 수요개발</div><div class="v">직수입 본등록 <b>7/10</b> · MSPA 9/14 체결</div>Spot 1st 카고 10/9 울산 양하 · 한화임팩트·LS MnM Pre-Package TUA 초안 · 한주 HH 100% 입찰</div>
<div class="bk-ov"><div class="t">⚡ 500MW · ❄️ 냉열</div><div class="v">냉열 FID 11/14 승인 · 500MW <b>1/7 위원회 보고</b> 준비</div>AWS·SKB 12월 계약 Process · 부지 7,000평·용수 4.4만톤 확인 · 동서발전 MOU 12/21 일정 확정</div>
<div class="bk-ov"><div class="t">🔋 ESS · 🇧🇩 방글라 · 🔆 에너루트</div><div class="v">Raven COD <b>'27.1월말</b> 목표</div>GK FCB '27.9 유예·화재 RCA 완료 · 방글라 '27.2월말 1차 의사결정 · 울산1호 4/12 상업운전</div>
</div>"""

GLOSSARY = [
 ('JKM / TTF / HH / Brent', '모두 가격 지수. JKM=일본·한국 LNG 현물가(아시아 기준), TTF=네덜란드 가스 허브가(유럽 기준), HH=Henry Hub 미국 가스가, Brent=북해 원유가. 장기계약은 대개 Brent·HH에, 현물은 JKM에 연동.'),
 ('MI', 'Market Intelligence, 시황 분석. 매주 Weekly 첫머리에 JKM 동향·수급·지정학 이슈를 정리해 포지션 판단 근거로 삼음.'),
 ('Optionality / Unwind / Net Spread', '장기계약으로 받을 카고를 국내 사용 대신 해외에 되팔 수 있는 선택권(Optionality). 그 포지션을 반대매매로 정리해 이익을 확정하는 것이 Unwind. Net Spread=되판 가격−구매 원가−운송 등 비용.'),
 ('Loss-cut / UQT / Paper', 'Loss-cut=손실 확대를 막기 위해 포지션을 정리하는 것. UQT=Unspecified Quantity Tolerance 등 계약상 물량 조정 여지를 이용한 스프레드 포지션. Paper=실물 없이 선물·스왑으로만 잡는 포지션.'),
 ('FEI', 'Far East Index, 극동 LPG 현물지수. LPG 연료전환 Hedge·3사 옵셔널리티의 LPG 매매가격 기준.'),
 ('PCG / ISDA / Credit 한도', 'PCG=Parent Company Guarantee(모회사 보증). ISDA=파생거래 표준계약. 맥쿼리·ENGIE·BP 등 거래상대방과 파생을 하려면 ISDA와 신용한도(PCG·LC)가 필요.'),
 ('ADP / AUP / NDS / DW', "ADP=Annual Delivery Program(연간 카고 인도 일정, 판매자와 합의), AUP=Annual Utilization Plan(터미널 연간 이용 계획, 이용자가 제출), NDS=Ninety Day Schedule(3개월 단위 세부 일정), DW=Delivery Window(카고 인도 가능 기간)."),
 ('Tank Top / Tank Bottom', '재고가 탱크 상한에 가까워 다음 카고를 받지 못할 위험(Top), 재고가 바닥에 가까워 송출이 끊길 위험(Bottom). Operations의 핵심 관리 지표.'),
 ('FM', 'Force Majeure, 불가항력. 판매자 설비 사고·전쟁 등으로 카고 인도가 불가능하다고 선언하는 것. 대체 카고 확보가 필요해짐.'),
 ('KET / CEC / KNOC', "KET=코리아에너지터미널(SK가스 51%·KNOC 49%, 울산 북항 LNG·Oil 터미널). CEC=Clean Energy Complex(SK가스 100%, 울산 LNG 탱크 4기). KNOC=한국석유공사, KET의 합작 파트너이자 협상 상대."),
 ('TUA / IUA / MSPA / HOA / PUA', 'TUA=Terminal Use Agreement(터미널 이용계약), IUA=Interface Use Agreement(설비 연계 이용계약), MSPA=Master Sale and Purchase Agreement(LNG 매매 기본계약, 개별 카고는 Confirmation으로 확정), HOA=Heads of Agreement(기본합의서), PUA=Pipeline Use Agreement(배관 이용계약).'),
 ('RRT / BOR / PDO / RFSU / MC / SC / COD', '시운전·준공 단계 용어. PDO=Pre-Drying Out(건조), RFSU=Ready For Start-Up, RRT=Reliability Run Test(연속 운전 시험), BOR=Boil-Off Rate(기화율 시험), MC=Mechanical Completion(기계적 준공), SC=Substantial Completion(실질 준공), COD=Commercial Operation Date(상업운전 개시).'),
 ('KAM', 'Key Account Management, 핵심 고객(동서발전) 전담 관리. 직수입 전환 지원·계약·운영 대응을 한 창구로 묶어 관계를 관리.'),
 ('환상망 / 직수입 / 음성#2', "환상망=KOGAS 전국 가스배관망에 연결해 울산↔타지역 간 가스를 주고받는 구조. 직수입=발전사가 KOGAS를 거치지 않고 LNG를 직접 수입(산업부 등록 필요). 음성#2=동서발전 음성 복합발전 2호기('30.2 COD 예정)."),
 ('LPG 블렌딩 / Dual Fuel', "블렌딩=LNG에 LPG를 섞어 열량·공급량을 조절하는 것(KNOC와 $2/ton 3년 계약). Dual Fuel=LNG·LPG 둘 다 쓸 수 있는 발전·보일러 설비."),
 ('구역전기 / VPP / CfD / LCOE', "구역전기=특정 구역에 발전소를 두고 전기를 직접 공급하는 사업(한전 송배전망 의존 축소). VPP=Virtual Power Plant(분산자원 통합 운영). CfD=Contract for Difference(차액정산 계약). LCOE=균등화 발전원가(원/kWh)."),
 ('AIDC / PUE / 냉열', 'AIDC=AI 데이터센터. PUE=Power Usage Effectiveness(데이터센터 전력효율, 1.0에 가까울수록 좋음). 냉열=LNG를 기화할 때 나오는 −160℃의 냉기를 데이터센터 냉각에 쓰는 것(AWS·SKB 대상).'),
 ('FID / Go/No-Go / Binding Cost', 'FID=Final Investment Decision(최종 투자 결정, 냉열 11/14 이사회 승인). Go/No-Go=단계별 진행 여부 판단. Binding Cost=EPC가 확정 책임지는 공사비.'),
 ('GridFlex / GK / Raven / ERCOT', "GridFlex=SK가스 미국 ESS 사업 법인. GK=Great Kiskadee(텍사스 200MW ESS, 운영 중). Raven=2호 ESS(건설·시운전, '27.1월말 COD 목표). ERCOT=텍사스 전력시장 운영기관."),
 ('FCB / LC / Forbearance / RCA / LD', 'FCB=First Citizens Bank(GK 대출 은행). LC=Letter of Credit(신용장). Forbearance=채무 상환 유예 합의. RCA=Root Cause Analysis(사고 원인 분석, 4/23 화재). LD=Liquidated Damages(지연 배상금).'),
 ('Pre-FEED / G2G / KIND / BIDA', 'Pre-FEED=개념설계 전 단계 검토. G2G=정부 간 협력. KIND=한국해외인프라도시개발지원공사(PPP 플랫폼). BIDA=방글라데시 투자개발청.'),
 ('ORC / 열활용', 'ORC=Organic Rankine Cycle, 연료전지 폐열로 추가 발전하는 설비(에너루트 Group#1). 열활용=연료전지 열을 인근 공장·태화 지역에 공급하는 사업.'),
 ('OFAC GL / 사할린 엔화결제', 'OFAC=미국 재무부 해외자산통제실, GL=General License(제재 예외 허가). 러시아 사할린 LNG 대금은 제재 때문에 엔화(JPY)로 SMBC 계좌를 통해 결제.'),
 ('S&OP', "Sales & Operations Planning. '25.12월 Optimization팀+Operations팀을 통폐합해 만든 팀(수요·공급·재고 통합 계획)."),
]

CHIPS = ['JKM','옵셔널리티','Unwind','사할린','ADP','Tank Top','FM','#3 Tank','CEC','KNOC','블렌딩','동서발전','MSPA','환상망','한화임팩트','한주','유니드','LS MnM','롯데','SKGC','NG 배관','500MW','VPP','냉열','AWS','FID','Great Kiskadee','Raven','FCB','방글라데시','에너루트','S-OIL','이사회','PCG']
