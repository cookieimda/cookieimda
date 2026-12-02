<!-- cookieimda/cookieimda 프로필 README -->
<!-- 구성: 소개 그래픽 → 소개 → 기술 그림 → 대표 작업(통해) → 작업 기록(프로젝트 카드 + 토글, 최신이 위) → 그 밖의 작업 → 학력 -->
<!-- 카드와 기술 그림은 tools/gen_cards.py로 만든 SVG. 새 작업은 카드 한 장과 <details> 하나를 '작업 기록' 맨 위에 추가. 상세는 한 일 / 검증한 것 / 결과 세 묶음으로 씀 -->
<!-- 원칙: 이모지 금지 · 강조색 1개 · 그라데이션 0(브랜드 아이콘 이미지는 예외) · 커밋·PR 수는 적지 않음 · 표와 배지는 쓰지 않고 목록과 글자 링크로 -->

<img src="assets/hero.svg" alt="cookieimda · 화면을 그리는 데서 끝내지 않고, 업무 흐름과 검증 기준까지 설계합니다 · 흐름 설계, 제약 명시, 검수" width="100%">

복잡한 업무 요구사항을 구조화해 화면 설계와 웹 프로토타입으로 구체화합니다. 3D 그래픽에서 출발해 데이터 분석과 AI 활용 역량을 쌓았고, 화면을 그리는 데 그치지 않고 업무 흐름과 검증 기준까지 설계하는 방향으로 넓혀 왔습니다.

[통해 App Store](https://apps.apple.com/kr/app/id6832434690) · [ST-ROOKIE 라이브 데모](https://steel-rookie-dx-onboarding.onrender.com) · [전체 저장소 보기](https://github.com/cookieimda?tab=repositories)

<sub>정규 재직 경력은 없으며, 아래는 정부 지원·교육 연계 프로젝트와 개인 프로젝트입니다. 웹 프로토타입 구현에는 Claude 등 AI 코딩 도구를 활용했습니다.</sub>

<img src="assets/skills.svg" alt="기술. 기획·디자인: 서비스 기획, UI/UX 디자인, 디자인 시스템, 3ds Max, Maya, Blender. AI & LLM: Claude, Gemini API, Local Ollama, RAG, 루브릭 기반 LLM 평가. Frontend·App: JavaScript, TypeScript, Three.js, HTML5/CSS3, Capacitor. Backend & DB: Node.js, Python, FastAPI, PostgreSQL, SQLite. Game/Simulation: Unreal Engine 5. Data & Visualization: SQL, pandas, statsmodels, Tableau, GA4, Chart.js" width="100%">

<br>

## 대표 작업 · 통해

<img src="assets/tonghae-brand.svg" alt="파란 말풍선과 민트 말풍선이 차례로 들어와 포개어지고, 겹친 자리가 밝게 빛나는 통해 브랜드 아이콘. 겹친 자리가 가장 밝습니다" width="100%">

**'통해' 브랜드 아이콘** · 서로 다른 언어를 뜻하는 두 말풍선이 포개어지는 자리가 곧 '말이 통하는 순간'입니다. 두 색이 만나는 가운데가 가장 밝은 것처럼, 말이 통한다고 어느 한쪽이 흐려지는 것이 아니라 둘 사이에 안도감과 다음 대화가 생긴다는 뜻을 담았습니다. 아이콘·앱 화면·홍보물 디자인을 전담으로 맡아 진행했습니다.

<br>

<div align="center">
<img src="assets/tonghae-demo.gif" alt="언어 선택, 첫 실행 안내, 동의, 홈, 실시간 통역 화면으로 이어지는 통해 앱 베트남어 화면 녹화" width="264"><br>
<sub>언어 선택 → 첫 실행 안내 → 동의 → 홈 → 실시간 통역 (베트남어 화면, 개발 빌드 녹화)</sub>
</div>
<br>

<img src="assets/tonghae-flow.svg" alt="본인은 상황별 조사 문서와 사례를 가져와 브랜드와 앱 화면 디자인, 상황 데이터, DB 설계를 만들었고, 팀 대표는 공식 문서를 가져와 근거 검색과 대화 엔진, 서버를 만들어 앱의 준비·말하기·현장 화면으로 이어지는 흐름" width="100%">

<sub>역할과 산출물 흐름 (보라: 본인 / 회색: 팀 대표)</sub>

<br>

<a href="https://apps.apple.com/kr/app/id6832434690"><img src="assets/card-tonghae.svg" alt="통해: 이주노동자·유학생 대화 준비·현장 통역 앱. 2인 팀 · UI/UX·디자인·빌드 · 2026.10 – 진행 중. 설계한 화면 흐름 17, 실기기로 테스트한 화면 22, 발견한 문제 중 고친 것 8 / 9. 한 일: 규칙 카드가 먼저, AI 응답은 그다음. 검증: Galaxy A23·S25 실기기 테스트. 결과: iOS App Store 정식 출시." width="100%"></a>

<details>
<summary>통해 자세히 보기</summary>

<br>

일터·병원·출입국·은행 등에서 대화를 준비하고 현장에서 통역을 돕는 다국어 앱입니다. 과기정통부·NIA '모두의 AI 실험실' 지원 프로젝트입니다.

- **본인**: 전체 화면 UI/UX 흐름 설계, 디자인 시스템, 브랜드·홍보물 디자인, 데이터·약관 구조, 실기기 QA, 스토어 빌드
- **팀 대표**: 기획, 백엔드, AI 연동

**한 일**

- 긴급도 순 상황 배치 및 AI 응답 대기 중 규칙 엔진 카드 선노출 등 **17**개 화면 흐름 설계
- 글자 크기 **8**단계·터치 영역 **44px** 기준 디자인 시스템 정리 및 **9**개 화면 재설계
- 비저장 처리방침 기준 PostgreSQL 스키마·마이그레이션 초안 구성 (AI 코딩 도구 활용)
- 앱 내 약관·개인정보 동의(만 14세 이상·국외 이전·재동의) 및 6개국어 법률 문서 보기 설계
- iOS·Android 빌드·버전 관리, 크메르어 검수 시트 **588**줄 및 반영 도구 제작

**검증한 것**

- Galaxy A23·S25 실기기로 **22**개 화면 테스트, 터치 24회 × 3회 반복 반응 측정
- 변경마다 전후 화면을 Pull Request에 첨부하고 작업 로그·할 일 매일 갱신
- 실제 제공 범위와 다른 무료 통역 안내 문구 식별 및 삭제

**결과**

- 실기기 발견 이슈 **9**건 중 **8**건 수정, 안드로이드 음성 인식 끝 문장 누락 수정
- iOS App Store 정식 출시 · Android 비공개 테스트 중

[App Store에서 보기](https://apps.apple.com/kr/app/id6832434690) · 저장소 비공개

</details>
<br>

## 작업 기록

최신 작업이 위에 있습니다. 카드 아래 "자세히 보기"를 누르면 화면과 내용이 펼쳐집니다.

<br>

<a href="https://github.com/steel-rookie/steel-mind"><img src="assets/card-steel-mind.svg" alt="STEEL MIND: 제철소 돌발상황 대처 진단 시뮬레이션. 해커톤 4인 팀 · 2026.11. 열연 돌발 사건 12, 핵심 대처 역량 5, 분기 경로 729. 한 일: LLM 연동과 결과 화면 구현. 검증: 기준 대화로 AI 대사 검수. 결과: 응답 실패 시 대체 대사로 동작." width="100%"></a>

<details>
<summary>STEEL MIND 자세히 보기</summary>

<br>

<img src="assets/steel-mind.jpg" alt="조압연기 바 쏠림 사건을 두고 네 동료가 서로 다른 조치를 제안하는 회의 화면" width="100%">

<sub>열간압연 라인의 조압연기 바 쏠림을 두고 네 동료가 서로 다른 조치를 제안하는 회의 화면</sub>

<br>

작업자가 열연 라인 현장을 돌며 돌발상황을 해결하면, 정량 평가는 규칙 엔진이 하고 AI는 취약한 역량을 분석해 다음 시나리오를 냅니다. (POSCO K-뉴딜 내부 해커톤 · 팀 '철든신입')

**한 일**

- 사건별 선택지와 결과 진단을 생성하는 LLM 연동
- 결과 화면 재훈련 전후(BEFORE / AFTER) 비교 막대, 공정 지도(M키), 타이틀 화면 아트 구현

**검증한 것**

- AI가 만든 Agent 대사를 검수할 기준 기본 대화 정리 (AI 응답 실패 시 대체 대사로 사용)
- LLM 응답 형식 검사

**결과**

- 열연 돌발 사건 **12**종 · 핵심 대처 역량 **5**가지 · 분기 경로 **729**개

<sub>Unity 6 · C# · Gemini API · [팀 원본 저장소](https://github.com/steel-rookie/steel-mind)</sub>

</details>
<br>

<img src="assets/card-signal.svg" alt="SIGNAL: 현장 기록 AI 요약 검증기. 해커톤 개인 작업 · 2026.11. 실제 AI 출력 교차 채점 30, DB 시험 40, 탐지: 없는 완료·수치 오류·누락 3. 한 일: 요약을 원본과 한 줄씩 대조. 검증: 30회 교차 채점. 결과: 검증 통과 기록만 답에 사용." width="100%">

<details>
<summary>SIGNAL 자세히 보기</summary>

<br>

**한 일**

- 현장 인계 기록의 AI 요약본을 원본과 한 줄씩 대조해 할루시네이션(없는 완료·수치 오류·누락) 탐지
- 검증을 통과한 기록만 이어서 다단계 질문에도 지어내지 않고 답하도록 구성

**검증한 것**

- 실제 AI 출력 **30**회 교차 채점, DB 시험 **40**개

**결과**

- 로컬 Ollama 미작동 시 규칙 기반 대체 동작

<sub>POSCO K-뉴딜 해커톤 · 저장소 비공개</sub>

</details>
<br>

<img src="assets/card-eda-studio.svg" alt="EDA Studio v02: 로컬 데이터 분석·문서 도구. 개인 작업 · 2026.10 –. 한 창에서 오가는 작업공간 3, 외부 네트워크 없이 완결 로컬, 수치 대조 검증 스크립트 자동. 한 일: 분석·문서 요약·파이프라인 통합. 검증: pandas·statsmodels와 수치 대조. 결과: 분석부터 발표 덱까지 로컬 완결." width="100%">

<details>
<summary>EDA Studio v02 자세히 보기</summary>

<br>

**한 일**

- 분석(EDA Studio), 문서 요약(Doc Brief), 파이프라인(CSV → 진단 → 모델 → 슬라이드) 세 작업공간 통합

**검증한 것**

- 앱 산출 수치를 pandas·statsmodels 연산 결과와 대조하는 자동 검증 스크립트

**결과**

- 외부 네트워크 없이 로컬 PC에서 분석부터 발표 덱 생성까지 완결

<sub>저장소 비공개</sub>

</details>
<br>

<a href="https://steel-rookie-dx-onboarding.onrender.com"><img src="assets/card-st-rookie.svg" alt="ST-ROOKIE: 제철소 신입사원 온보딩 3D 학습 서비스. 5인 팀 조장 · 2026.09 – 10. 공정 인과 모델 변수 20, 변수 사이 연결 관계 17, 다시 만든 3D 공정 모델 4. 한 일: What-if 공정 실습 기획·구현. 검증: 범위 이탈 경고, 추정 계수 명시. 결과: 라이브 데모 공개." width="100%"></a>

<details>
<summary>ST-ROOKIE 자세히 보기</summary>

<br>

<img src="assets/st-rookie-demo.gif" alt="시작 화면에서 시연 계정으로 로그인한 뒤 제선·제강·연주·열간압연 4개 공정이 차례로 올라오는 3D 공정 지도" width="100%">

<sub>시작 화면 → 시연 계정 로그인 → 제선·제강·연주·열간압연 4개 공정이 차례로 올라오는 3D 공정 지도 (라이브 데모 실제 녹화)</sub>

<br>

제철소 신입사원이 주요 생산 공정과 설비 간 관계를 익히도록 3D 시각화, 공정 조건 변경 실습, 학습 기록을 결합한 교육용 웹 서비스입니다. (POSCO K-뉴딜 아카데미 팀 프로젝트)

**한 일**

- What-if 공정 실습: 원료 배합·코크스·송풍 온도 등 조건 변경에 따른 용선 온도·슬래그·연료비·CO₂ 지표 변화 확인
- 공정 인과 모델: 변수 **20**개·연결 관계 **17**개로 공정 간 시간 지연을 반영한 교육용 계산 모델
- 학습 기록: 학습 이력, 디지털 사원증, 인쇄용 학습자 보고서, 관리자 대시보드 운영 통계 화면
- 3D 공정 화면: 제선·제강·연주·열연 모델 **4**종을 설비 ID 기준으로 재제작
- 협업 관리: 파일 소유권 규칙과 작업 기록 정리, Pull Request 병합

**검증한 것**

- 기준 범위 이탈 시 경고 표시 및 교육용 추정 계수임을 화면에 명시
- FPS·드로우 콜 측정 기반 자동 품질 조정, GPU 그림자 베이크 및 팀 공동 테스트

**결과**

- 라이브 데모 공개 (시연 계정 trainee01, LLM 튜터 응답은 비활성)
- 역할 경계: LLM 튜터·평가자, 초기 3D 공정 화면, 관리자 대시보드 전체 구성은 다른 팀원 담당

<br>

<div align="center">
<img src="assets/st-rookie.jpg" alt="고로 조업 조건을 바꾸면 전광판과 용선 온도 다이얼이 함께 반응하는 3D 공정 화면" width="48%">
<img src="assets/st-rookie-learn.jpg" alt="카드형 학습 메뉴와 튜터 캐릭터 포석호가 안내하는 학습 화면" width="48%"><br>
<sub>왼쪽: 고로 조건 변경에 반응하는 3D 공정 화면 · 오른쪽: 카드형 학습 메뉴와 튜터 캐릭터 포석호</sub>
</div>
<br>

<sub>TypeScript · Three.js · Gemini API · [라이브 데모](https://steel-rookie-dx-onboarding.onrender.com) · [저장소](https://github.com/cookieimda/steel-rookie-dx-onboarding)</sub>

</details>
<br>

<img src="assets/card-simulator.svg" alt="생산착수·자재발주 시뮬레이터: 조선기자재 생산 일정과 자재발주를 잇는 프로토타입. 개인 작업 · 2026.09. 납기일 기준 역산 D-60, 연결한 자료: 계약·BOM·발주입고 3, 맞춘 명암비 기준 4.5:1. 한 일: 생산 일정과 자재발주 기준 연결. 검증: 검산 항목, 예외는 따로 분류. 결과: 프로토타입 단계, 현업 검증 전." width="100%">

<details>
<summary>생산착수·자재발주 시뮬레이터 자세히 보기</summary>

<br>

여러 프로젝트의 생산 일정과 자재발주 현황을 엑셀로 관리할 때 생기는 정보 누락을 분석하고, 계산 규칙과 데이터 관계를 화면으로 옮긴 웹 프로토타입입니다.

**한 일**

- 문제 재정의: 실제 업무 자료 검토와 담당자 설명을 거쳐 생산 일정과 자재발주를 잇는 기준이 먼저임을 확인
- 데이터 연결: 계약 CSV, BOM, 발주·입고 자료를 프로젝트 코드와 자재코드 기준으로 연결
- 생산 일정 계산: 납기일 기준 D-60 역산, 제품군별 생산능력·자재 입고 상태 반영 착수 가능 수량 산출

**검증한 것**

- 입력 수량·화면 집계 비교 검산 항목, 자동 판정 불가 항목 분리 분류
- 명암비 실측을 통해 WCAG 기준(4.5:1) 미달 요소(3.26:1 등) 수정

**결과**

- 실제 업무 자료의 데이터 관계와 계산 규칙을 프로토타입으로 구체화 (현업 도입 및 운영 효과 검증 전)

<sub>HTML · JavaScript · SheetJS · 저장소 비공개</sub>

</details>
<br>

<img src="assets/card-flood-it.svg" alt="Flood-It! GA4 분석: 게임 내 사용자 행동과 광고 전환 구조 분석. 개인 작업 · 2026.04. 광고 시청 기회 1,606, 전환 10, 전환율 0.62%. 한 일: 스텝 소진 시점을 핵심 지표로. 검증: GA4 이벤트로 전환 구조 분석. 결과: 버튼 미노출 문제 식별." width="100%">

<details>
<summary>Flood-It! GA4 분석 자세히 보기</summary>

<br>

**한 일**

- GA4 데이터로 게임 내 사용자 행동과 광고 전환 구조 분석
- 레벨 완료 횟수 대신 광고 시청 기회가 생기는 스텝 소진 도달 시점을 핵심 지표로 설정

**결과**

- 광고 기회 **1,606**건 중 전환 **10**건(0.62%) 확인
- 광고 시청 후 추가 스텝 획득 버튼이 화면에 노출되지 않는 문제 식별

</details>
<br>

## 그 밖의 작업

- **PawSafe Trails** · 지표면 온도를 예측해 반려견 산책용으로 더 시원한 경로를 비교하는 지도 (React · TypeScript · Supabase) · 2026.09
- **Desk Home** · 바탕화면 아이콘을 스마트폰 홈 화면처럼 카테고리 상자로 정리하는 Windows 앱 (Electron) · 2026
- **[고객 세그먼트 분석](https://github.com/cookieimda/SQL_customersegments)** · SQL로 고객을 세분화하고 결과를 보고서로 정리 · 2026.03
- **[여행 데이터 EDA](https://github.com/cookieimda/26_02_05)** · Jupyter로 진행한 여행 데이터 탐색 분석 실습 · 2026.02

<br>

## 학력

세종사이버대학교 게임엔터테인먼트 · 2017.03 – 2019.02 졸업
