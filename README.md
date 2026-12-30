<a id="home"></a>

<p align="center"><img src="docs/assets/airport-dawn.jpg" width="100%" alt="인천공항 T2 전경과 흰 승용차 옆 인도에서 키를 주고받는 고객과 기사"></p>

<h1 align="center"><img src="docs/assets/mark.svg" width="44" alt=""> 차부탁해</h1>

<p align="center"><b>인천공항 주차대행 예약 시스템</b>　·　차차 팀</p>

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/tagline.svg"><img src="docs/assets/slogan.svg" width="665" alt="떠날 때는 가볍게, 돌아올 때는 제시간에."></picture></p>

<p align="center"><img src="docs/assets/roles.svg" width="525" alt="고객과 기사 모바일 웹, 관리자 모바일 및 PC 웹"><br><img src="docs/assets/build.svg" width="525" alt="Python 3.13 · 백엔드 개발 중 · GitHub Actions"></p>

<p align="center"><code>예약</code>　<code>배정</code>　<code>차량 기록</code>　<code>귀국편</code>　<code>출고</code>　<code>환급</code></p>

| 개발 단계 | 화면 기획 | 업무 분담 | 백엔드 | 자동 검사 |
| :---: | :---: | :---: | :---: | :---: |
| 개발 중 | 세 역할 | 다섯 영역 | Python 3.13 | [CI 기록](https://github.com/kimtaeyang88/PRS_project/actions) |

<p align="center"><a href="#scope"><img src="docs/assets/go-flow.svg" width="155" alt="서비스 흐름"></a> <a href="#status"><img src="docs/assets/go-status.svg" width="155" alt="개발 현황"></a> <a href="#start"><img src="docs/assets/go-start.svg" width="155" alt="빠른 실행"></a></p>

고객이 출국하며 맡긴 차를 귀국 일정에 맞춰 돌려주는 서비스입니다. 고객과 기사, 관리자가 같은 예약을 보며 차량 상태와 인도 시각을 확인하고 필요한 경우 주차비 환급까지 처리하도록 설계합니다.

<p align="center"><b>예약·확정　→　기사 배정　→　인수·촬영　→　귀국편 확인　→　차량 인도　→　필요 시 환급</b></p>

> [!IMPORTANT]
> 현재 기본 브랜치에서 기사 배정 규칙(agent 1~3)과 예약 안내문 생성을 테스트할 수 있습니다. 세 역할의 웹 화면은 가상 예약을 사용한 기획 시안입니다. 실제 고객 발송, 자동 배정 확정, 운영 배포는 연결 전입니다.

<p align="center"><img src="docs/assets/service-preview-3roles.svg" width="100%" alt="지연된 귀국편 한 건에 대한 고객의 주차비 청구, 기사의 위치 기록, 관리자의 환급 검토"></p>

<p align="center"><sub>가상 예약 024 · T1 B구역에서 고객이 낸 주차비 6,000원을 확인하는 예시</sub></p>

<p align="center"><a href="#scope">서비스 흐름과 개발 현황</a> · <a href="#show">역할별 화면과 기능</a> · <a href="#design">여섯 가지 설계 결정</a> · <a href="#architecture">구조와 기술 스택</a> · <a href="#start">빠른 실행과 검증</a> · <a href="#team">팀과 저장소</a> · <a href="#faq">자주 묻는 질문과 데이터 보호</a> · <a href="#docs">문서 지도와 출처</a></p>

<a id="scope"></a>

## 서비스 흐름과 개발 현황

귀국편이 늦어지면 고객과 다시 만날 수 있는지부터 확인합니다. 직접 만날 수 있다면 기사가 차와 키를 건넵니다. 비대면으로 전환하면 단기주차장 위치를 안내하고 고객이 먼저 낸 요금을 환급합니다.

| 업무 | 수작업에서 확인할 일 | 차부탁해의 개선 방향 |
| --- | --- | --- |
| 예약 변경 | 연락받은 일정을 목록과 대조 | 예약에 편명과 도착 예정 시각을 함께 기록 |
| 기사 배정 | 담당자가 근무표와 예약 시간을 비교 | 이동 가능한 후보와 미배정 사유를 제시 |
| 차량 증빙 | 단체 대화방에서 사진을 찾아 전달 | 예약별로 인수 기록과 고객 공유 범위를 관리 |
| 귀국과 정산 | 운항 변동과 영수증을 각각 확인 | 변경된 인도 방식과 환급 내역을 한 예약에서 조회 |

**운영 원칙**　입고와 출고 담당자를 구분합니다. 고객 차량에는 기사 한 명만 탑승합니다. 최종 배정은 관리자가 결정합니다. 사진과 계좌는 업무에 필요한 범위에서만 열람하도록 설계합니다.

<a id="status"></a>

### 일곱 영역의 진행 상황

2026년 12월 30일 기준입니다. 구현 표시는 해당 행에 적힌 범위에 한정합니다.

| 영역 | 상태 | 현재 범위와 남은 일 |
| --- | --- | --- |
| 예약 | 📋 기획 | 고객이 일정·차량·연락처·귀국편을 입력하고 예약을 변경합니다. |
| 기사 배정 | ✅ main 구현 | 전날 인원 예측·근무표 검산(agent 1), 저장소·후보 선별(agent 2), 배치 추천·AI 조정 그래프(agent 3)가 반영됐습니다. 공통 이동 규칙 통합과 세 단계 워크플로 연결이 남아 있습니다. |
| 차량 기록 | 🚧 별도 개발 | 예약별 사진 목록 조회를 개발 중입니다. 촬영·업로드·고객 열람을 연결해야 합니다. |
| 고객 안내 | ✅ main 구현 | 확정 문구를 생성하고 결과를 기록합니다. 발송과 수신 확인은 남아 있습니다. |
| 귀국편 | 📋 기획 | 운항 API로 변경을 감지해 관리자에게 알립니다. |
| 영수증·정산 | 📋 기획 | 고객 청구와 기사 지출을 구분하고 검토 결과를 엑셀로 내보냅니다. |
| 웹 화면 | 📋 기획 | 고객과 기사용 모바일 웹, 관리자용 모바일·PC 웹을 준비합니다. |

<a id="show"></a>

## 역할별 화면과 기능

<table>
<tr><td width="42%"><b>고객 · 모바일 웹</b><br><sub>기획 시안</sub><br><br>일정과 귀국편을 등록한 고객은 예약을 변경하고 인수 때 촬영한 사진을 확인합니다. 비대면 출고라면 주차 위치를 확인한 뒤 영수증과 환급 계좌를 제출합니다.</td><td width="58%"><img src="docs/assets/showcase-customer.svg" width="100%" alt="고객 · 모바일 웹 예시"></td></tr>
<tr><td width="42%"><b>관리자 · 모바일과 PC</b><br><sub>기획 시안</sub><br><br>예약과 입출고 목록에서 담당 기사를 지정합니다. 귀국편이 늦어지면 인도 시각을 조정하고 환급 신청을 검토한 뒤 정산 목록을 내보냅니다.</td><td width="58%"><img src="docs/assets/showcase-admin.svg" width="100%" alt="관리자 · 모바일과 PC 예시"></td></tr>
<tr><td width="42%"><b>기사 · 모바일 웹</b><br><sub>기획 시안</sub><br><br>배정된 차량을 확인하고 인수 당시 상태를 기록합니다. 출고 때는 주차 위치와 필요한 영수증을 올리고 완료 사실을 남깁니다.</td><td width="58%"><img src="docs/assets/showcase-driver.svg" width="100%" alt="기사 · 모바일 웹 예시"></td></tr>
<tr><td width="42%"><b>기사 배정과 확정 안내</b><br><sub>main 구현 · 판정 예시</sub><br><br>T1에서 09:00에 인도한 뒤 10분을 두고 09:13 셔틀에 타면 09:30에 T2에 도착합니다. 10분을 더 걸으면 09:40부터 입고가 가능합니다. 별도로 예약 저장과 결제가 확인되면 CHA-02 안내문을 생성합니다.</td><td width="58%"><img src="docs/assets/showcase-engine.svg" width="100%" alt="기사 배정과 확정 안내 예시"></td></tr>
</table>

<a id="design"></a>

## 여섯 가지 설계 결정

| 판단 지점 | 설계와 구현 범위 |
| --- | --- |
| 배정 권한 | AI가 조정할 수 있는 업무를 제한하고 배치 규칙을 다시 검사합니다. 관리자 승인과 확정 저장은 별도 단계입니다. |
| 공항 이동 | 터미널 방향별 출발표와 승차 시간, 도보를 합쳐 다음 예약을 맡을 수 있는지 판단합니다. |
| 안내문 기록 | 저장·결제 여부를 검사하고 생성 이력을 남깁니다. 감사 필드에서 이름·연락처·메시지 본문을 제외합니다. |
| 차량 증빙 | 인수와 출고 기록을 예약과 담당자에 연결하는 설계입니다. 자료 보존 기간과 회수 정책은 협의 중입니다. |
| 귀국편 변경 | 도착 예정 시각과 운항 정보를 비교합니다. 지연은 배정 재검토, 결항은 고객과 새 일정 협의로 이어지도록 기획했습니다. |
| 코드 경계 | 웹 화면과 업무 규칙을 분리하고, 여러 기능을 잇는 흐름은 workflows에서 조율하는 설계입니다. |

> [설계 문서](docs/references/architecture.md) · [전날 인원 예측](backend/features/driver/agent_1/domain/headcount.py) · [후보 선별](backend/features/driver/agent_2/application/select_service.py) · [조정 규칙](backend/features/driver/agent_3/domain/ai_adjustment.py) · [이동 시간](backend/features/driver/agent_3/domain/travel_times.py)

<a id="architecture"></a>

## 구조와 기술 스택

![Python, Pydantic, uv, Ruff, pytest, GitHub Actions의 역할](docs/assets/toolkit.svg)

| 구분 | 기술 | 적용 범위 |
| --- | --- | --- |
| 코드와 검사 | Python 3.13 · Pydantic · LangGraph · uv · Ruff · pytest | 업무 규칙과 입력 검증, 에이전트 그래프(agent 2·3), 의존성 고정, 자동 검사 |
| 선언된 의존성 | FastAPI · langchain-openai · SQLAlchemy · PostgreSQL 드라이버 · Langfuse | [패키지 목록](backend/pyproject.toml)에 포함됩니다. 운영 API·DB·외부 모델 연결은 별도로 확인해야 합니다. |
| 설계·후보 | 웹 화면 FSD · 백엔드 DDD · React 후보 | 화면 구성과 업무 규칙을 분리합니다. 프런트엔드 기술 선정은 미확정입니다. |
| 연동 계획 | 공항 운항 정보 API · 카카오 알림톡 | 귀국편 변동 확인과 고객 안내 |

```mermaid
flowchart TD
  A["고객 · 기사 · 관리자 웹 (기획)"] --> B["업무 흐름 조율 (설계)"]
  B --> C["driver · 기사 배정 규칙"]
  B --> D["message · 안내문 생성"]
  B -.-> E["예약 · 차량 기록 · 정산 (통합 전)"]
```

<details>
<summary>현재 디렉터리와 연결 설계</summary>

```text
frontend/               웹 화면 준비
backend/
  features/driver/      공용 규칙과 agent 1(인원) · agent 2(선별) · agent 3(배치)
  features/message/     예약 검증과 안내문 생성
  wiring/               서비스와 구현체 연결
  tests/features/       기능별 테스트
```

여러 업무를 조율할 `workflows/`는 구조 문서의 제안입니다. 팀의 업무 분담과 실제 패키지 수는 다를 수 있습니다.

</details>

<a id="start"></a>

## 빠른 실행과 검증

Git, Python 3.13과 uv를 준비합니다. 가상 입력으로 기사 배정과 안내문 생성을 확인합니다.

```sh
git clone https://github.com/kimtaeyang88/PRS_project.git
cd PRS_project/backend
uv sync --locked
uv run --locked pytest -q tests/features/driver
uv run --locked pytest -q tests/features/message/application
```

| 검사 | 확인 방법 |
| --- | --- |
| Ruff | `uv run --locked ruff check .` 및 `uv run --locked ruff format --check .` |
| pytest | 위 두 명령으로 기사 배정(agent 1~3 포함)과 안내문 생성을 각각 확인합니다. |
| Ubuntu CI | [자동 검사 설정](.github/workflows/backend-ci.yaml)과 [실행 결과](https://github.com/kimtaeyang88/PRS_project/actions)를 확인합니다. |

<details>
<summary>Windows에서 전체 테스트를 실행한다면</summary>

`uv run --locked pytest -q`로 전체를 실행했을 때 메시지 감사 파일 테스트 20건이 실패했습니다. [파일 잠금과 권한 처리](backend/features/message/README.md)를 확인하세요. 위 두 부분 검사는 감사 파일 테스트를 포함하지 않습니다.

</details>

<a id="team"></a>

## 팀과 저장소

[![백엔드 CI](https://github.com/kimtaeyang88/PRS_project/actions/workflows/backend-ci.yaml/badge.svg)](https://github.com/kimtaeyang88/PRS_project/actions/workflows/backend-ci.yaml) · [최근 커밋](https://github.com/kimtaeyang88/PRS_project/commits/main/) · [기여자](https://github.com/kimtaeyang88/PRS_project/graphs/contributors) · [진행 중인 작업](https://github.com/kimtaeyang88/PRS_project/pulls)

차차 팀의 업무를 다섯 영역으로 정리했습니다. 귀국편 변경과 웹 화면은 여러 영역이 함께 다룹니다.

| 영역 | 함께 확인할 결과 |
| --- | --- |
| 예약 | 변경된 일정과 담당자에게 전달되는 예약 정보 |
| 기사 | 필요한 인원과 실제로 배치 가능한 기사 |
| 차량 기록 | 차량별 사진과 담당자, 고객 열람 범위 |
| 영수증·정산 | 지출 증빙과 환급 신청, 검토 결과 |
| 메시지 | 발송할 내용과 생성·발송·수신 상태의 구분 |

최신 `main`에서 `feature/*` 브랜치를 만들고 한 가지 변경을 PR 하나에 담습니다. 재현 순서와 영향 범위를 남기고 리뷰 승인 후 작성자가 병합합니다.

<a id="faq"></a>

## 자주 묻는 질문과 데이터 보호

<details>
<summary>비대면 출고 비용은 누가 내나요?</summary>

고객이 단기주차장 요금을 먼저 내고 영수증과 환급 계좌를 제출합니다. 관리자가 검토하고 시스템 밖에서 송금하는 계획입니다.

</details>

<details>
<summary>귀국편이 지연되거나 결항되면요?</summary>

관리자가 출고 일정과 담당 기사를 다시 확인합니다. 결항되면 고객과 일정을 새로 정합니다. 운항 정보 연동은 기획 단계입니다.

</details>

<details>
<summary>사진과 계좌는 누가 볼 수 있나요?</summary>

고객은 본인 자료, 기사는 담당 업무에 필요한 자료, 정산 담당자는 환급 정보만 확인하도록 설계합니다. 권한과 삭제 정책은 운영 전 검증해야 합니다.

</details>

<details>
<summary>셔틀 1분 차이가 중요한 이유는 무엇인가요?</summary>

셔틀에서 내려 고객을 만나는 시각이 기준입니다. 09:40에 도착 가능한 기사는 09:39 대면 예약을 맡을 수 없습니다.

</details>

<details>
<summary>AI가 배정을 확정하나요?</summary>

규칙을 통과한 추천안을 관리자가 검토하는 방식입니다. 배정이 어려운 예약은 담당자가 확인할 수 있도록 남깁니다.

</details>

<details>
<summary>서버나 AI 키 없이 테스트할 수 있나요?</summary>

빠른 실행에 있는 두 테스트는 가상 예약과 로컬 규칙, 테스트용 대체 모델만 사용합니다. 실제 발송이나 외부 API·AI 키를 호출하지 않습니다.

</details>

테스트와 리뷰에는 가상 자료를 사용합니다. 실명, 차량번호, 계좌, 연락처, 실제 영수증과 고객 차량 사진을 공유 문서나 테스트 입력에 넣지 않습니다.

<a id="docs"></a>

## 문서 지도와 출처

<table>
<tr><td width="33%" align="center"><br><a href="docs/references/architecture.md"><b>01　구조</b></a><br><sub>계층과 의존 방향</sub><br><br></td><td width="33%" align="center"><br><a href="backend/features/driver/agent_1/domain/headcount.py"><b>02　인원</b></a><br><sub>전날 인원·근무표</sub><br><br></td><td width="33%" align="center"><br><a href="backend/features/driver/agent_2/application/select_service.py"><b>03　선별</b></a><br><sub>저장소·후보 선별</sub><br><br></td></tr>
<tr><td width="33%" align="center"><br><a href="backend/features/driver/agent_3/infrastructure/langgraph/graph.py"><b>04　배치</b></a><br><sub>배치 추천·AI 조정</sub><br><br></td><td width="33%" align="center"><br><a href="backend/features/driver/agent_3/domain/shuttle_timetable.py"><b>05　셔틀</b></a><br><sub>방향별 출발표</sub><br><br></td><td width="33%" align="center"><br><a href="backend/tests/features/driver/agent_3/domain/test_chaining.py"><b>06　연결</b></a><br><sub>경계 사례</sub><br><br></td></tr>
<tr><td width="33%" align="center"><br><a href="backend/features/message/README.md"><b>07　메시지</b></a><br><sub>감사와 재시도</sub><br><br></td><td width="33%" align="center"><br><a href="docs/references/github_commit_rules.md"><b>08　기여</b></a><br><sub>커밋 규칙</sub><br><br></td><td width="33%" align="center"><br><a href=".github/pull_request_template.md"><b>09　리뷰</b></a><br><sub>PR 작성 양식</sub><br><br></td></tr>
</table>

- 서비스 범위는 팀의 「주차장 예약 시스템 기획서」와 「주차장 예약 시스템 개발 킥오프」를 참고했습니다.
- [공항 03번](https://www.airport.kr/ap_ko/990/subview.do)과 [공항 04번](https://www.airport.kr/ap_ko/6601/subview.do)의 정류장별 출발표를 참고합니다. 운영 전 최신 시각을 확인하세요.
- [T1](https://www.airport.kr/ap_ko/960/subview.do)과 [T2](https://www.airport.kr/ap_ko/961/subview.do) 공식 안내에 따르면 3층 전면도로에서는 주차대행이 금지됩니다. 표지는 서비스 설명용이며 실제 인계 장소나 공항과의 제휴를 뜻하지 않습니다.
- 표지는 Wikimedia Commons에 공개된 Choikwangmo25의 인천공항 T2 전경과 보행로 사진 두 장(CC0)을 참고해 그렸습니다. 저장소 소스 코드의 별도 이용 허락은 확인되지 않았습니다.

<p align="center"><a href="#home"><img src="docs/assets/signoff.svg" width="100%" alt="차부탁해 · 팀 차차 · 맨 위로"></a></p>