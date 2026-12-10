# -*- coding: utf-8 -*-
# 방글라데시 LNG/LPG 인프라 신규사업 진척 데이터 (G&P본부 Weekly '25.12/15 ~ '26.12/6 보고 기준)
# k: done(완료/확정) prog(진행) plan(계획/예정) risk(이슈/리스크) mile(마일스톤) info(정보/시사점)

CAT = dict(
  id='bgd', icon='🇧🇩', name='방글라데시 LNG/LPG 인프라 신규사업',
  sub='정부·파트너 협의(장관·총리·BIDA·G2G KIND·MOU) · 사업모델·Pre-FEED·TF 추진체계',
  what="방글라데시에 <b>LPG·LNG 수입 터미널과 LNG/LPG Dual(겸용) 발전소</b>를 짓고 운영하는 사업을 당사가 제안·개발하는 과제입니다. 방글라데시는 발전의 약 45%를 LNG에 의존하지만 해상 FSRU(부유식 저장·재기화 설비) 2기 외에 육상(On-shore) 터미널이 없고, 연간 약 110카고 중 45%를 비싼 Spot(현물)으로 사다 써서 미·이란 사태 이후 전력·가스 부족이 심각합니다. 당사는 <b>마타바리(Matabari) 지역의 석탄발전 취소 부지</b>에 On-shore 터미널을 세우고 <b>LPG부터 시작해 LNG로 단계적으로 확장</b>하는 안을 제안하며, 울산에서 검증한 LNG/LPG Dual 발전 모델을 차별화 포인트로 내세웁니다. '26년 8월 본부장 출장(재무·에너지 장관, 투자청 BIDA 면담)으로 시작해 10월 말 에너지부 장관·Petrobangla(국영 가스회사) 대상 공식 사업제안 PT, 11/4 재무장관(ADB 동행) CEO 미팅까지 올라갔고, 총리가 CEO 방문을 요청하는 단계에 이르렀습니다. 추진 방식은 정부 재원이 부족한 현지 사정상 <b>PPP(민관협력)</b>, 특히 한국 KIND(해외인프라도시개발지원공사)의 <b>G2G(정부 간) Joint Platform</b>을 통해 경쟁입찰 없이 사업자로 지정받는 경로를 검토 중입니다. 11월 말 4개 모듈(Structure·Technical·Commercial·Operation) TF를 꾸리고 <b>Pre-FEED(기본설계 전 단계 개념설계) 수행사로 한국가스기술공사</b>를 선정, 현지 파트너 영원무역과 공동 발주해 <b>'27년 2월 말 1차 투자 의사결정</b>을 목표로 합니다.",
  tracks=[('bgd1','정부·파트너 협의(장관·총리·BIDA·G2G KIND·MOU)'),('bgd2','사업모델·Pre-FEED·TF 추진체계')],
  status=[
   ("prog","<b>Pre-FEED 수행사로 한국가스기술공사 선정</b>(12/6 보고): 2.5개월 내 수행 가능·현지 항만 데이터 채널 보유. 삼성물산(Whessoe)은 Jetty 검토 제외 등 Scope-out으로 탈락, 도쿄가스·오사카가스·포스코는 불참. 용역은 <b>Pre-FEED → LPG FEED → LNG FEED 3단계 단일계약, Gate별 Go/No-Go</b> 구조로 영원무역과 공동 발주 추진."),
   ("plan","<b>12/14주 현지 출장</b>: BIDA(투자청)와 G2G 논의 및 마타바리 Site Survey, OMERA(LPG 1위 사업자) 미팅. 출장 전 12/9 CEO께 TF 구성·Milestone·상세 추진방안 보고 예정. 총리가 당사 CEO 방문을 요청(11/14 보고)해 최고위급 면담 일정 조율 중."),
   ("done","<b>추진체계 확정</b>(11/28 보고): Structure·Technical은 G&P본부, Commercial은 BSC, Operation은 G&P+Trading의 4모듈 R&R, 매주 수요일 정례 TF. <b>'27년 2월 말 Pre-FEED 결과·경제성 기반 1차 의사결정</b>이 목표. 사업모델은 트레이딩·산업용 수요 개발을 포함하는 방향으로 고도화 중."),
   ("mile","정부 채널은 8월 출장(재무·에너지 장관·BIDA) → 10월 말 에너지부 장관·BPC·Petrobangla 대상 사업제안 PT → <b>11/4 재무장관(w/ADB) CEO 미팅</b>으로 격상. 정부는 <b>'29년 말 Full Operation</b>을 총리 목표로 제시, 당사는 Exclusive Study Window·Site/Jetty 배정·Government Facilitation 3가지를 요청."),
   ("risk","<b>G2G 경로 불확실</b>: 정부는 G2G PPP가 아니면 직접 MOU 체결이 어렵다는 입장이고, KIND는 방글라데시 교량사업 무산 이후 현지 재개에 소극적이며 G2G Platform은 법적 구속력이 없어 발주처-컨소시엄 별도 합의서가 실질 보호장치라는 의견. 정부의 서부(몽글라) 추진 요청에는 마타바리 외 불가 입장을 관철했으나 석탄발전 경쟁 대응은 GR 별도 과제."),
   ("info","시장 배경: 방글라데시는 '25년 12월 RPGCL 1월물 구매부터 '26년 8~9월 $21~28/MMBtu 고가 Spot 낙찰·14카고 긴급구매까지 Weekly MI에서 반복적으로 가격 민감 Spot 수입국으로 등장 → 당사 터미널 제안의 수요 근거. 11월 미 에너지부 장관 면담에서 방글라데시 연계 Energy Dominance Financing 소개 합의."),
  ],
)

I = []
def add(c,t,d,w,k,title,body,tags):
    I.append(dict(c=c,t=t,d=d,w=w,k=k,title=title,body=body,tags=tags))

# ───────── 12월: 시장 배경 (MI 섹션) ─────────
add('bgd','bgd2','2025-12-08','12/8~12','info','[시장 배경] 방글라데시 RPGCL 1월물 Spot 구매 — 가격 민감 수요국으로 첫 등장',
 "LNG MI: 동북아 난방 수요 약세로 Spot 구매가 관망세(JKM 2월물 $10.08→$9.84)인 가운데, 한국 일부 업체는 12~1월 물량을 Swap·연기한 반면 <b>POSCO와 방글라데시 RPGCL은 1월물을 구매</b>해 제한적 수요가 공존. 이후 3/9~13주(이란 전쟁 후 인도·방글라데시·태국 등 가격 민감국 일부 구매), 6/1~5주·6/15~19주(파키스탄·인도·방글라데시 Spot 구매 지속)에도 MI에서 반복 언급됨.",
 ['방글라데시','Bangladesh','RPGCL','Spot','JKM','MI','시장 배경'])

# ───────── 8월: 첫 출장·사업기회 발굴 ─────────
add('bgd','bgd1','2026-08-07','8/10~14','mile','8/7~10 방글라데시 출장: 재무·에너지 장관·BIDA·OMERA 면담, 장관 Proposal 요청',
 "8/7~8/10 방글라데시 출장을 통해 <b>Finance·Energy Minister 등 정부 고위 관계자, 투자청(BIDA) Chairman, OMERA(LPG 1위)·East Coast Group 등 현지 사업자 및 에너지 전문가와 연쇄 미팅</b>. 심각한 LNG 부족을 배경으로 On-shore LNG 터미널 및 LNG/LPG Dual 발전을 장기 솔루션으로 논의했으며, <b>에너지부 장관이 신속한 Proposal 제출을 희망</b>하는 등 복합 에너지 인프라 거점화 기회를 확인.",
 ['방글라데시','Bangladesh','출장','에너지부 장관','재무장관','BIDA','OMERA','East Coast Group'])
add('bgd','bgd2','2026-08-10','8/10~14','info','방글라데시 LNG 시장: FSRU 1기 화재, 45% Spot 의존, 육상 터미널 참여 사업자 전무',
 "출장에서 파악한 LNG 시장 현황: <b>FSRU 2기(1,100t/h) 가동 중이나 최근 1기 화재로 내수 부족 심각</b>. 연 약 110카고 중 <b>45%를 Spot에 의존</b>해 미-이란 사태로 비용 부담 가중 → 정부는 단기 추가 FSRU, 장기 On-shore 터미널을 검토 중이나 <b>현재 참여 사업자 전무</b>. 발전은 LNG 비중 약 45%이나 공급부족으로 가동률 하락, LNG 편중 우려에 석탄발전으로 선회(SEPCO 1.2GW Matabari 철회). 당사 LNG/LPG Dual 모델은 LNG 편중 리스크에서 자유롭다는 점을 차별화 포인트로 강조.",
 ['FSRU','1,100t/h','Spot 45%','110카고','On-shore 터미널','SEPCO','Matabari','석탄발전','Dual Fuel'])
add('bgd','bgd1','2026-08-10','8/10~14','prog','추진 방식: PPP 선호, 입찰 18개월 vs G2G Bilateral 가속 — 한-방글 CEPA 8/4 타결',
 "방글라데시는 재원 한계로 <b>PPP(민관협력)를 선호</b>하나 Global Tendering은 약 18개월 소요로 지연 리스크 상존. <b>정부 포함 G2G PPP는 Bilateral 협상으로 가속화 가능</b>하며, <b>한-방글 CEPA 타결(8/4)</b>로 정부 협조 확보 여건이 우호적이라고 판단.",
 ['PPP','G2G','Global Tendering','18개월','CEPA','Bilateral'])
add('bgd','bgd2','2026-08-10','8/10~14','prog','핵심 사업기회 3가지: On-shore 터미널(20만평)·NG 배관 50km·Dual 발전(마타바리)',
 "출장 결과 도출한 핵심 사업 기회: <b>① On-shore LNG 터미널</b> — 정부 소유 부지 20만평, 유휴 Jetty·Draft 13m+ 활용으로 즉시 추진 가능, <b>② NG 배관</b> — 기존 배관 Full Capa. 도달, 신규 터미널 시 약 50km 증설 필요, <b>③ LNG/LPG Dual 발전</b> — Matabari 유휴부지·Chittagong KEPZ 활용. 후속 조치로 Matabari 석탄발전 취소부지의 LNG 터미널 전용 가능성 및 송전계통·VOC 검토, Chittagong 지역 VLGC 수용성(Draft 8m) 추가 확인, 에너지부 대상 Proposal 신속 준비.",
 ['On-shore 터미널','20만평','Jetty','Draft 13m','NG 배관','50km','Dual 발전','Matabari','Chittagong','KEPZ','VLGC','Proposal'])
add('bgd','bgd2','2026-08-17','8/17~21','info','[시장 배경] 방글라데시, $21~23 고가에도 Spot 지속 구매·긴급조치로 14카고 구매 승인',
 "LNG MI(8/22 보고): 8/17 미-이란 60일 임시합의 시한 종료 후 호르무즈 재개방 교착으로 JKM 10월물 7.2% 상승($22.94). 남아시아 실수요로 <b>인도·방글라데시가 8~9월물을 $21~23/MMBtu 고가에도 Spot 구매 지속, 방글라데시 정부는 긴급 조치로 14카고 구매 계획 승인</b>. 전주(8/10~14) MI에서도 방글라데시 Spot 구매 지속이 JKM 9.6% 상승 요인으로 언급됨 — 같은 주 본부장 출장에서 확인한 심각한 LNG 부족 상황과 일치.",
 ['방글라데시','Bangladesh','14카고','긴급구매','Spot','$21~23','MI','시장 배경'])
add('bgd','bgd2','2026-08-31','8/31~9/4','info','[시장 배경] 방글라데시 9~10월 인도분 $23~28/MMBtu 낙찰 — 장기 커브 강세 하방 지지',
 "LNG MI(9/5 보고): JKM 11월물 8.5% 상승($25.15), '27년 4Q물까지 강세 확산. <b>방글라데시가 9~10월 인도분을 $23~28/MMBtu에 낙찰 체결</b>하고 인도·파키스탄·베트남도 입찰 발행을 지속하며 하방 지지. 이후 9/7~11주(방글라데시·베트남 10월물 Tender 지속), 9/14~18주(방글라데시 10월 인도분 3카고 Tender 발행)에도 연속 언급. 9/14~18 Gastech 2026에서는 Trafigura가 방글라데시·고려아연 관련 Spot 협력을 제기.",
 ['방글라데시','Bangladesh','$23~28','Tender','Spot','Trafigura','Gastech','MI','시장 배경'])

# ───────── 10월 말~11월 초: 공식 사업제안 PT·MOU/G2G 경로 ─────────
add('bgd','bgd1','2026-10-26','10/26~30','mile','에너지부 장관·BPC·Petrobangla 사업제안 PT: 긍정 반응, 서부 요청에 마타바리 외 불가 관철',
 "방글라데시 출장을 통해 <b>에너지부 장관, BPC·Petrobangla 회장 등을 대상으로 공식 사업제안 PT</b>를 진행, LPG·LNG 인프라의 필요성과 투자 가능성에 대해 긍정적 반응 확인. <b>정부 측의 서부(몽글라 인근) 추진 요청에 대해서는 마타바리 외 불가 입장을 관철</b>. 석탄발전 예정부지의 태양광 계획에 대해서는 수입 인프라 최적지 활용이 더 나은 옵션임을 설명했고, 정부는 FS 결과를 신속히 공유하면 계획 변경도 가능하다는 의견. 공식 사업 추진 검토 착수에 공감대를 형성해 추진조직 구성과 신속한 진행이 필요한 상황.",
 ['사업제안 PT','에너지부 장관','BPC','Petrobangla','마타바리','Matabari','몽글라','서부','태양광','FS'])
add('bgd','bgd1','2026-10-26','10/26~30','prog','MOU 방식: 정부 직접 MOU 불가 → BPC·Petrobangla·PDC 3사 MOU + Exclusivity',
 "정부가 <b>G2G PPP 형태가 아니면 직접 MOU 체결이 어렵다는 입장</b>이어서, <b>BPC·Petrobangla·PDC 3사 MOU 체결과 정부와의 별도 Exclusivity 보장</b> 방안을 논의. MOU 문건은 전달 완료. 3사 MOU·Gentleman Agreement는 당사 법무 및 현지 법률사무소(DFDL)와 검토 협의 예정.",
 ['MOU','BPC','Petrobangla','PDC','Exclusivity','Gentleman Agreement','DFDL','법무'])
add('bgd','bgd1','2026-10-26','10/26~30','risk',"G2G 경로: KIND PPP Joint Platform('29년 유효)이 최단 경로, KIND는 소극적",
 "G2G 추진 경로로 <b>KIND(해외인프라도시개발지원공사)의 한-방 PPP Joint Platform</b> 활용을 검토한 결과 KIND-PPPA MOU가 <b>'29년까지 유효</b>하며 Webinar 형태 개최도 가능함을 확인. G2G Policy상 상대국 정부가 Investor를 선정하므로 <b>KIND 지정 시 경쟁입찰 예외 근거 확보가 가능해 가장 빠른 방안</b>으로 판단. 차주 초 이행절차 자료 수령 후 공문 발송 예정이나, <b>KIND가 방글라데시 교량사업 무산 이후 현지 사업 재개에 부정적인 입장</b>이어서 이행 의사 확보가 관건.",
 ['KIND','G2G','PPP Joint Platform','PPPA','경쟁입찰 예외','교량사업','리스크'])
add('bgd','bgd1','2026-11-04','10/26~30','plan','Next Step: 11/4(수) 방글라데시 재무장관(w/ADB)과 CEO 미팅 예정',
 "차주 수요일(11/4) <b>방글라데시 재무장관(w/ADB)과 당사 CEO 미팅</b> 예정. 3사 MOU·Gentleman Agreement는 당사 법무 및 현지 법률사무소(DFDL)와 검토 협의 예정.",
 ['재무장관','ADB','CEO 미팅','11/4','DFDL'])

# ───────── 11월: 재무장관 CEO 미팅·총리 면담 추진·Pre-FEED 착수 ─────────
add('bgd','bgd1','2026-11-04','11/9~13','mile','11/4 재무장관(w/ADB) CEO 미팅: 마타바리 LPG→LNG 단계 개발안, 정부 요청 3가지 전달',
 "<b>11/4 재무장관 및 ADB 수행단과 당사 CEO가 참석</b>해 SK 역량·울산 사례와 <b>마타바리 LPG→LNG 단계적 개발안</b>을 설명하고, 정부 요청사항 3가지 — <b>① Exclusive Study Window ② Site·Jetty 배정 ③ Government Facilitation</b> — 를 전달. 부지는 JICA 마스터플랜 기준으로 재확인 예정. 정부는 총리 목표로 <b>'29년 말 Full Operation</b>을 제시.",
 ['재무장관','ADB','CEO','마타바리','LPG→LNG','Exclusive Study Window','Site·Jetty','Government Facilitation','JICA',"'29년 Full Operation"])
add('bgd','bgd1','2026-11-09','11/9~13','plan','총리, 당사 CEO 방문 요청 → 최고위급 면담 조율, Pre-FEED→FEED 단계 계획 제시 예정',
 "11/4 재무장관 미팅을 계기로 <b>방글라데시 총리가 당사 CEO 방문을 요청</b>해 와 정부 최고위급과의 면담 일정이 잡힐 예정. 면담에서는 Pre-FEED 준비 착수 사실과 <b>단계별(Pre-FEED → FEED) 추진 계획</b>을 제시할 예정. KIND G2G Platform 활용 방안 미팅도 차주 진행 예정. (당사와 영원무역은 이미 Pre-FEED 준비에 착수해 사업 추진에 속도감이 붙는 상황)",
 ['총리','CEO 방문','최고위급 면담','Pre-FEED','FEED','KIND','영원무역'])
add('bgd','bgd2','2026-11-12','11/9~13','prog','Pre-FEED 수행사 물색: 삼성물산(Whessoe)·Tokyo Gas Engineering 협의 착수',
 "당사와 영원무역이 <b>Pre-FEED 준비에 착수</b>해 수행사 선정을 논의 중. <b>삼성물산과 2차 논의(11/12)</b>에서 영국 자회사 <b>Whessoe</b>를 통한 수행 가능 의견을 확인했으며 단기 착수 가능 여부는 차주 초 회신 예정. <b>Tokyo Gas Engineering</b>과도 수행 범위·일정 협의 Call을 11/17 진행.",
 ['Pre-FEED','삼성물산','Whessoe','Tokyo Gas Engineering','영원무역','수행사'])
add('bgd','bgd1','2026-11-16','11/16~20','info','미 에너지부 장관 면담: 방글라데시 연계 Energy Dominance Financing 소개 합의',
 "미국 출장 중 미 에너지부 장관 면담에서 당사가 미국산 LPG 확산의 Ambassador 역할을 수행하겠다는 구상을 전달하고 개발도상국 대상 Financing 지원 등을 요청, 후속 조치로 <b>방글라데시 사업과 연계한 Energy Dominance Financing 활용 방안을 소개받기로 합의</b>. (8/17~21주 EPD 방한 시 당사 글로벌 LPG 발전 구상이 차기 미 에너지부 장관의 프로판 보급 이니셔티브와 방향이 일치해 EPD가 미팅을 주선)",
 ['미 에너지부','DOE','Energy Dominance Financing','EPD','미국산 LPG','Financing'])

# ───────── 11월 말: 추진체계 수립·수행사 협의·G2G 합의문건 ─────────
add('bgd','bgd2','2026-11-23','11/23~27','done',"추진체계 수립: 4모듈 R&R·매주 수요일 정례 TF, '27.2월말 1차 의사결정 목표",
 "BSC를 포함한 추진 조직 미팅으로 R&R을 정의 — <b>Structure·Technical은 G&P본부, Commercial은 BSC, Operation은 G&P가 Trading과 협력</b>. <b>매주 수요일 정례 TF</b>를 운영하며 <b>'27년 2월 말 Pre-FEED 결과와 경제성을 토대로 한 1차 의사결정 Cut</b>을 목표. Commercial 검토로 원가·마진 및 터미널 경제성 모델을 작성 중.",
 ['추진체계','4모듈','R&R','BSC','정례 TF','1차 의사결정',"'27.2월말",'경제성 모델'])
add('bgd','bgd2','2026-11-27','11/23~27','prog','Pre-FEED 수행사 협의: 가스기술공사 11/27 미팅, 삼성물산·Osaka Gas 병행',
 "Pre-FEED 수행사 선정을 위해 <b>가스기술공사와 11/27 미팅</b> 후 차주 Proposal 예상, <b>삼성물산(Whessoe)</b>은 Proposal 접수 예정, <b>Osaka Gas Engineering</b>과는 차주 초 Call 예정. 12/14주 OMERA 미팅과 마타바리 현장 방문 Agenda를 준비하며 출장 전 사장님께 TF 구성·Milestone·출장 계획 보고 예정.",
 ['Pre-FEED','가스기술공사','삼성물산','Whessoe','Osaka Gas Engineering','OMERA','마타바리','출장'])
add('bgd','bgd1','2026-11-27','11/23~27','prog','KIND 협의(11/27): MOU를 G2G 합의문건으로 대체 — Exclusivity·F/S 권한 반영',
 "<b>KIND 협의(11/27)</b>에서 G2G Joint Platform 조속 개최와 BIDA–KIND 후속 일정 구체화를 요청. <b>MOU를 대체하는 합의문건</b>에 컨소시엄 <b>Exclusivity·F/S 수행 권한, 부지·Jetty 사용료 산정 투명성, Affiliate·SPV 확장 문구</b> 반영을 추진. (10/26~30주 정부가 직접 MOU 체결은 어렵다고 한 데 따른 대안)",
 ['KIND','G2G Joint Platform','BIDA','합의문건','MOU 대체','Exclusivity','F/S','Jetty 사용료','SPV'])

# ───────── 12월 초: 수행사 선정·용역구조·사업모델 고도화·출장 준비 ─────────
add('bgd','bgd2','2026-11-30','11/30~12/4','done','Pre-FEED 수행사 한국가스기술공사 선정(2.5개월 수행) — 삼성물산 탈락, 도쿄·오사카가스 불참',
 "<b>Pre-FEED 수행사로 한국가스기술공사를 최적안으로 선정</b>(2.5개월 내 수행 가능, Pre-FEED 경험, 현지 항만 데이터 확보 채널). <b>삼성물산(Whessoe)은 Jetty 검토 제외 등 Scope-out이 많아 탈락</b>했고 도쿄가스·오사카가스·포스코는 일정·인력 사유로 불참. 영원무역과 공동 발주에 대한 공감대 형성.",
 ['한국가스기술공사','가스기술공사','Pre-FEED','수행사 선정','2.5개월','삼성물산','Whessoe','영원무역','공동 발주'])
add('bgd','bgd2','2026-11-30','11/30~12/4','prog','용역 구조: Pre-FEED·LPG·LNG FEED 3단계 단일계약, Gate별 Go/No-Go, 공동발주',
 "용역은 <b>Pre-FEED·LPG FEED·LNG FEED 3단계를 단일 계약</b>으로 하되 <b>Gate별 Go/No-Go로 투입분만 중간 정산</b>하여 No-Go 시 추가 비용이 없도록 설계. <b>영원무역에 사전 공유하여 공동 발주 공감대 형성</b>. 가스기술공사의 12/14주 출장 동행은 Pre-FEED 사전 착수 의사결정이 전제.",
 ['3단계 단일계약','Gate','Go/No-Go','LPG FEED','LNG FEED','영원무역','공동 발주','가스기술공사'])
add('bgd','bgd2','2026-11-30','11/30~12/4','prog','사업모델 고도화: 트레이딩·산업용 수요 포함, Captive 검토 — 12/9 CEO 보고',
 "사업모델은 <b>트레이딩·산업용 수요 개발을 포함하는 모델</b>로 수립하고 <b>Off-take 일부의 Captive 확보</b>를 검토. 부지·Jetty 협상과 석탄발전 경쟁 대응은 GR 별도 과제로 운영, <b>LNG는 기술 검토 후 조기 판단</b>. Commercial·Partnering 모듈 통합과 Trading 인력 투입으로 TF 보강(사장님 별도 논의 예정). <b>12/9 CEO께 상세 추진방안 보고 예정</b>.",
 ['사업모델','트레이딩','산업용 수요','Off-take','Captive','GR','TF 보강','12/9 CEO 보고'])
add('bgd','bgd1','2026-12-14','11/30~12/4','plan',"12/14주 출장: BIDA G2G·마타바리 Site Survey — KIND, Platform 구속력 없음 의견",
 "<b>12/14주 BIDA와 G2G 논의 및 마타바리 Site Survey</b>를 계획(BIDA는 G2G 합의 후 현장 방문 지원 입장). <b>KIND는 G2G Platform이 법적 구속력이 없어 Key Terms 반영이 어렵고, 발주처-컨소시엄 별도 합의서가 실질적 보호장치라는 의견</b>. (11/23~27주 MOU를 G2G 합의문건으로 대체하려던 방향에 대한 KIND의 한계 제시)",
 ['BIDA','G2G','마타바리','Site Survey','KIND','법적 구속력','별도 합의서','출장','12/14'])

ITEMS = I

COVERAGE = ("14/47 주차 언급 (본사업 6주: 8/10~14, 10/26~30, 11/9~13, 11/16~20, 11/23~27, 11/30~12/4 + MI 시장배경 언급 8주: 12/8~12, 3/9~13, 6/1~5, 6/15~19, 8/17~21, 8/31~9/4, 9/7~11, 9/14~18) "
            "· 언급 없는 주차: 12/15~19, 12/22~26, 12/29~1/2, 1/5~9, 1/12~16, 1/19~23, 1/26~30, 2/2~6, 2/9~13, 2/16~20, 2/23~27, 3/2~6, 3/16~20, 3/23~27, 3/30~4/3, 4/6~10, 4/13~17, 4/20~24, 4/27~5/1, 5/4~8, 5/11~15, 5/18~22, 5/25~29, "
            "6/22~26, 6/29~7/3, 7/6~10, 7/13~17, 7/20~24, 7/27~31, 8/3~7, 10/5~9, 10/12~16, 10/19~23 "
            "(※ 본사업은 8/15 보고에서 첫 등장, 10/26~30주부터 매주 보고; 6/14·8/29·9/27·10/4·11/7 보고분은 Weekly 자체 미수록)")
