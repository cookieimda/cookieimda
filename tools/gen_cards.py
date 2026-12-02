# 프로필 README용 SVG 생성기. 저장소 맨 위 폴더에서 실행: python tools/gen_cards.py (assets/ 에 씀)
# 만드는 것: 프로젝트 카드(card-*.svg, 프로젝트마다 그 프로젝트 화면의 색), 맨 위 그림(hero.svg), 넘겨보는 그림(carousel.svg)
import io,html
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
def save(name,s): io.open(f'assets/{name}','w',encoding='utf-8',newline='\n').write(s)

# 프로젝트별 색. 각 프로젝트의 실제 화면·스타일 파일에서 가져옴 (시뮬레이터·Flood-It은 가져올 화면이 없어 무채색)
T={
 "tonghae":dict(bg="#F4F1FF",panel="#FFFFFF",line="#DCD3FF",acc="#6C4CF1",fg="#2A1B5C",mut="#645B8C",tx="#2A1B5C",g1="#3EE6C1",g2="#B9A8FF",ga=.35,on="#FFFFFF"),
 "steel":dict(bg="#15181A",panel="#2A2422",line="#54463D",acc="#F5A04A",fg="#FFFFFF",mut="#CBB9A6",tx="#EFE6DC",g1="#E8742A",g2="#AB9470",ga=.30,on="#1A0F06"),
 "signal":dict(bg="#0F1216",panel="#171B21",line="#2A3038",acc="#FF8A47",fg="#E8EBEF",mut="#A4ACB8",tx="#E8EBEF",g1="#6F9BFF",g2="#FF8A47",ga=.22,on="#1A0B03"),
 "eda":dict(bg="#F2F5F4",panel="#FFFFFF",line="#CBD5D2",acc="#0F6E64",fg="#14201D",mut="#5C6A66",tx="#14201D",g1="#0F6E64",g2="#0F6E64",ga=.14,on="#FFFFFF"),
 "rookie":dict(bg="#15171C",panel="#1D2027",line="#343843",acc="#FF9E64",fg="#FFFFFF",mut="#B8B2AE",tx="#F4F0ED",g1="#FF9E64",g2="#6FCF97",ga=.20,on="#1A0B03"),
 "plain":dict(bg="#1A1D23",panel="#242830",line="#3A3F4A",acc="#D5DAE3",fg="#FFFFFF",mut="#A9B0BC",tx="#E6E9EE",g1=None,g2=None,ga=0,on="#1A1D23"),
}
def glow(t,uid):
    if not t["g1"]: return "",""
    d=(f'<radialGradient id="{uid}a" cx=".08" cy="1.05" r=".8"><stop offset="0" stop-color="{t["g1"]}" stop-opacity="{t["ga"]}"/><stop offset="1" stop-color="{t["g1"]}" stop-opacity="0"/></radialGradient>'
       f'<radialGradient id="{uid}b" cx=".98" cy="-.1" r=".7"><stop offset="0" stop-color="{t["g2"]}" stop-opacity="{t["ga"]*.75:.2f}"/><stop offset="1" stop-color="{t["g2"]}" stop-opacity="0"/></radialGradient>')
    return d,uid

STYLE=f'''<style>
    text{{font-family:{FONT}}} .m{{font-family:{MONO}}}
    .in{{opacity:0;animation:in .6s cubic-bezier(.2,.7,.2,1) forwards}}
    .ln{{stroke-dasharray:1;stroke-dashoffset:1;animation:dr .9s ease-out 1.1s forwards}}
    .dot{{animation:mv 4.5s linear 2s infinite;opacity:0}}
    @keyframes in{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:translateY(0)}}}}
    @keyframes dr{{to{{stroke-dashoffset:0}}}}
    @keyframes mv{{0%{{opacity:0;transform:translateX(0)}}8%{{opacity:1}}92%{{opacity:1}}100%{{opacity:0;transform:translateX(var(--d))}}}}
    @media (prefers-reduced-motion:reduce){{.in,.ln{{animation:none;opacity:1;stroke-dashoffset:0}}.dot{{animation:none}}}}
  </style>'''
def card(th,no,name,desc,tags,stats,flow,alt):
    t=T[th]; W,H=880,318
    gd,gid=glow(t,"g")
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
       f'  <title id="t">{e(name)}</title><desc id="d">{e(alt)}</desc>','  <defs>'+gd+STYLE+'</defs>',
       f'  <rect width="{W}" height="{H}" rx="18" fill="{t["bg"]}"/>']
    if gid: o.append(f'  <rect width="{W}" height="{H}" rx="18" fill="url(#{gid}a)"/><rect width="{W}" height="{H}" rx="18" fill="url(#{gid}b)"/>')
    o.append(f'  <text class="m" x="48" y="60" font-size="12.5" fill="{t["acc"]}" letter-spacing="1.5">{no} / PROJECT</text>')
    x=W-48
    for tg in reversed(tags):
        w=tw(tg,12.5)+22; x-=w
        o.append(f'  <g><rect x="{x:.0f}" y="43" width="{w:.0f}" height="24" rx="12" fill="none" stroke="{t["line"]}"/><text data-max="{w-12:.0f}" x="{x+w/2:.0f}" y="59.5" text-anchor="middle" font-size="12.5" fill="{t["mut"]}">{e(tg)}</text></g>')
        x-=8
    o.append(f'  <g class="in" style="animation-delay:.15s"><text data-max="780" x="48" y="104" font-size="27" font-weight="800" fill="{t["fg"]}">{e(name)}</text><text data-max="780" x="48" y="131" font-size="14.5" fill="{t["mut"]}">{e(desc)}</text></g>')
    tx,twid,gap=48,250,17
    for i,(v,l) in enumerate(stats):
        x0=tx+i*(twid+gap)
        o.append(f'  <g class="in" style="animation-delay:{.35+i*.15:.2f}s"><rect x="{x0}" y="152" width="{twid}" height="74" rx="12" fill="{t["panel"]}" fill-opacity=".86" stroke="{t["line"]}" stroke-opacity=".7"/><text data-max="{twid-36}" x="{x0+18}" y="190" font-size="29" font-weight="800" fill="{t["acc"]}">{e(v)}</text><text data-max="{twid-36}" x="{x0+18}" y="212" font-size="12.5" fill="{t["mut"]}">{e(l)}</text></g>')
    y=268; labs=("한 일","검증","결과")
    o.append(f'  <path class="ln" pathLength="1" d="M48 {y} H{W-48}" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>')
    o.append(f'  <circle class="dot" style="--d:{W-96}px" cx="48" cy="{y}" r="3.5" fill="{t["acc"]}"/>')
    for i,(lab,txt) in enumerate(zip(labs,flow)):
        x0=tx+i*(twid+gap)
        o.append(f'  <g class="in" style="animation-delay:{1.0+i*.2:.2f}s"><rect x="{x0}" y="{y-13}" width="{tw(lab,12)+20:.0f}" height="26" rx="13" fill="{t["acc"] if i==2 else t["bg"]}" stroke="{t["acc"]}"/><text x="{x0+10}" y="{y+4.5}" font-size="12" font-weight="700" fill="{t["on"] if i==2 else t["fg"]}">{lab}</text><text data-max="{twid-4}" x="{x0}" y="{y+34}" font-size="13" fill="{t["tx"]}">{e(txt)}</text></g>')
    o.append('</svg>')
    return '\n'.join(o)+'\n'

# (파일 키, 색, 번호, 이름, 설명, 꼬리표, 숫자 3개, 한 일·검증·결과, 넘겨보는 그림용 짧은 설명)
CARDS=[
 ("tonghae","tonghae","01","통해","이주노동자·유학생 대화 준비·현장 통역 앱",["2인 팀","UI/UX·디자인·빌드","2026.10 – 진행 중"],
  [("17","설계한 화면 흐름"),("22","실기기로 테스트한 화면"),("8 / 9","발견한 문제 중 고친 것")],
  ["규칙 카드가 먼저, AI 응답은 그다음","Galaxy A23·S25 실기기 테스트","iOS App Store 정식 출시"],"대화 준비·현장 통역 앱",1),
 ("steel-mind","steel","02","STEEL MIND","제철소 돌발상황 대처 진단 시뮬레이션",["해커톤 4인 팀","2026.11"],
  [("12","열연 돌발 사건"),("5","핵심 대처 역량"),("729","분기 경로")],
  ["LLM 연동과 결과 화면 구현","기준 대화로 AI 대사 검수","응답 실패 시 대체 대사로 동작"],"제철소 돌발상황 대처 시뮬레이션",0),
 ("signal","signal","03","SIGNAL","현장 기록 AI 요약 검증기",["해커톤 개인 작업","2026.11"],
  [("30","실제 AI 출력 교차 채점"),("40","DB 시험"),("3","탐지: 없는 완료·수치 오류·누락")],
  ["요약을 원본과 한 줄씩 대조","30회 교차 채점","검증 통과 기록만 답에 사용"],"현장 기록 AI 요약 검증기",0),
 ("eda-studio","eda","04","EDA Studio v02","로컬 데이터 분석·문서 도구",["개인 작업","2026.10 –"],
  [("3","한 창에서 오가는 작업공간"),("로컬","외부 네트워크 없이 완결"),("자동","수치 대조 검증 스크립트")],
  ["분석·문서 요약·파이프라인 통합","pandas·statsmodels와 수치 대조","분석부터 발표 덱까지 로컬 완결"],"로컬 데이터 분석·문서 도구",0),
 ("st-rookie","rookie","05","ST-ROOKIE","제철소 신입사원 온보딩 3D 학습 서비스",["5인 팀 조장","2026.09 – 10"],
  [("20","공정 인과 모델 변수"),("17","변수 사이 연결 관계"),("4","다시 만든 3D 공정 모델")],
  ["What-if 공정 실습 기획·구현","범위 이탈 경고, 추정 계수 명시","라이브 데모 공개"],"신입사원 온보딩 3D 학습 서비스",0),
 ("simulator","plain","06","생산착수·자재발주 시뮬레이터","조선기자재 생산 일정과 자재발주를 잇는 프로토타입",["개인 작업","2026.09"],
  [("D-60","납기일 기준 역산"),("3","연결한 자료: 계약·BOM·발주입고"),("4.5:1","맞춘 명암비 기준")],
  ["생산 일정과 자재발주 기준 연결","검산 항목, 예외는 따로 분류","프로토타입 단계, 현업 검증 전"],"생산 일정과 자재발주 연결",0),
 ("flood-it","plain","07","Flood-It! GA4 분석","게임 내 사용자 행동과 광고 전환 구조 분석",["개인 작업","2026.04"],
  [("1,606","광고 시청 기회"),("10","전환"),("0.62%","전환율")],
  ["스텝 소진 시점을 핵심 지표로","GA4 이벤트로 전환 구조 분석","버튼 미노출 문제 식별"],"사용자 행동·광고 전환 분석",0),
]
for key,th,no,name,desc,tags,stats,flow,short,si in CARDS:
    alt=f"{desc}. {' · '.join(tags)}. "+", ".join(f"{l} {v}" for v,l in stats)+f". 한 일: {flow[0]}. 검증: {flow[1]}. 결과: {flow[2]}."
    save(f'card-{key}.svg',card(th,no,name,desc,tags,stats,flow,alt))

# ── 넘겨보는 그림: 가운데 카드가 3초마다 다음 작업으로 바뀜 (README는 누르는 동작을 못 받으므로 저절로 넘어감)
def carousel():
    W,H=880,322; N=len(CARDS); STEP=3; DUR=N*STEP; cy=150
    C=f"translate(440px,{cy}px) scale(1)"; L1=f"translate(170px,{cy}px) scale(.72)"; L2=f"translate(-40px,{cy}px) scale(.5)"
    R1=f"translate(710px,{cy}px) scale(.72)"; R2=f"translate(920px,{cy}px) scale(.5)"
    p=100/N; m=p*.2
    kf=(f"0%,{p-m:.2f}%{{transform:{C};opacity:1}}{p:.2f}%,{2*p-m:.2f}%{{transform:{L1};opacity:.5}}{2*p:.2f}%{{transform:{L2};opacity:0}}"
        f"{2*p+.01:.2f}%,{(N-1)*p-m:.2f}%{{transform:{R2};opacity:0}}{(N-1)*p:.2f}%,{100-m:.2f}%{{transform:{R1};opacity:.5}}100%{{transform:{C};opacity:1}}")
    defs=[]; body=[]; dots=[]
    for k,(key,th,no,name,desc,tags,stats,flow,short,si) in enumerate(CARDS):
        t=T[th]; gd,gid=glow(t,f"c{k}"); defs.append(gd)
        dl=0 if k==0 else -(DUR-STEP*k)
        v,l=stats[si]
        g=[f'  <g class="c c{k}" style="animation-delay:{dl}s">',
           f'    <rect x="-150" y="-112" width="300" height="224" rx="20" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1.5"/>']
        if gid: g.append(f'    <rect x="-150" y="-112" width="300" height="224" rx="20" fill="url(#{gid}a)"/><rect x="-150" y="-112" width="300" height="224" rx="20" fill="url(#{gid}b)"/>')
        g+=[f'    <text class="m" x="-126" y="-76" font-size="12" fill="{t["acc"]}" letter-spacing="1.5">{no} / {N:02d}</text>',
            f'    <text data-max="252" x="-126" y="-40" font-size="19" font-weight="800" fill="{t["fg"]}">{e(name)}</text>',
            f'    <text data-max="252" x="-126" y="-16" font-size="12.5" fill="{t["mut"]}">{e(short)}</text>',
            f'    <rect x="-126" y="14" width="252" height="74" rx="12" fill="{t["panel"]}" fill-opacity=".86" stroke="{t["line"]}" stroke-opacity=".7"/>',
            f'    <text data-max="220" x="-108" y="52" font-size="29" font-weight="800" fill="{t["acc"]}">{e(v)}</text>',
            f'    <text data-max="220" x="-108" y="74" font-size="12.5" fill="{t["mut"]}">{e(l)}</text>','  </g>']
        body.append('\n'.join(g))
        x=440+(k-(N-1)/2)*20
        dots.append(f'  <circle cx="{x:.0f}" cy="296" r="4" fill="#8A869E" fill-opacity=".45"/><circle class="d" style="animation-delay:{dl}s" cx="{x:.0f}" cy="296" r="4" fill="#8B7BFF"/>')
    names=", ".join(c[3] for c in CARDS)
    st=f'''<style>
    text{{font-family:{FONT}}} .m{{font-family:{MONO}}}
    .c{{animation:fl {DUR}s cubic-bezier(.4,0,.2,1) infinite;opacity:0}}
    .d{{animation:dt {DUR}s linear infinite;opacity:0}}
    @keyframes fl{{{kf}}}
    @keyframes dt{{0%,{p-m:.2f}%{{opacity:1}}{p:.2f}%,{100-m:.2f}%{{opacity:0}}100%{{opacity:1}}}}
    @media (prefers-reduced-motion:reduce){{.c,.d{{animation:none}}.c0{{transform:{C};opacity:1}}.c1{{transform:{R1};opacity:.5}}.c{N-1}{{transform:{L1};opacity:.5}}.d:first-of-type{{opacity:1}}}}
  </style>'''
    return '\n'.join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
        f'  <title id="t">작업 넘겨보기</title><desc id="d">프로젝트 표지 {N}장이 3초마다 차례로 가운데로 넘어옵니다: {e(names)}.</desc>',
        '  <defs>'+''.join(defs)+st+'</defs>']+body+dots+['</svg>'])+'\n'
save('carousel.svg',carousel())

# ── 맨 위 그림: 큰 판의 오른쪽 위·왼쪽 아래 모서리를 깨고, 그 자리에 작은 카드를 끼움
def notch(W,H,r,nw,nh,bw,bh):
    return (f"M{r} 0 H{W-nw-r} A{r} {r} 0 0 1 {W-nw} {r} V{nh-r} A{r} {r} 0 0 0 {W-nw+r} {nh} H{W-r} A{r} {r} 0 0 1 {W} {nh+r} "
            f"V{H-r} A{r} {r} 0 0 1 {W-r} {H} H{bw+r} A{r} {r} 0 0 1 {bw} {H-r} V{H-bh+r} A{r} {r} 0 0 0 {bw-r} {H-bh} H{r} A{r} {r} 0 0 1 0 {H-bh-r} V{r} A{r} {r} 0 0 1 {r} 0 Z")
def hero():
    W,PH,r=880,360,26; nw,nh,bw,bh=236,92,300,104; SY=PH+14; SH=140; H=SY+SH
    SK=[[("기획·디자인","서비스 기획 · UI/UX · 디자인 시스템"),("3D·게임","3ds Max · Maya · Blender · Unreal Engine 5"),("AI & LLM","Claude · Gemini API · Ollama · RAG")],
        [("Front·App","JavaScript · TypeScript · Three.js · Capacitor"),("Backend·DB","Python · FastAPI · Node.js · PostgreSQL"),("Data","SQL · pandas · Tableau · GA4")]]
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
       '  <title id="t">cookieimda 소개</title><desc id="d">화면을 그리는 데서 끝내지 않고 업무 흐름과 검증 기준까지 설계합니다. AI 도구로 초안과 구현 시간을 줄이고 그 시간을 검수에 씁니다. 프로젝트 7개(팀 3, 개인 4). 대표 작업 통해: iOS App Store 출시, 실기기 22개 화면 테스트, 9건 중 8건 수정. 기술: '+e(". ".join(f"{a}: {b}" for col in SK for a,b in col))+'</desc>',
       f'''  <defs>
    <linearGradient id="meet" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9F3FF"/><stop offset=".5" stop-color="#DCCBFF"/><stop offset="1" stop-color="#C4F7DF"/></linearGradient>
    <clipPath id="inBlue"><ellipse cx="215" cy="130" rx="125" ry="98"/></clipPath>
    <linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4345BC"/><stop offset=".5" stop-color="#2C2FA4"/><stop offset="1" stop-color="#232790"/></linearGradient>
    <clipPath id="pc"><path d="{notch(W,PH,r,nw,nh,bw,bh)}"/></clipPath>
    <clipPath id="sc"><rect x="0" y="{SY}" width="{W}" height="{SH}" rx="{r}"/></clipPath>
    <clipPath id="dc"><circle cx="742" cy="224" r="108"/></clipPath>
    <pattern id="dots" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4.5" cy="4.5" r="1.5" fill="#FFFFFF"/></pattern>
    <radialGradient id="f1" gradientUnits="userSpaceOnUse" cx="500" cy="{PH}" r="210"><stop offset="0" stop-color="#FFF" stop-opacity=".42"/><stop offset="1" stop-color="#FFF" stop-opacity="0"/></radialGradient>
    <radialGradient id="f2" gradientUnits="userSpaceOnUse" cx="0" cy="40" r="170"><stop offset="0" stop-color="#FFF" stop-opacity=".5"/><stop offset="1" stop-color="#FFF" stop-opacity="0"/></radialGradient>
    <radialGradient id="f4" gradientUnits="userSpaceOnUse" cx="{W}" cy="170" r="150"><stop offset="0" stop-color="#FFF" stop-opacity=".45"/><stop offset="1" stop-color="#FFF" stop-opacity="0"/></radialGradient>
    <radialGradient id="f3" gradientUnits="userSpaceOnUse" cx="{W}" cy="{SY}" r="260"><stop offset="0" stop-color="#FFF" stop-opacity=".4"/><stop offset="1" stop-color="#FFF" stop-opacity="0"/></radialGradient>
    <mask id="m1"><rect width="{W}" height="{PH}" fill="url(#f1)"/><rect width="{W}" height="{PH}" fill="url(#f2)"/><rect width="{W}" height="{PH}" fill="url(#f4)"/></mask>
    <mask id="m3"><rect y="{SY}" width="{W}" height="{SH}" fill="url(#f3)"/></mask>
    <filter id="gw" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.1 -.42"/></filter>
    <filter id="gk" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="9"/><feColorMatrix values="0 0 0 0 .1  0 0 0 0 .1  0 0 0 0 .3  0 0 0 1.1 -.42"/></filter>
    <style>
    text{{font-family:{FONT}}} .m{{font-family:{MONO}}}
    .in{{opacity:0;animation:in .7s cubic-bezier(.2,.7,.2,1) forwards}}
    .mint{{animation:mint 10s cubic-bezier(.2,.7,.2,1) infinite}} .meet{{animation:meet 10s ease-out infinite}}
    @keyframes in{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:translateY(0)}}}}
    @keyframes mint{{0%{{transform:translateX(60px);opacity:0}}10%,94%{{transform:translateX(0);opacity:1}}100%{{transform:translateX(0);opacity:0}}}}
    @keyframes meet{{0%,10%{{opacity:0}}20%,94%{{opacity:1}}100%{{opacity:0}}}}
    @media (prefers-reduced-motion:reduce){{.in,.mint,.meet{{animation:none;opacity:1}}}}
    </style>
  </defs>''',
       f'  <path d="{notch(W,PH,r,nw,nh,bw,bh)}" fill="url(#pg)"/>',
       f'  <g clip-path="url(#pc)"><circle cx="{W+10}" cy="{PH+70}" r="200" fill="#3FAE8E"/><rect width="{W}" height="{PH}" fill="url(#dots)" mask="url(#m1)"/><g fill="none" stroke="#FFFFFF" stroke-opacity=".38" stroke-width="1"><path d="M604 0 C560 60 600 120 660 150"/><path d="M340 {PH} C420 300 480 290 540 {PH}"/><path d="M700 {PH} C760 300 830 250 {W} 262"/></g><rect width="{W}" height="{PH}" filter="url(#gw)" opacity=".5"/></g>',
       f'  <text class="m" x="40" y="56" font-size="12.5" fill="#DCD3FF" letter-spacing="1.2">cookieimda · 서비스 기획 · UI/UX</text>',
       f'  <g class="in" style="animation-delay:.1s"><text data-max="560" x="40" y="116" font-size="30" font-weight="800" fill="#FFFFFF">화면을 그리는 데서 끝내지 않고,</text><text data-max="560" x="40" y="158" font-size="30" font-weight="800" fill="#FFFFFF">업무 흐름과 검증 기준까지 설계합니다</text></g>',
       f'  <g class="in" style="animation-delay:.35s"><text data-max="560" x="40" y="196" font-size="14.5" fill="#EFEAFF">AI 도구로 초안과 구현 시간을 줄이고, 그 시간을 검수에 씁니다</text></g>']
    x=40
    for i,c in enumerate(["흐름 설계","제약 명시","검수"]):
        w=tw(c,13)+26
        o.append(f'  <g class="in" style="animation-delay:{.5+i*.12:.2f}s"><rect x="{x:.0f}" y="216" width="{w:.0f}" height="28" rx="14" fill="none" stroke="#FFFFFF" stroke-opacity=".8"/><text data-max="{w-14:.0f}" x="{x+w/2:.0f}" y="235" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">{c}</text></g>')
        x+=w
        if i<2: o.append(f'  <path d="M{x+6:.0f} 230 H{x+20:.0f} m-5 -4 l5 4 l-5 4" fill="none" stroke="#DCD3FF" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'); x+=26
    # 통해 브랜드 아이콘 (밝은 원판 위)
    o.append('''  <circle cx="742" cy="224" r="108" fill="#E9E6E3"/><rect x="634" y="116" width="216" height="216" clip-path="url(#dc)" filter="url(#gk)" opacity=".22"/>
  <g transform="translate(607 141) scale(.5)">
    <path d="M122 190 L92 252 L172 216 Z" fill="#4B36E6"/><ellipse cx="215" cy="130" rx="125" ry="98" fill="#4B36E6"/>
    <g class="mint"><path d="M392 262 L446 300 L424 238 Z" fill="#2FBF8F"/><ellipse cx="330" cy="190" rx="118" ry="92" fill="#2FBF8F" fill-opacity=".86"/></g>
    <g class="meet"><ellipse cx="330" cy="190" rx="118" ry="92" fill="url(#meet)" clip-path="url(#inBlue)"/><circle cx="247" cy="162" r="9" fill="#FFFFFF"/><circle cx="272" cy="162" r="9" fill="#FFFFFF"/><circle cx="297" cy="162" r="9" fill="#FFFFFF"/></g>
  </g>''')
    # 오른쪽 위 깨진 자리: 프로젝트 수
    x0=W-nw+10
    o.append(f'  <g class="in" style="animation-delay:.6s"><rect x="{x0}" y="0" width="{nw-10}" height="{nh-10}" rx="20" fill="#E6E6E9"/><rect x="{x0}" y="0" width="{nw-10}" height="{nh-10}" rx="20" filter="url(#gk)" opacity=".2"/><text x="{x0+20}" y="56" font-size="40" font-weight="800" fill="#2B3FB8">7</text><text data-max="150" x="{x0+58}" y="36" font-size="13.5" font-weight="800" fill="#14183F">프로젝트</text><text data-max="150" x="{x0+58}" y="58" font-size="12.5" fill="#3A3E63">팀 3 · 개인 4 · 2026.04 –</text></g>')
    # 왼쪽 아래 깨진 자리: 대표 작업
    y0=PH-bh+10
    o.append(f'  <g class="in" style="animation-delay:.75s"><rect x="0" y="{y0}" width="{bw-10}" height="{bh-10}" rx="20" fill="#0E1238"/><rect x="0" y="{y0}" width="{bw-10}" height="{bh-10}" rx="20" filter="url(#gw)" opacity=".28"/><text data-max="250" x="22" y="{y0+28}" font-size="12" font-weight="700" fill="#9AA0FF" letter-spacing=".5">대표 작업 · 통해</text><text data-max="250" x="22" y="{y0+54}" font-size="18" font-weight="800" fill="#FFFFFF">iOS App Store 출시</text><text data-max="250" x="22" y="{y0+76}" font-size="12" fill="#B9B3E0">실기기 22개 화면 테스트 · 9건 중 8건 수정</text></g>')
    # 기술
    o.append(f'  <rect x="0" y="{SY}" width="{W}" height="{SH}" rx="{r}" fill="#080E2D"/><g clip-path="url(#sc)"><circle cx="{W+20}" cy="{SY+SH+60}" r="170" fill="#2B2F9E" fill-opacity=".7"/><rect y="{SY}" width="{W}" height="{SH}" fill="url(#dots)" mask="url(#m3)"/><path d="M700 {SY+SH} C740 {SY+70} 820 {SY+40} {W} {SY+46}" fill="none" stroke="#8C93FF" stroke-opacity=".4"/><rect y="{SY}" width="{W}" height="{SH}" filter="url(#gw)" opacity=".3"/></g><text class="m" x="32" y="{SY+36}" font-size="12.5" fill="#9AA0FF" letter-spacing="1.5">SKILLS</text>')
    for ci,col in enumerate(SK):
        cx=32+ci*424
        for ri,(a,b) in enumerate(col):
            y=SY+66+ri*26
            o.append(f'  <g class="in" style="animation-delay:{.9+ri*.08+ci*.04:.2f}s"><text data-max="98" x="{cx}" y="{y}" font-size="12.5" font-weight="700" fill="#9AA0FF">{e(a)}</text><text data-max="296" x="{cx+104}" y="{y}" font-size="12.5" fill="#E4E1F7">{e(b)}</text></g>')
    o.append('</svg>')
    return '\n'.join(o)+'\n'
save('hero.svg',hero())
print('ok')
