# 프로필 README용 SVG 카드 생성기. 저장소 맨 위 폴더에서 실행: python tools/gen_cards.py (assets/ 에 씀)
import io,html
BG,PANEL,LINE,ACC,FG,MUT="#17123A","#221B52","#3A3273","#8B7BFF","#FFFFFF","#B9B3E0"
FONT="'Pretendard','Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic','Segoe UI',system-ui,sans-serif"
MONO="ui-monospace,'SF Mono','Cascadia Mono','Consolas',monospace"
def e(s): return html.escape(s,quote=True)
def tw(s,size):  # 대략적인 글자 폭 (넘침 검사는 브라우저에서 따로 함)
    w=0
    for ch in s:
        if ord(ch)>0x2E80: w+=size*0.96
        elif ch==' ': w+=size*0.3
        elif ch in '·,.:;|/': w+=size*0.34
        elif ch.isupper() or ch.isdigit(): w+=size*0.64
        else: w+=size*0.54
    return w
STYLE=f'''<style>
    text{{font-family:{FONT}}} .m{{font-family:{MONO}}}
    .in{{opacity:0;animation:in .6s cubic-bezier(.2,.7,.2,1) forwards}}
    .br{{stroke-dasharray:1;stroke-dashoffset:1;animation:dr .7s ease-out forwards}}
    .ln{{stroke-dasharray:1;stroke-dashoffset:1;animation:dr .9s ease-out 1.1s forwards}}
    .dot{{animation:mv 4.5s linear 2s infinite;opacity:0}}
    @keyframes in{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:translateY(0)}}}}
    @keyframes dr{{to{{stroke-dashoffset:0}}}}
    @keyframes mv{{0%{{opacity:0;transform:translateX(0)}}8%{{opacity:1}}92%{{opacity:1}}100%{{opacity:0;transform:translateX(var(--d))}}}}
    @media (prefers-reduced-motion:reduce){{.in,.br,.ln{{animation:none;opacity:1;stroke-dashoffset:0}}.dot{{animation:none}}}}
  </style>'''
def card(no,name,desc,tags,stats,flow,alt):
    W,H=880,318
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
       f'  <title id="t">{e(name)}</title><desc id="d">{e(alt)}</desc>','  <defs>'+STYLE+'</defs>',
       f'  <rect width="{W}" height="{H}" rx="18" fill="{BG}"/>']
    o.append(f'  <text class="m" x="48" y="60" font-size="12.5" fill="{ACC}" letter-spacing="1.5">{no} / PROJECT</text>')
    # 오른쪽 위 꼬리표
    x=W-48
    for t in reversed(tags):
        w=tw(t,12.5)+22; x-=w
        o.append(f'  <g><rect x="{x:.0f}" y="43" width="{w:.0f}" height="24" rx="12" fill="none" stroke="{LINE}"/><text data-max="{w-12:.0f}" x="{x+w/2:.0f}" y="59.5" text-anchor="middle" font-size="12.5" fill="{MUT}">{e(t)}</text></g>')
        x-=8
    o.append(f'  <g class="in" style="animation-delay:.15s"><text data-max="780" x="48" y="104" font-size="27" font-weight="800" fill="{FG}">{e(name)}</text><text data-max="780" x="48" y="131" font-size="14.5" fill="{MUT}">{e(desc)}</text></g>')
    # 숫자 타일 3개
    tx,twid,gap=48,250,17
    for i,(v,l) in enumerate(stats):
        x0=tx+i*(twid+gap)
        o.append(f'  <g class="in" style="animation-delay:{.35+i*.15:.2f}s"><rect x="{x0}" y="152" width="{twid}" height="74" rx="12" fill="{PANEL}"/><text data-max="{twid-36}" x="{x0+18}" y="190" font-size="29" font-weight="800" fill="{ACC}">{e(v)}</text><text data-max="{twid-36}" x="{x0+18}" y="212" font-size="12.5" fill="{MUT}">{e(l)}</text></g>')
    # 한 일 → 검증 → 결과
    y=268; labs=("한 일","검증","결과")
    o.append(f'  <path class="ln" pathLength="1" d="M48 {y} H{W-48}" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(f'  <circle class="dot" style="--d:{W-96}px" cx="48" cy="{y}" r="3.5" fill="{ACC}"/>')
    for i,(lab,txt) in enumerate(zip(labs,flow)):
        x0=tx+i*(twid+gap)
        o.append(f'  <g class="in" style="animation-delay:{1.0+i*.2:.2f}s"><rect x="{x0}" y="{y-13}" width="{tw(lab,12)+20:.0f}" height="26" rx="13" fill="{ACC if i==2 else BG}" stroke="{ACC}"/><text x="{x0+10}" y="{y+4.5}" font-size="12" font-weight="700" fill="{BG if i==2 else FG}">{lab}</text><text data-max="{twid-4}" x="{x0}" y="{y+34}" font-size="13" fill="#E4E1F7">{e(txt)}</text></g>')
    o.append('</svg>')
    return '\n'.join(o)+'\n'

CARDS=[
 ("tonghae","01","통해","이주노동자·유학생 대화 준비·현장 통역 앱",["2인 팀","UI/UX·디자인·빌드","2026.10 – 진행 중"],
  [("17","설계한 화면 흐름"),("22","실기기로 테스트한 화면"),("8 / 9","발견한 문제 중 고친 것")],
  ["규칙 카드가 먼저, AI 응답은 그다음","Galaxy A23·S25 실기기 테스트","iOS App Store 정식 출시"]),
 ("steel-mind","02","STEEL MIND","제철소 돌발상황 대처 진단 시뮬레이션",["해커톤 4인 팀","2026.11"],
  [("12","열연 돌발 사건"),("5","핵심 대처 역량"),("729","분기 경로")],
  ["LLM 연동과 결과 화면 구현","기준 대화로 AI 대사 검수","응답 실패 시 대체 대사로 동작"]),
 ("signal","03","SIGNAL","현장 기록 AI 요약 검증기",["해커톤 개인 작업","2026.11"],
  [("30","실제 AI 출력 교차 채점"),("40","DB 시험"),("3","탐지: 없는 완료·수치 오류·누락")],
  ["요약을 원본과 한 줄씩 대조","30회 교차 채점","검증 통과 기록만 답에 사용"]),
 ("eda-studio","04","EDA Studio v02","로컬 데이터 분석·문서 도구",["개인 작업","2026.10 –"],
  [("3","한 창에서 오가는 작업공간"),("로컬","외부 네트워크 없이 완결"),("자동","수치 대조 검증 스크립트")],
  ["분석·문서 요약·파이프라인 통합","pandas·statsmodels와 수치 대조","분석부터 발표 덱까지 로컬 완결"]),
 ("st-rookie","05","ST-ROOKIE","제철소 신입사원 온보딩 3D 학습 서비스",["5인 팀 조장","2026.09 – 10"],
  [("20","공정 인과 모델 변수"),("17","변수 사이 연결 관계"),("4","다시 만든 3D 공정 모델")],
  ["What-if 공정 실습 기획·구현","범위 이탈 경고, 추정 계수 명시","라이브 데모 공개"]),
 ("simulator","06","생산착수·자재발주 시뮬레이터","조선기자재 생산 일정과 자재발주를 잇는 프로토타입",["개인 작업","2026.09"],
  [("D-60","납기일 기준 역산"),("3","연결한 자료: 계약·BOM·발주입고"),("4.5:1","맞춘 명암비 기준")],
  ["생산 일정과 자재발주 기준 연결","검산 항목, 예외는 따로 분류","프로토타입 단계, 현업 검증 전"]),
 ("flood-it","07","Flood-It! GA4 분석","게임 내 사용자 행동과 광고 전환 구조 분석",["개인 작업","2026.04"],
  [("1,606","광고 시청 기회"),("10","전환"),("0.62%","전환율")],
  ["스텝 소진 시점을 핵심 지표로","GA4 이벤트로 전환 구조 분석","버튼 미노출 문제 식별"]),
]
for key,no,name,desc,tags,stats,flow in CARDS:
    alt=f"{desc}. {' · '.join(tags)}. "+", ".join(f"{l} {v}" for v,l in stats)+f". 한 일: {flow[0]}. 검증: {flow[1]}. 결과: {flow[2]}."
    io.open(f'assets/card-{key}.svg','w',encoding='utf-8',newline='\n').write(card(no,name,desc,tags,stats,flow,alt))

# 기술 그림
ROWS=[("기획 · 디자인",["서비스 기획","UI/UX 디자인","디자인 시스템","3ds Max","Maya","Blender"]),
      ("AI & LLM",["Claude","Gemini API","Local Ollama","RAG","루브릭 기반 LLM 평가"]),
      ("Frontend · App",["JavaScript","TypeScript","Three.js","HTML5/CSS3","Capacitor"]),
      ("Backend & DB",["Node.js","Python","FastAPI","PostgreSQL","SQLite"]),
      ("Game / Simulation",["Unreal Engine 5"]),
      ("Data & Visualization",["SQL","pandas","statsmodels","Tableau","GA4","Chart.js"])]
W=880; H=70+len(ROWS)*50+14
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
   '  <title id="t">기술</title><desc id="d">'+e(". ".join(f"{a}: {', '.join(b)}" for a,b in ROWS))+'</desc>','  <defs>'+STYLE+'</defs>',
   f'  <rect width="{W}" height="{H}" rx="18" fill="{BG}"/>',
   f'  <text class="m" x="36" y="46" font-size="12.5" fill="{ACC}" letter-spacing="1.5">SKILLS</text>']
n=0
for r,(lab,items) in enumerate(ROWS):
    y=70+r*50
    o.append(f'  <text data-max="170" x="36" y="{y+21}" font-size="13.5" font-weight="700" fill="{FG}">{e(lab)}</text>')
    x=214
    for it in items:
        w=tw(it,13.5)+26
        o.append(f'  <g class="in" style="animation-delay:{.1+n*.05:.2f}s"><rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="32" rx="16" fill="none" stroke="{ACC}" stroke-opacity=".75"/><text data-max="{w-14:.0f}" x="{x+w/2:.0f}" y="{y+21}" text-anchor="middle" font-size="13.5" fill="#E4E1F7">{e(it)}</text></g>')
        x+=w+10; n+=1
    assert x<W-20,(lab,x)
o.append('</svg>')
io.open('assets/skills.svg','w',encoding='utf-8',newline='\n').write('\n'.join(o)+'\n')
print('ok')
