# G&P본부 업무 대시보드 데이터 (본부현황 › G&P본부 탭)

소스: `../2026_GnP본부Weekly_원문_12-5월.md`, `..._5-8월.md`, `..._9-12월.md` ('25.12/15 ~ '26.12/6 보고, 47주)

- `gp_mi.py` LNG 시황(MI)·Optionality 실행 — ITEMS + `JKM_LOG`(47주 주간 JKM 로그)
- `gp_ops.py` LNG Operations·통합재고 관리
- `gp_ket.py` KET 사업관리(#3 Tank·CEC 연계운영·KNOC)
- `gp_ewp.py` 동서발전 KAM
- `gp_dem.py` 울산 산업체 수요개발 / `gp_pipe.py` 석화단지 배관·인프라 확장
- `gp_pw.py` AIDC향 500MW 구역전기·VPP / `gp_cold.py` AIDC 냉열공급(AWS·SKB)
- `gp_ess.py` 미국 ESS GridFlex / `gp_bgd.py` 방글라데시 신규사업 / `gp_enr.py` 롯데SK에너루트
- `gp_summary.py` : 30초 요약(INTRO), 상단 핵심 박스(OVERVIEW), 용어(GLOSSARY), 검색 칩(CHIPS)
- `gp_build.py` : 위 데이터를 검증(validate)하고 `index.html`의 `<!-- GP-DASH START/END -->` 구간·CSS(gp-)·`<script>`의 GP 데이터로 주입. 경로는 스크립트 위치 기준(상대)이라 어디서 실행해도 됨. 재실행 시 기존 구간을 교체(idempotent).
- `gp_old_overview.html` : 대시보드 도입 전 G&P 패널 원문(아카이브 details에 그대로 포함됨)
- `AGENT_BRIEF.md` : 항목 작성 규칙(스키마·날짜·주차 라벨·kind)

새 Weekly 반영 절차: `gp_build.py`의 WEEKS에 새 주차 라벨 추가 → 해당 과제 파일 ITEMS에 `add(...)` 항목 추가(JKM이면 `JKM_LOG`도) → CAT['status'] 갱신 → `gp_summary.py` OVERVIEW 갱신 → `python3 gp_build.py` → 브라우저 확인 → 커밋.
