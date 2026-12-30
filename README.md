<a id="home"></a>

<p align="center"><img src="docs/assets/airport-dawn.jpg" width="100%" alt="인천공항 T2 전경과 흰 승용차 옆 인도에서 키를 주고받는 고객과 기사"></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-title-dark.svg"><source media="(prefers-color-scheme: light)" srcset="docs/assets/hero-title-light.svg"><img src="docs/assets/hero-title-light.svg" width="460" alt="차부탁해 · 인천공항 주차대행 예약 시스템"></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/slogan-dark.svg"><source media="(prefers-color-scheme: light)" srcset="docs/assets/slogan-light.svg"><img src="docs/assets/slogan-light.svg" width="640" alt="떠날 때는 가볍게, 돌아올 때는 제시간에."></picture></p>

출국할 때 맡긴 차를 귀국 일정에 맞춰 돌려주는 인천공항 주차대행 서비스입니다. 고객·기사·관리자가 같은 예약에서 차량 상태와 인도 시각을 확인하고, 비대면 출고 시 주차비 환급까지 처리하도록 설계합니다.

<p align="center"><img src="https://img.shields.io/badge/%EA%B3%A0%EA%B0%9D-%EB%AA%A8%EB%B0%94%EC%9D%BC_%EC%9B%B9-136A62?style=flat-square&labelColor=243848" alt="고객 모바일 웹"> <img src="https://img.shields.io/badge/%EA%B8%B0%EC%82%AC-%EB%AA%A8%EB%B0%94%EC%9D%BC_%EC%9B%B9-2D578C?style=flat-square&labelColor=243848" alt="기사 모바일 웹"> <img src="https://img.shields.io/badge/%EA%B4%80%EB%A6%AC%EC%9E%90-PC_%2B_%EB%AA%A8%EB%B0%94%EC%9D%BC-8B502A?style=flat-square&labelColor=243848" alt="관리자 PC + 모바일"> <a href="https://github.com/kimtaeyang88/PRS_project/actions/workflows/backend-ci.yaml"><img src="https://img.shields.io/github/actions/workflow/status/kimtaeyang88/PRS_project/backend-ci.yaml?branch=main&style=flat-square&label=Backend%20CI&logo=githubactions&logoColor=white&labelColor=243848" alt="Backend CI"></a></p>

<p align="center"><a href="#scope"><picture><source media="(max-width: 355px)" srcset="docs/assets/nav-flow-xs.svg"><source media="(max-width: 520px)" srcset="docs/assets/nav-flow-sm.svg"><img src="docs/assets/nav-flow.svg" alt="서비스 흐름"></picture></a><a href="#status"><picture><source media="(max-width: 355px)" srcset="docs/assets/nav-status-xs.svg"><source media="(max-width: 520px)" srcset="docs/assets/nav-status-sm.svg"><img src="docs/assets/nav-status.svg" alt="개발 현황"></picture></a><a href="#start"><picture><source media="(max-width: 355px)" srcset="docs/assets/nav-start-xs.svg"><source media="(max-width: 520px)" srcset="docs/assets/nav-start-sm.svg"><img src="docs/assets/nav-start.svg" alt="빠른 실행"></picture></a></p>

<details>
<summary><b>📑 목차 한눈에 보기</b></summary>

<table>
<tr><td width="450"><a href="#scope">01 · 서비스 흐름</a></td><td width="450"><a href="#demo">02 · 실행 결과 미리보기</a></td></tr>
<tr><td width="450"><a href="#show">03 · 역할별 화면</a></td><td width="450"><a href="#status">04 · 개발 현황</a></td></tr>
<tr><td width="450"><a href="#design">05 · 핵심 설계</a></td><td width="450"><a href="#architecture">06 · 구조와 기술 스택</a></td></tr>
<tr><td width="450"><a href="#start">07 · 빠른 실행과 검증</a></td><td width="450"><a href="#team">08 · 저장소와 팀</a></td></tr>
<tr><td width="450"><a href="#faq">09 · FAQ와 데이터 보호</a></td><td width="450"><a href="#docs">10 · 문서 지도와 출처</a></td></tr>
</table>

</details>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/journey-dark.svg"><source media="(prefers-color-scheme: light)" srcset="docs/assets/journey-light.svg"><img src="docs/assets/journey-light.svg" width="100%" alt="예약·확정 → 기사 배정 → 인수·촬영 → 귀국편 확인 → 차량 인도 → 필요 시 환급"></picture></p>

> [!IMPORTANT]
> `PRS_project`의 `main` 브랜치에서 **기사 배정 규칙**(Agent 1~3)과 **예약 확정 안내문 생성·검증과 감사 기록**을 테스트할 수 있습니다.
> 역할별 웹 화면은 가상 예약 시안이며, 실제 발송·자동 배정 확정·운영 배포는 연결 전입니다.

<p align="center"><img src="docs/assets/service-preview-3roles.svg" width="100%" alt="지연된 귀국편 한 건에 대한 고객의 주차비 청구, 기사의 위치 기록, 관리자의 환급 검토"></p>

<p align="center"><sub>가상 예약 024 · T1 B구역 비대면 출고 및 고객 결제 주차비 6,000원 환급 검토 시안</sub></p>

- **고객**은 주차 위치를 확인하고 결제한 주차비의 환급을 신청합니다.
- **기사**는 차량 사진과 주차 위치를 예약에 기록합니다.
- **관리자**는 영수증을 검토하고 정산 자료를 내보냅니다.

<a id="scope"></a>

## 서비스 흐름과 개선 방향

계획한 서비스 흐름에서는 귀국편이 지연되면 대면 가능 여부를 먼저 확인합니다. 비대면으로 전환하면 단기주차장 위치를 안내하고 고객이 선결제한 요금의 환급 신청을 받습니다.

| 업무 | 기존 수작업 | 차부탁해 개선 방향 |
| --- | --- | --- |
| **예약 변경** | 연락 일정을 목록과 수동 대조 | 편명·도착 예정 시각을 예약에 통합 기록 |
| **기사 배정** | 근무표와 예약 시각을 수기 비교 | 이동 가능 후보와 미배정 사유를 자동 제시 |
| **차량 증빙** | 단체 대화방에서 사진을 찾아 전달 | 예약별 인수 기록과 고객 공개 범위를 분리 관리 |
| **귀국·정산** | 운항 변동과 영수증을 따로 확인 | 인도 방식 변경과 환급 내역을 한 예약에서 조회 |

**운영 원칙(설계 기준)** — 입고·출고 업무별 담당 기사 기록 · 고객 차량 1인 탑승 · 최종 배정 관리자 확정 · 사진·계좌 권한 분리

<a id="demo"></a>

## 실행 결과 미리보기

<p align="center"><img src="docs/assets/demo-cli.svg" width="100%" alt="기사 361건과 메시지 응용 19건 통과 · 연속 배정과 예약 확정은 별개 판정"></p>

**빠른 실행 380건 통과** · `PRS_project@7467bd2`

- 위 두 명령은 기사 배정 361건과 메시지 응용 계층 19건을 검증합니다.
- [Ubuntu CI 전체 결과](https://github.com/kimtaeyang88/PRS_project/actions/runs/52655290843)는 **403건 통과**입니다. 메시지 모듈 42건에는 응용 19건, 도메인 2건, 감사 로그 21건이 포함됩니다.
- 기사 테스트에서 공유 목데이터가 필요한 6건은 건너뛰었고, 예상 실패 10건과 하위 테스트는 통과 합계에서 제외했습니다.

<a id="show"></a>

## 역할별 화면과 기능

<table>
<tbody>
<tr>
<td width="450" valign="top">
<img src="docs/assets/showcase-customer.svg" width="100%" alt="고객 · 모바일 웹 예시"><br><br>
<b>고객 · 모바일 웹</b> &nbsp;<sub>기획 시안</sub><br>
• 일정·귀국편 등록 및 예약 변경, 인수 사진 확인<br>
• 비대면 출고 시 주차 위치 확인 후 영수증·환급 계좌 제출
</td>
<td width="450" valign="top">
<img src="docs/assets/showcase-admin.svg" width="100%" alt="관리자 · 모바일과 PC 예시"><br><br>
<b>관리자 · 모바일·PC</b> &nbsp;<sub>기획 시안</sub><br>
• 예약·입출고 목록에서 담당 기사 지정 및 재배정<br>
• 귀국편 지연 시 시각 조정, 환급 검토 후 정산 내보내기
</td>
</tr>
<tr>
<td width="450" valign="top">
<img src="docs/assets/showcase-driver.svg" width="100%" alt="기사 · 모바일 웹 예시"><br><br>
<b>기사 · 모바일 웹</b> &nbsp;<sub>기획 시안</sub><br>
• 배정 차량 확인 및 인수 당시 차량 상태 기록<br>
• 출고 시 주차 위치·영수증 등록 및 완료 처리
</td>
<td width="450" valign="top">
<img src="docs/assets/showcase-engine.svg" width="100%" alt="기사 배정과 확정 안내 예시"><br><br>
<b>기사 배정 · 확정 안내</b> &nbsp;<sub>main 구현 · 판정 예시</sub><br>
• T1 09:00 인도 → 09:13 셔틀 → 도보 10분 → T2 09:40 입고 가능<br>
• 예약 저장·결제 확인 시 <code>CHA-02</code> 확정 안내문 생성
</td>
</tr>
</tbody>
</table>

<p align="right"><sub><a href="#home">↑ 맨 위로</a></sub></p>

<a id="status"></a>

## 개발 로드맵과 진행 현황

<sub>2026-12-30 `main` (PR #14) 기준 · 구현 표시는 적힌 범위에 한정</sub>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/roadmap-dark.svg"><source media="(prefers-color-scheme: light)" srcset="docs/assets/roadmap-light.svg"><img src="docs/assets/roadmap-light.svg" width="100%" alt="Phase 1 핵심 도메인 완료, Phase 2 통합·기록 진행 중, Phase 3 웹·외부 연동 예정"></picture></p>

<details>
<summary>7개 영역별 세부 진행표 보기</summary>

| 영역 | 상태 | 현재 범위와 남은 일 |
| --- | :---: | --- |
| **기사 배정** | ✅ main | `agent 1`(인원·근무표), `agent 2`(저장소·선별), `agent 3`(배치·AI 조정) 반영 · 공통 규칙 통합·연결 남음 |
| **메시지 오케스트레이션** | ✅ 일부 구현 | CHA-02 생성·검증과 감사 기록 구현 · 수신자별 분기 및 외부 발송 연동 예정 |
| **차량 기록** | 🚧 개발 중 | 예약별 사진 목록 조회 구현 중 · 업로드·고객 열람 연결 남음 |
| **예약** | 📋 기획 | 일정·차량·연락처·귀국편 입력 및 예약 변경 |
| **귀국편** | 📋 기획 | 운항 API 변동 감지 및 관리자 알림 |
| **영수증·정산** | 📋 기획 | 고객 청구·기사 지출 구분 및 검토 결과 엑셀 내보내기 |
| **웹 화면** | 📋 기획 | 고객·기사 모바일 웹, 관리자 모바일·PC 웹 |

</details>

### 메시지 오케스트레이션

**현재 구현** · 예약 확정 안내문(`CHA-02`)을 생성할 때 입력값과 템플릿을 검증합니다. 이름·연락처·예약번호·메시지 본문을 제외하고 생성 시작과 결과를 로컬 감사 로그에 기록합니다. Langfuse를 활성화하면 같은 실행 ID로 이력을 추적할 수 있습니다.

**추가 개발 및 통합 예정**
- 고객·관리자·기사별로 알림 조건을 구분합니다.
- 관리자가 배정을 승인하고 저장한 뒤 기사에게 알립니다.
- PostgreSQL Outbox에 발송 요청을 기록하고 중복 발송 방지와 실패·재시도를 관리합니다.

> 현재 외부 발송은 연결 전입니다. 안내문 생성 성공만으로 실제 발송이나 수신을 확인할 수 없습니다.

<a id="design"></a>

## 핵심 설계 결정

| 항목 | 설계·구현 원칙 |
| --- | --- |
| **배정 권한** | AI 조정안을 규칙으로 재검증하고 회사 차량을 제안할 때 관리자 승인 요청 |
| **공항 이동** | 방향별 시간표에서 다음 셔틀을 찾고 대기·승차·하차 후 도보 시간을 합산해 연속 배정 판정 |
| **안내문 감사** | 안내문 생성 시작·실패·완료 이력 기록 · 감사 로그에서 이름·연락처·본문 제외 |
| **차량 증빙** | 인수·출고 기록을 예약·담당자에 연결 · 보존·회수 정책 협의 중 |
| **귀국편 대응** | 지연은 배정 재검토, 결항은 고객과 일정 재협의 흐름으로 분리 |
| **코드 경계** | 프런트·도메인 규칙 분리 · 기능 간 흐름은 `workflows` 계층에서 조율 |

> [설계 문서](https://github.com/kimtaeyang88/PRS_project/blob/main/docs/references/architecture.md) · [전날 인원 예측](https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/driver/agent_1/domain/headcount.py) · [후보 선별](https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/driver/agent_2/application/select_service.py) · [조정 규칙](https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/driver/agent_3/domain/ai_adjustment.py) · [이동 시간](https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/driver/agent_3/domain/travel_times.py)

<a id="architecture"></a>

## 구조와 기술 스택

<p align="center"><img src="https://img.shields.io/badge/Python_3.13-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.13"> <img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white" alt="Pydantic"> <img src="https://img.shields.io/badge/LangGraph-155E63?style=flat-square&logo=langgraph&logoColor=white" alt="LangGraph"> <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"> <img src="https://img.shields.io/badge/PostgreSQL-336791?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL"> <img src="https://img.shields.io/badge/uv-6E40C9?style=flat-square&logo=uv&logoColor=white" alt="uv"> <img src="https://img.shields.io/badge/Ruff-4B32C3?style=flat-square&logo=ruff&logoColor=white" alt="Ruff"> <img src="https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest"></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/toolkit-dark.svg"><source media="(prefers-color-scheme: light)" srcset="docs/assets/toolkit-light.svg"><img src="docs/assets/toolkit-light.svg" width="100%" alt="Python · Pydantic · LangGraph · uv · Ruff · pytest · GitHub Actions"></picture></p>

| 기술 | 도입 이유 | 상태 |
| --- | --- | :---: |
| **Python 3.13 · Pydantic** | 시간대(KST)·근무표·예약 경계 검증을 도메인 모델 수준에서 강제 | ✅ main |
| **LangGraph** | 규칙 추천·선택적 AI 조정 및 회사 차량 제안 시 관리자 승인(HITL) | ✅ main |
| **uv · Ruff · pytest** | 잠금 파일 기반 동일 환경 재현과 PR 단계 자동 스타일·회귀 검사 | ✅ main |
| **FastAPI · PostgreSQL** | 비동기 API 계층과 예약·배정·차량 기록 트랜잭션 정합성 확보 | 📦 선언 |
| **Langfuse** | 메시지 생성 감사 로그 연동 및 실행 이력 추적 · 설정 시 활성화 | ✅ main |
| **langchain-openai** | AI 모델 연동을 위한 [의존성](https://github.com/kimtaeyang88/PRS_project/blob/main/backend/pyproject.toml) | 📦 선언 |
| **웹 FSD · 운항 API · 알림톡** | 화면·규칙 분리 설계, 귀국편 변동 감지 및 고객 안내 발송 | 📋 기획 |

```mermaid
flowchart TD
  A["고객 · 기사 · 관리자 웹 (기획)"] --> B["업무 흐름 조율 (설계)"]
  B --> C["driver · 기사 배정 (agent 1~3)"]
  B --> D["message · CHA-02 생성 및 감사 기록"]
  B -.-> E["예약 · 차량 기록 · 정산 (통합 전)"]
```

<details>
<summary>현재 디렉터리 구조</summary>

```text
frontend/               웹 화면 준비
backend/
  features/driver/      공용 규칙 + agent 1(인원) · agent 2(선별) · agent 3(배치)
  features/message/     입력·템플릿 검증, CHA-02 생성과 감사 기록
  wiring/               서비스와 구현체 연결
  tests/features/       기능별 단위·시나리오 테스트
```

기능 간 오케스트레이션용 `workflows/`는 설계 문서 제안이며, 실제 패키지 구성은 통합 시 확정합니다.

</details>

<p align="right"><sub><a href="#home">↑ 맨 위로</a></sub></p>

<a id="start"></a>

## 빠른 실행과 검증

Git, Python 3.13, `uv`만 있으면 외부 API 키 없이 가상 입력으로 바로 검증할 수 있습니다.

```sh
git clone https://github.com/kimtaeyang88/PRS_project.git
cd PRS_project/backend
uv sync --locked
uv run --locked pytest -q tests/features/driver
uv run --locked pytest -q tests/features/message/application
```

| 검사 | 실행 방법 |
| --- | --- |
| **Ruff** | `uv run --locked ruff check .` · `uv run --locked ruff format --check .` |
| **pytest** | 기사 배정(`agent 1~3` 포함)과 안내문 생성 로직을 각각 검증 |
| **Ubuntu CI** | [워크플로 설정](https://github.com/kimtaeyang88/PRS_project/blob/main/.github/workflows/backend-ci.yaml) · [실행 기록](https://github.com/kimtaeyang88/PRS_project/actions) |

<details>
<summary>Windows에서 전체 pytest 실행 시 참고</summary>

`uv run --locked pytest -q` 전체 실행 시 POSIX 파일 잠금·권한을 검증하는 메시지 감사 파일 테스트 20건이 실패합니다([상세 안내](https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/message/README.md)). 위 빠른 실행 명령은 메시지 응용 계층만 검사합니다. Ubuntu에서 메시지 모듈 전체를 확인하려면 `uv run --locked pytest -q tests/features/message`를 실행합니다.

</details>

<a id="team"></a>

## 저장소 현황과 팀 차차

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Alexandros509/smart-planner/refs/heads/readme-stats/repo-stats-dark.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Alexandros509/smart-planner/refs/heads/readme-stats/repo-stats-light.svg"><img src="https://raw.githubusercontent.com/Alexandros509/smart-planner/refs/heads/readme-stats/repo-stats-light.svg" width="100%" alt="PRS_project 전체 병합 PR · 기사 및 메시지 테스트 통과 수 · 기여 계정 · 주요 언어"></picture></p>

### 팀원별 담당 업무

<p align="center">
<a href="https://github.com/yeji-jang"><picture><source media="(min-width: 1270px)" srcset="docs/assets/team/yeji-jang-270.svg"><source media="(min-width: 900px), (min-width: 640px) and (max-width: 767px)" srcset="docs/assets/team/yeji-jang-260.svg"><img src="docs/assets/team/yeji-jang-mobile.svg" alt="yeji-jang · 기사 배정 · Agent 3"></picture></a>
<a href="https://github.com/Sangdon05"><picture><source media="(min-width: 1270px)" srcset="docs/assets/team/Sangdon05-270.svg"><source media="(min-width: 900px), (min-width: 640px) and (max-width: 767px)" srcset="docs/assets/team/Sangdon05-260.svg"><img src="docs/assets/team/Sangdon05-mobile.svg" alt="Sangdon05 · 가능 기사 선별 · Agent 2"></picture></a>
<a href="https://github.com/axfehlerlee"><picture><source media="(min-width: 1270px)" srcset="docs/assets/team/axfehlerlee-270.svg"><source media="(min-width: 900px), (min-width: 640px) and (max-width: 767px)" srcset="docs/assets/team/axfehlerlee-260.svg"><img src="docs/assets/team/axfehlerlee-mobile.svg" alt="axfehlerlee · 메시지 오케스트레이션 · 고객·관리자·기사 알림"></picture></a>
<a href="https://github.com/Alexandros509"><picture><source media="(min-width: 1270px)" srcset="docs/assets/team/Alexandros509-406.svg"><source media="(min-width: 900px), (min-width: 640px) and (max-width: 767px)" srcset="docs/assets/team/Alexandros509-260.svg"><img src="docs/assets/team/Alexandros509-mobile.svg" alt="Alexandros509 · 인원 예측 · 차량 기록 · Agent 1"></picture></a>
<a href="https://github.com/kimtaeyang88"><picture><source media="(min-width: 1270px)" srcset="docs/assets/team/kimtaeyang88-406.svg"><source media="(min-width: 900px), (min-width: 640px) and (max-width: 767px)" srcset="docs/assets/team/kimtaeyang88-528.svg"><img src="docs/assets/team/kimtaeyang88-mobile.svg" alt="kimtaeyang88 · 영수증"></picture></a>
</p>

| 영역 | 주요 산출물 |
| --- | --- |
| **예약** | 변경된 일정과 담당자에게 전달되는 예약 정보 |
| **기사** | 전날 필요 인원, 출근 가능 후보, 배치 추천안 |
| **차량 기록** | 차량별 사진·영상과 담당자, 고객 열람 범위 |
| **영수증·정산** | 지출 증빙, 환급 신청, 검토·정산 결과 |
| **메시지** | 메시지 오케스트레이션 · 고객·관리자·기사 알림 |

최신 `main`에서 `feature/*` 브랜치로 분기해 한 가지 변경을 PR 하나에 담고, 리뷰 승인 후 작성자가 병합합니다. · [최근 커밋](https://github.com/kimtaeyang88/PRS_project/commits/main/) · [기여자](https://github.com/kimtaeyang88/PRS_project/graphs/contributors) · [진행 중인 PR](https://github.com/kimtaeyang88/PRS_project/pulls)

<a id="faq"></a>

## 자주 묻는 질문과 데이터 보호

<details>
<summary>비대면 출고 주차비는 누가 부담하나요?</summary>

고객이 단기주차장 요금을 먼저 결제하고 영수증과 환급 계좌를 제출합니다. 관리자가 청구 내역을 검토하고 정산 자료를 엑셀로 내려받아 시스템 밖에서 송금하도록 기획했습니다.

</details>

<details>
<summary>귀국편이 지연되거나 결항되면 어떻게 처리하나요?</summary>

지연은 출고 시각과 담당 기사를 재검토하고, 결항은 고객과 새 일정을 협의합니다. 운항 API 연동은 기획 단계입니다.

</details>

<details>
<summary>차량 사진과 환급 계좌는 누가 볼 수 있나요?</summary>

고객은 본인 예약의 확인 링크로 차량 사진과 촬영 시각을 확인하고, 환급 계좌는 관리자만 열람하도록 기획했습니다. 접근 권한과 보관·삭제 정책은 구현과 검증이 남아 있습니다.

</details>

<details>
<summary>셔틀 1분 차이가 왜 중요한가요?</summary>

고객을 만날 수 있는 시각이 기준입니다. 예시에서 T1 인도는 09:00에 끝납니다. 여유 시간 10분을 두고 09:13 셔틀에 타면 17분 뒤인 09:30에 T2에서 내립니다. 고객까지 10분을 걸어야 하므로 **09:39 예약은 맡을 수 없고 09:40부터 가능합니다.**

</details>

<details>
<summary>AI가 배정을 자동으로 확정하나요?</summary>

아닙니다. 현재는 배치를 추천합니다. 회사 차량 활용을 제안한 경우에만 관리자 답변을 기다렸다가 처리를 이어갑니다.

</details>

<details>
<summary>서버나 API 키 없이 테스트할 수 있나요?</summary>

저장소 복제와 의존성 설치에는 인터넷 연결이 필요할 수 있습니다. 설치 후 빠른 실행에 소개한 두 테스트는 별도 서버나 API 키 없이 실행할 수 있습니다. 일부 기사 시나리오에는 팀 공유 목데이터가 필요합니다. Agent 3에 외부 AI 모델을 연결할 때는 제공사에 따라 API 키가 필요합니다.

</details>

> 테스트와 리뷰에는 **가상 자료만 사용**합니다. 실명, 차량번호, 계좌, 연락처, 실제 영수증·차량 사진은 넣지 않습니다.

<a id="docs"></a>

## 문서 지도와 출처

<table>
<tbody>
<tr>
<td width="300" align="center"><a href="https://github.com/kimtaeyang88/PRS_project/blob/main/docs/references/architecture.md"><b>01 · 아키텍처 구조</b></a><br><sub>계층 분리와 의존성 방향</sub></td>
<td width="300" align="center"><a href="https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/driver/agent_1/domain/headcount.py"><b>02 · 필요 인원 예측</b></a><br><sub>전날 인원 산출과 근무표 검산</sub></td>
<td width="300" align="center"><a href="https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/driver/agent_2/application/select_service.py"><b>03 · 가능 기사 선별</b></a><br><sub>저장소 조회와 후보 필터링</sub></td>
</tr>
<tr>
<td width="300" align="center"><a href="https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/driver/agent_3/infrastructure/langgraph/graph.py"><b>04 · 배치 추천 그래프</b></a><br><sub>추천 생성과 AI 조정 흐름</sub></td>
<td width="300" align="center"><a href="https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/driver/agent_3/domain/shuttle_timetable.py"><b>05 · 공항 셔틀 시간표</b></a><br><sub>터미널 방향별 출발 시각</sub></td>
<td width="300" align="center"><a href="https://github.com/kimtaeyang88/PRS_project/blob/main/backend/tests/features/driver/agent_3/domain/test_chaining.py"><b>06 · 연속 배정 테스트</b></a><br><sub>이동·환승 1분 경계 사례</sub></td>
</tr>
<tr>
<td width="300" align="center"><a href="https://github.com/kimtaeyang88/PRS_project/blob/main/backend/features/message/README.md"><b>07 · 메시지 모듈</b></a><br><sub>감사 로그와 Langfuse 설정</sub></td>
<td width="300" align="center"><a href="https://github.com/kimtaeyang88/PRS_project/blob/main/docs/references/github_commit_rules.md"><b>08 · 커밋 컨벤션</b></a><br><sub>브랜치와 커밋 작성 규칙</sub></td>
<td width="300" align="center"><a href="https://github.com/kimtaeyang88/PRS_project/blob/main/.github/pull_request_template.md"><b>09 · PR 작성 양식</b></a><br><sub>리뷰 체크리스트와 영향 범위</sub></td>
</tr>
</tbody>
</table>

- 서비스 범위: 팀 「주차장 예약 시스템 기획서」 및 「개발 킥오프」 기반
- 셔틀 시간표: [공항 03번](https://www.airport.kr/ap_ko/990/subview.do) · [공항 04번](https://www.airport.kr/ap_ko/6601/subview.do) 정류장별 출발표 참고 *(운영 전 최신 시각 확인 필요)*
- 공항 안내: [T1](https://www.airport.kr/ap_ko/960/subview.do) · [T2](https://www.airport.kr/ap_ko/961/subview.do) 3층 전면도로는 주차대행 금지 구역이며, 표지 일러스트는 서비스 설명용입니다.
- 표지 참고: Wikimedia Commons Choikwangmo25 인천공항 T2 사진 2종(CC0) 참고 제작

<p align="center"><a href="#home"><img src="docs/assets/signoff.svg" width="100%" alt="차부탁해 · 팀 차차 · 맨 위로"></a></p>