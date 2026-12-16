# Eco Energy본부 업무 대시보드 데이터 (본부현황 › EcoEnergy본부 탭)

소스: `../2026_EcoEnergy본부Weekly_원문_12-5월.md`(Notion 22주), `../2026_EcoEnergy본부Weekly_원문_5-12월.md`(메일 26주) — '25.12/8~12 주 ~ '26.12/7~11 주, 48주

- `ee_sales.py` 민수 대리점 판매·M/S — ITEMS + `SALES_LOG`(주간 판매 로그)
- `ee_nw.py` 프로판 N/W 운영 최적화(강원·충청 통합, 충전소 안전·자산 요약 트랙 포함)
- `ee_wego.py` wego inside 차별화·SCM 자동화(B/L 수송체계 재편·수요처 DB·AI 주문추천)
- `ee_mkt.py` Autogas 시장 창출 / `ee_cust.py` Autogas 고객 선점·N/W 확보
- `ee_src.py` TSP 소싱·Optionality·Hedge / `ee_kogas.py` KOGAS 연동·LNG 대체 판매 — ITEMS + `KOGAS_LOG`(도매가·미수금 로그)
- `ee_naph.py` 납사대체·PDH·정유사 교환 / `ee_ind.py` 산업체 수요개발·자가발전
- `ee_summary.py` : 30초 요약(INTRO), 상단 핵심 박스(OVERVIEW), 용어(GLOSSARY), 검색 칩(CHIPS)
- `ee_build.py` : 위 데이터를 검증(validate)하고 `index.html`의 `<!-- EE-DASH START/END -->` 구간·CSS(ee-)·`<script>`의 EE 데이터로 주입. 경로는 스크립트 위치 기준(상대)이라 어디서 실행해도 됨. 재실행 시 기존 구간을 교체(idempotent).
- `ee_old_overview.html` : 대시보드 도입 전 EcoEnergy 패널 원문('26.5 기준, 아카이브 details에 그대로 포함됨)
- `AGENT_BRIEF.md` : 항목 작성 규칙(스키마·날짜·주차 라벨·kind·카테고리별 범위와 귀속)

주차 라벨은 **업무주차(월~금)** 기준입니다(예: '12/7~11'). G&P·전략본부 대시보드는 보고일 기준 라벨을 쓰므로 본부 간 표기가 다릅니다.

새 Weekly 반영 절차: `ee_build.py`의 WEEKS에 새 주차 라벨 추가 → 해당 과제 파일 ITEMS에 `add(...)` 항목 추가(판매현황은 `SALES_LOG`, 도매가·미수금은 `KOGAS_LOG`도) → CAT['status'] 갱신 → `ee_summary.py` OVERVIEW 갱신 → `python3 ee_build.py` → 브라우저 확인 → 커밋.
