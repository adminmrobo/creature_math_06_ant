# -*- coding: utf-8 -*-
"""장 페이지 7개(ch01~ch07.html)와 꾸러미(data/ontology.json)를 만든다.
python3 build/build.py   (저장소 맨 위에서 실행)
- 파이썬 코드 본문과 실행 결과(출력)는 python/ 폴더의 스크립트를 실제로 돌려서 넣는다."""
import html, json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CAST, CHAPTERS, MORE_QUIZ, SCENES, PREVIEWS
from toc import cards as toc_cards

SITE = "https://adminmrobo.github.io/creature_math_06_ant/"
SERIES = "개미 수학 연구실"

def scene(c):
    g, p = c["scene_key"]
    if g and os.path.exists(os.path.join(ROOT, SCENES[g][0])): return SCENES[g]
    return PREVIEWS[p]
AUTHOR = "안상선"
E = html.escape

def run_py(name):
    d = tempfile.mkdtemp()
    shutil.copy(os.path.join(ROOT, "python", name), d)
    r = subprocess.run([sys.executable, name], cwd=d, capture_output=True, text=True, timeout=300)
    if r.returncode: raise SystemExit(f"{name} 실행 실패\n{r.stderr}")
    return r.stdout.strip()

def say(lines):
    out = []
    for k, t in lines:
        name, img, cls = CAST[k]
        out.append(f'<div class="say {cls}"><img src="{img}" alt="{name}" width="52" height="52"><div class="b"><span class="who">{name}</span>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def nav(cur):
    items = ['<a href="index.html">처음</a>'] + [f'<a href="{c["slug"]}.html"{" class=on" if c["num"] == cur else ""}>{c["num"]} {c["short"]}</a>' for c in CHAPTERS] + ['<a href="practice/">마지막 장 연습장</a>', '<a href="playground.html">놀이터</a>']
    return '<nav class="topnav" aria-label="장 목록">' + "".join(items) + "</nav>"

def chmap(cur):
    parts = []
    for c in CHAPTERS:
        parts.append(f'<span class="{"on" if c["num"] == cur else ""}">{c["num"]} {c["short"]}</span>')
    return '<div class="map" aria-label="전체 지도">' + '<i>→</i>'.join(parts) + "</div>"

def page(c):
    m, w = c["math"], c["why"]
    code = open(os.path.join(ROOT, "python", c["py"]), encoding="utf-8").read()
    out = run_py(c["py"])
    prev_c = next((x for x in CHAPTERS if x["num"] == c["num"] - 1), None)
    next_c = next((x for x in CHAPTERS if x["num"] == c["num"] + 1), None)
    asker = CAST[m["who"]]
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": c["title"], "inLanguage": "ko",
          "author": {"@type": "Person", "name": AUTHOR}, "isPartOf": {"@type": "CreativeWorkSeries", "name": SERIES},
          "teaches": [k for k, _ in c["kg"]], "url": SITE + c["slug"] + ".html"}
    pager = '<div class="pager">' + (f'<a href="{prev_c["slug"]}.html"><small>← 앞 장</small>{prev_c["num"]}장 {E(prev_c["short"])}</a>' if prev_c else f'<a href="index.html"><small>← 처음으로</small>{SERIES}</a>') \
            + (f'<a class="next" href="{next_c["slug"]}.html"><small>다음 장 →</small>{next_c["num"]}장 {E(next_c["short"])}</a>' if next_c else '<a class="next" href="practice/"><small>마지막 장 →</small>실전 연습장</a>') + "</div>"
    quizzes = [c["quiz"]] + MORE_QUIZ.get(c["num"], [])
    def qhtml(k, q):
        opts = "".join(f'<button class="opt" data-ok="{1 if ok else 0}">{E(t)}</button>' for t, ok in q["opts"])
        return f'<div class="quiz" data-right="{E(q["right"])}" data-wrong="{E(q["wrong"])}"><b>질문 {k}. {E(q["q"])}</b><div class="opts">{opts}</div><div class="fb" aria-live="polite"></div></div>'
    quiz_html = "".join(qhtml(k + 1, q) for k, q in enumerate(quizzes))
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['num']}장 {E(c['title'])} · {SERIES}</title>
<meta name="author" content="{AUTHOR} ((주)M-Robo 대표)">
<meta name="description" content="{E(c['three'][0])}">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta property="og:title" content="{c['num']}장 {E(c['title'])}">
<meta property="og:description" content="{E(c['three'][0])}">
<meta property="og:image" content="{SITE}img/og_cover.jpg">
<link rel="icon" href="img/favicon.svg">
<meta property="og:type" content="article">
<link rel="stylesheet" href="css/lab.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<main>
{nav(c['num'])}
<div class="kicker">{SERIES} · {c['num']}장</div>
<h1>{E(c['title'])}</h1>
<figure class="hero"><img src="{scene(c)[0]}" alt="{E(scene(c)[1])}" width="1200" height="675"><figcaption>{E(scene(c)[1])}</figcaption></figure>

<div class="three">
  <h3>처음 오신 분께 — 이 장을 3줄로</h3>
  <ol><li><b>무엇을:</b> {E(c['three'][0])}</li><li><b>왜 중요한가:</b> {E(c['three'][1])}</li><li><b>현장에서는:</b> {E(c['three'][2])}</li></ol>
  <p class="note">코드와 수식을 몰라도 됩니다. 파이썬 코드는 맨 아래 접기 상자에 있습니다.</p>
  {chmap(c['num'])}
</div>
<nav class="jump" aria-label="이 장 안에서 바로 가기"><a href="#situation">① 상황</a><a href="#why">② 왜</a><a href="#diagram">③ 그림</a><a href="#experiment">④ 실험</a><a href="#meaning">⑤ 뜻</a><a href="#python">⑥ 파이썬</a><a href="#prompt">⑦ 프롬프트</a><a href="#quiz">⑧ 질문</a></nav>

<section class="step" id="situation">
  <h2>① 상황 — 오늘의 질문</h2>
  {say(c['open_talk'])}
</section>

<section class="step" id="why">
  <h2>② 왜 이 방법을 쓰나</h2>
  <div class="pair">
    <div class="box why">
      <h3>왜 이 방법을 쓰나</h3>
      <p><b>문제 상황</b> — {E(w['problem'])}</p>
      <p><b>앞 방법의 한계</b> — {E(w['limit'])}</p>
      <p><b>해법</b> — {E(w['fix'])}</p>
      <div class="easy"><b>쉽게 말하면</b> {E(w['easy'])}</div>
    </div>
    <div class="box math">
      <h3>수학 수식을 어려워하는 조수가 대신 물어봅니다</h3>
      <div class="qa"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['q'])}</div></div>
      <p class="school">{E(m['school'])}</p>
      <div class="formula">{E(m['formula']).replace(chr(10), '<br>')}</div>
      <table class="parts"><tr><th>조각</th><th>읽는 법과 뜻</th></tr>{''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>' for a, b in m['parts'])}</table>
      <h3 style="margin-top:12px">숫자로 한 번 해 보기</h3>
      <ul class="calc">{''.join(f'<li>{x}</li>' for x in m['calc'])}</ul>
      <div class="qa" style="margin-top:12px"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['after'])}</div></div>
    </div>
  </div>
  <p class="relax">여기서 한 번 멈춰도 괜찮아요. 위 계산은 아래 실험 패널과 파이썬 코드에서 똑같은 값으로 다시 나옵니다.</p>
</section>

<section class="step" id="diagram">
  <h2>③ 그림으로 보기</h2>
  <figure class="diagram">{c['diagram']}<figcaption>{E(c['diagram_cap'])}</figcaption></figure>
</section>

<section class="step" id="experiment">
  <h2>④ 직접 움직여 보기</h2>
  {say(c['pre_talk'])}
  <div id="anim" data-hint="{E(c['anim_hint'])}" data-alt="{E(c['title'])} 실험 애니메이션"></div>
  <a class="playlink" href="playground.html?{c['playq']}">3D 놀이터에서 이 값 바꿔 보기 →</a>
  <details class="fold"><summary>15초 쇼츠로 다시 보기 <span class="sub">video/shorts/short_ch{c['num']}.mp4</span></summary><div class="in">
    <video src="video/shorts/short_ch{c['num']}.mp4" controls playsinline preload="none" style="width:100%;max-width:300px;display:block;margin:0 auto;border-radius:12px;border:1px solid var(--line)" aria-label="{c['num']}장 15초 쇼츠: 질문, 실험 화면, 숫자 자막 세 개"></video>
  </div></details>
</section>

<section class="step" id="meaning">
  <h2>⑤ 이 숫자가 뜻하는 것</h2>
  <div class="cols"><div><h3>일상으로 치면</h3><p>{E(c['daily'])}</p></div><div><h3>현장에서는</h3><p>{E(c['field'])}</p></div></div>
  <div class="limit"><h3>이 방법의 한계 — 여기서는 단순하게 봤어요</h3><p>{E(c['limit'])}</p>{c.get('limit_ref', '')}</div>
</section>

<section class="step" id="python">
  <h2>⑥ 파이썬으로 같은 값 확인하기</h2>
  <p>아래 코드는 이 장의 계산을 그대로 옮긴 것입니다. 실제로 실행한 출력과 그림을 함께 실었습니다.</p>
  <details class="fold"><summary>교안의 파이썬 코드로 보면 (몰라도 됩니다) <span class="sub">python/{c['py']}</span></summary><div class="in">
    <table class="parts"><tr><th>코드 한 줄</th><th>뜻</th></tr>{''.join(f'<tr><td><code>{E(a)}</code></td><td>{E(b)}</td></tr>' for a, b in c['pyline'])}</table>
    <pre class="code"><code>{E(code)}</code></pre>
    <h3>실행하면 나오는 출력</h3>
    <div class="out">{E(out)}</div>
  </div></details>
  <p><a class="playlink" href="https://colab.research.google.com/github/{REPO}/blob/main/python/notebooks/{c['py'].replace('.py', '.ipynb')}">Colab에서 바로 실행하기 (설치 없이) →</a></p>
  <figure class="result"><img src="{c['pyimg']}" alt="{E(c['title'])} 파이썬 실행 결과 그래프" loading="lazy"><figcaption class="kicker">python/{c['py']} 실행 결과</figcaption></figure>
</section>

<section class="step" id="prompt">
  <h2>⑦ 이 코드를 AI에게 만들게 하려면</h2>
  <div class="prompt"><h3>코드를 만드는 프롬프트</h3><button class="btn copy">프롬프트 복사</button><pre>{E(c['prompt'])}</pre></div>
  <div class="aicheck"><h3>AI 판단 코너 — AI가 낸 코드에서 이것부터 확인하세요</h3><ol>{''.join(f'<li>{E(x)}</li>' for x in c['aicheck'])}</ol>
  <p class="kicker" style="margin:8px 0 0">위 목록은 이런 코드를 만들 때 흔히 생기는 실수 유형입니다. 실제로 확인하려면 AI가 만든 코드를 <code>ai.py</code>로 저장하고 <a href="python/check_ai.py">check_ai.py</a>로 기준값과 대조하세요: <code>python check_ai.py {c['slug']} ai.py</code></p></div>
</section>

<section class="step" id="quiz">
  <h2>⑧ 확인 질문</h2>
  {quiz_html}
  <p><a class="playlink" href="worksheet/{c['slug']}.html">인쇄용 활동지 (질문 3개 · 실험 기록표 · AI 결과 확인표 · 교사용 답) →</a></p>
  {say([('doctor', c['close'])])}
</section>

{pager}

<section id="kg" aria-label="지식 색인">
  <h3>지식 색인</h3>
  <dl>{''.join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a, b in c['kg'])}</dl>
  <p class="kicker">모든 장의 개념과 관계는 <a href="index.html#export">처음 페이지의 꾸러미</a>에서 받을 수 있습니다.</p>
</section>

<footer class="foot">글 · {AUTHOR} (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표 · 그림: GPT 이미지 · 엔진 <a href="js/ant-core.js">ant-core.js</a></footer>
</main>
<script type="module">
import {{ initPage }} from './js/chapter.js';
import {{ mount }} from './js/anim/{c['slug']}.js';
initPage(); mount(document.getElementById('anim'));
</script>
</body>
</html>
"""


REPO = "adminmrobo/creature_math_06_ant"
TRY = {
 1: ["정찰 개미 수를 1로, 그리고 300으로", "'가로·세로를 따로 뽑기' 켜고 100걸음", "400걸음에서 흰 원과 주황 점선 비교"],
 2: ["ρ를 0.05, 0.1, 0.3으로 (반감기 읽기)", "'같은 양 빼기' 켜기", "10초 때 네모 칸 숫자 읽기"],
 3: ["더듬이 각도를 5도로", "더듬이 각도를 90도로", "'왼쪽·오른쪽 뒤바꾸기' 켜기"],
 4: ["τA = 3, τB = 1에서 α를 0, 1, 2, 4로", "τA = τB로 같게", "'진한 쪽만' 켜기"],
 5: ["긴 길 배율을 2로 두고 60초", "긴 길 배율을 1로 (같은 길이)", "개미 수를 4로"],
 6: ["ρ = 0.1, 옛 먹이 6초", "ρ = 0 (증발 없음)", "ρ = 0.3"],
 7: ["기본값(β = 2, ρ = 0.1)으로 몇 회 만에 50.68?", "β = 0", "ρ = 0"],
}

def notebook(c):
    code = open(os.path.join(ROOT, "python", c["py"]), encoding="utf-8").read().rstrip() + "\nplt.show()\n"
    font = ("# Colab에서 한글 글꼴 준비 (다른 곳에서는 건너뜀)\ntry:\n    import google.colab  # noqa: F401\n    import subprocess\n"
            "    subprocess.run('apt-get -qq install -y fonts-nanum > /dev/null', shell=True)\n"
            "    import matplotlib.font_manager as fm\n    fm.fontManager.addfont('/usr/share/fonts/truetype/nanum/NanumGothic.ttf')\nexcept ImportError:\n    pass\n")
    md = (f"# {c['num']}장 {c['title']}\n\n{SERIES} · 글 안상선 ((주)M-Robo 대표)\n\n"
          f"- 해설: {SITE}{c['slug']}.html\n- 이 노트북은 저장소의 `python/{c['py']}`와 같은 코드입니다. 위에서부터 차례로 실행하세요.\n- 그래프의 제목·축·범례는 한글 글꼴 없이도 보이도록 영어로 되어 있습니다.\n")
    md2 = ("## AI가 만든 코드 확인하기\n\n장 페이지 ⑦의 프롬프트로 AI가 만든 코드를 `ai.py`로 저장한 뒤, 저장소의 `python/check_ai.py`로 기준값과 맞는지 볼 수 있습니다.\n\n"
           f"```\npython check_ai.py ch0{c['num']} ai.py\n```")
    ids = iter(f"c{c['num']}-{k}" for k in range(10))
    cell = lambda t, src: {"cell_type": t, "id": next(ids), "metadata": {}, "source": src.splitlines(True), **({"outputs": [], "execution_count": None} if t == "code" else {})}
    return {"nbformat": 4, "nbformat_minor": 5, "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}},
            "cells": [cell("markdown", md), cell("code", code), cell("markdown", md2)]}

def worksheet(c):
    qs = [c["quiz"]] + MORE_QUIZ.get(c["num"], [])
    qhtml = "".join(f'<li><p>{E(q["q"])}</p><ol type="a">' + "".join(f"<li>{E(t)}</li>" for t, _ in q["opts"]) + '</ol><p class="blank">내 답과 이유: </p></li>' for q in qs)
    rows = "".join(f"<tr><td>{E(t)}</td><td></td><td></td></tr>" for t in TRY[c["num"]])
    ans = "".join(f'<li>{E(next(t for t, ok in q["opts"] if ok))} — {E(q["right"])}</li>' for q in qs)
    m = c["math"]
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>활동지 {c['num']}장 · {SERIES}</title><link rel="icon" href="../img/favicon.svg">
<style>
 body {{ font-family:'Pretendard','Noto Sans KR','Malgun Gothic',sans-serif; color:#1b2430; max-width:760px; margin:24px auto; padding:0 18px; line-height:1.7; }}
 h1 {{ font-size:22px; margin:0 0 4px; }} h2 {{ font-size:16px; margin:22px 0 8px; border-bottom:1px solid #d7dee6; padding-bottom:4px; }}
 .meta {{ color:#5b6878; font-size:13px; }} .name {{ display:flex; gap:24px; margin:12px 0; font-size:14px; }} .name span {{ flex:1; border-bottom:1px solid #9aa8b6; }}
 table {{ width:100%; border-collapse:collapse; font-size:14px; }} td, th {{ border:1px solid #c9d3dd; padding:8px; vertical-align:top; height:34px; }} th {{ background:#f3f6f9; text-align:left; }}
 .blank {{ border-bottom:1px dashed #9aa8b6; min-height:44px; color:#5b6878; font-size:13px; }} .formula {{ font-family:ui-monospace,monospace; background:#fffaf2; border:1px dashed #e7cfa6; padding:8px 10px; border-radius:6px; }}
 .no-print {{ margin:10px 0; }} .teacher {{ break-before:page; page-break-before:always; }}
 @media print {{ .no-print {{ display:none; }} body {{ margin:0 auto; }} }}
</style></head><body>
<div class="no-print"><button onclick="print()">인쇄하기</button> · <a href="../{c['slug']}.html">{c['num']}장 해설로</a></div>
<div class="meta">{SERIES} · 활동지</div>
<h1>{c['num']}장 {E(c['title'])}</h1>
<div class="name"><span>이름: </span><span>날짜: </span></div>
<p><b>오늘의 목표</b> — {E(c['three'][0])}</p>
<h2>1. 식을 말로 풀기</h2>
<div class="formula">{E(m['formula']).replace(chr(10), '<br>')}</div>
<p class="blank">이 식이 하는 일을 한 문장으로: </p>
<h2>2. 실험 기록 (해설 페이지 ④ 또는 놀이터에서)</h2>
<table><tr><th style="width:34%">바꾼 것</th><th>보인 것</th><th style="width:30%">왜 그럴까?</th></tr>{rows}</table>
<h2>3. 확인 질문</h2><ol>{qhtml}</ol>
<h2>4. AI 결과 확인 (해설 페이지 ⑦의 프롬프트)</h2>
<table><tr><th style="width:30%">쓴 AI와 날짜</th><th>기준값 일치 (check_ai.py)</th><th>빼먹은 것·틀린 것</th></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr></table>
<div class="teacher"><h2>교사용 답</h2><ol>{ans}</ol><p class="meta">숫자는 저장소의 python/{c['py']} 실행 결과와 같습니다. 글 · 안상선 ((주)M-Robo 대표)</p></div>
</body></html>"""

def ontology():
    nodes, edges = [], []
    for c in CHAPTERS:
        cid = f"ch{c['num']:02d}"
        nodes.append({"id": cid, "type": "Chapter", "label": f"{c['num']}장 {c['title']}", "url": SITE + c["slug"] + ".html"})
        for k, d in c["kg"]:
            nodes.append({"id": k, "type": "Concept", "label": k, "definition": d})
            edges.append({"from": cid, "to": k, "rel": "teaches"})
        if c["num"] > 1: edges.append({"from": f"ch{c['num']-1:02d}", "to": cid, "rel": "leadsTo"})
    edges += [{"from": "무작위 걷기", "to": "확률 선택", "rel": "explorationOf"}, {"from": "지수 감소", "to": "등비급수", "rel": "termsOf"},
              {"from": "센서 비교 조향", "to": "확률 선택", "rel": "feeds"}, {"from": "확률 선택", "to": "양의 되먹임", "rel": "amplifiedBy"},
              {"from": "등비급수", "to": "평형", "rel": "defines"}, {"from": "양의 되먹임", "to": "개미 군집 최적화", "rel": "partOf"},
              {"from": "지수 감소", "to": "개미 군집 최적화", "rel": "partOf"}, {"from": "확률 선택", "to": "개미 군집 최적화", "rel": "partOf"}]
    seen, uniq = set(), []
    for n in nodes:
        if n["id"] not in seen: seen.add(n["id"]); uniq.append(n)
    return {"series": SERIES + " (creature_math_06_ant)", "author": AUTHOR, "url": SITE, "language": "ko",
            "nodes": uniq, "edges": edges,
            "bibliography": [
                {"title": "The self-organizing exploratory pattern of the Argentine ant", "note": "Deneubourg, J.-L., Aron, S., Goss, S. & Pasteels, J. M. (1990), Journal of Insect Behavior 3, 159–168 — 갈림길 선택 식"},
                {"title": "Self-organized shortcuts in the Argentine ant", "note": "Goss, S., Aron, S., Deneubourg, J.-L. & Pasteels, J. M. (1989), Naturwissenschaften 76, 579–581 — 두 다리 실험"},
                {"title": "Ant System: Optimization by a colony of cooperating agents", "note": "Dorigo, M., Maniezzo, V. & Colorni, A. (1996), IEEE Trans. SMC-B 26(1), 29–41 — 개미 군집 최적화"},
                {"title": "The Problem of the Random Walk", "note": "Pearson, K. (1905), Nature 72, 294 — 무작위 걷기"},
                {"title": "Vehicles: Experiments in Synthetic Psychology", "note": "Braitenberg, V. (1984), MIT Press — 센서 두 개 조향"},
                {"title": "Three.js UnrealBloomPass", "note": "빛 번짐 구현, MIT License"}]}

if __name__ == "__main__":
    for c in CHAPTERS:
        with open(os.path.join(ROOT, c["slug"] + ".html"), "w", encoding="utf-8") as f: f.write(page(c))
        print("wrote", c["slug"] + ".html")
    os.makedirs(os.path.join(ROOT, "python", "notebooks"), exist_ok=True); os.makedirs(os.path.join(ROOT, "worksheet"), exist_ok=True)
    for c in CHAPTERS:
        nb = c["py"].replace(".py", ".ipynb")
        with open(os.path.join(ROOT, "python", "notebooks", nb), "w", encoding="utf-8") as f: json.dump(notebook(c), f, ensure_ascii=False, indent=1)
        with open(os.path.join(ROOT, "worksheet", c["slug"] + ".html"), "w", encoding="utf-8") as f: f.write(worksheet(c))
    print("wrote notebooks, worksheets")
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "ontology.json"), "w", encoding="utf-8") as f: json.dump(ontology(), f, ensure_ascii=False, indent=1)
    print("wrote data/ontology.json")


# ── 첫 화면 (index.html) ─────────────────────────────────────────────
def exists(p): return os.path.exists(os.path.join(ROOT, p))

REFS = [   # 참고 학습: adminmrobo.github.io 연구실 해설과 ahnboat.xyz (기준: ahnboat_lab_cover_status 목록 2026-12-19 20:58 KST)
    (1, "확률해석 교실 05 · √t 법칙과 이차변동", "https://adminmrobo.github.io/Stochastic_labs/05_sqrt_t_quadratic_variation.html", "무작위 걷기의 √n을 브라운 운동의 √t 법칙으로 더 깊이"),
    (1, "확률해석 교실 04 · 브라운 운동", "https://adminmrobo.github.io/Stochastic_labs/04_brownian_motion.html", "동전 걸음을 끝없이 잘게 쪼개면 생기는 움직임"),
    (2, "확률분포 딕셔너리 · 지수분포", "https://adminmrobo.github.io/probability_distribution_dictionary/", "같은 비율로 줄어드는 지수 감소가 확률분포로 나타날 때"),
    (3, "좌표 첫걸음 3장 · 극좌표", "https://adminmrobo.github.io/hello_space_lab/03_polar.html", "거리와 방향을 cos·sin으로 좌표로 바꾸기 — 더듬이 끝 계산의 바탕"),
    (4, "하루의 실험실 EP.10 · 강화학습 다섯 장면", "https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/", "보상만으로 길을 배울 때 생기는 탐색과 활용의 균형"),
    (4, "얼굴 알아맞히기 게임 · 소프트맥스", "https://adminmrobo.github.io/cnn_face_game_lab/", "점수를 확률로 바꾸는 소프트맥스 — 갈림길 확률과 같은 생각"),
    (6, "그릴 수 있는 등비급수", "https://adminmrobo.github.io/polygon_series_lab/", "정다각형 속 나선으로 보는 등비급수와 수렴"),
    (6, "블록체인 3장 · 비트코인 (반감기)", "https://adminmrobo.github.io/blockchain_finance_ch03/", "보상이 4년마다 반으로 → 총 발행량이 등비급수로 정해지는 예"),
    (7, "큐브 교실 12 · IDA*와 패턴 데이터베이스", "https://adminmrobo.github.io/ai_cube_lab/12_ida_star_pdb.html", "경우의 수가 폭발할 때 다 재지 않고 똑똑하게 찾는 법"),
    (7, "큐브 교실 01 · 조각 26개와 4천3백경 가지", "https://adminmrobo.github.io/ai_cube_lab/01_cube_anatomy.html", "팩토리얼로 세는 경우의 수가 얼마나 커지는지"),
    (7, "굽은 지구 구조 작전 · 최단 거리", "https://adminmrobo.github.io/curved_space_lab/", "공 위에서의 가장 짧은 길 — 최단 경로의 또 다른 얼굴"),
]
SERIES_LINKS = [("1편 해파리", "https://adminmrobo.github.io/creature_math_01_jellyfish/"), ("2편 슬라임", "https://adminmrobo.github.io/creature_math_02_slime/"),
                ("3편 아메바", "https://adminmrobo.github.io/creature_math_03_amoeba/"), ("4편 바이러스", "https://github.com/adminmrobo/creature_math_04_virus"),
                ("5편 반딧불이", "https://github.com/adminmrobo/creature_math_05_firefly"), ("6편 개미", None),
                ("7편 찌르레기", "https://github.com/adminmrobo/creature_math_07_starling"), ("8편 뱀", "https://github.com/adminmrobo/creature_math_08_snake"),
                ("9편 문어", "https://github.com/adminmrobo/creature_math_09_octopus")]

def index_page():
    head = open(os.path.join(ROOT, "build", "index_head.html"), encoding="utf-8").read()
    cover = ("img/cover_ant.webp", "연구실 식구 CHIBI 표지: 하얀 연구실 바닥 위 개미집에서 개미 봇들이 빛나는 냄새 길을 따라 먹이까지 줄지어 간다. 하루는 쪼그려 앉아 감탄하고, 시아는 돋보기로 갈림길을 보고, 모아는 작은 다리를 놓고, 박사가 가리키고, 주판봇은 주판을 튕기고, 초파리는 개미 줄에 끼어 같이 걷는다") \
        if exists("img/cover_ant.webp") else PREVIEWS["one"]
    toc = toc_cards()
    ws = " · ".join(f'<a href="worksheet/{c["slug"]}.html">{c["num"]}장</a>' for c in CHAPTERS)
    kg = "\n".join(f'<dt>{E(a)}</dt><dd>{E(b)} <a href="{c["slug"]}.html">({c["num"]}장)</a></dd>' for c in CHAPTERS for a, b in c["kg"])
    gallery = [("haru", "1·2장 무작위 걷기와 증발", "정찰 개미 봇이 집에서 나와 제멋대로 걷습니다. 지나간 자리의 빛은 1초마다 10%씩 흐려집니다."),
               ("sia", "3·4장 더듬이와 갈림길", "두 더듬이로 양쪽 길의 냄새를 비교하고, 진한 길을 더 자주(늘은 아니게) 고릅니다."),
               ("moa", "5·6장 두 다리와 균형", "같은 시간에 더 자주 오가는 짧은 다리에 냄새가 쌓여 무리가 모입니다. 쌓임과 날아감이 맞서는 높이에서 멈춥니다."),
               ("route", "7장 여러 곳을 도는 가장 짧은 길", "18만 가지를 다 재지 않고, 개미 열 마리가 170번 걸어 보고 가장 짧은 한 바퀴를 찾습니다.")]
    gal = ""
    if all(exists(SCENES[k][0]) for k, _, _ in gallery):
        gal = '<h2>개미 봇 개발 및 테스트 과정</h2>\n  <div class="cast">' + "".join(
            f'<figure><img src="{SCENES[k][0]}" alt="{E(SCENES[k][1])}" loading="lazy"><figcaption><b>{E(t)}</b> — {E(d)}</figcaption></figure>' for k, t, d in gallery) + "</div>"
    vid = ""
    if exists("video/ant_build.mp4"):
        vid += """<h2>영상 — 코드 한 줄마다 완성되는 개미 무리 (40초)</h2>
  <video src="video/ant_build.mp4" poster="video/poster.webp" controls playsinline preload="none" style="width:100%;max-width:400px;display:block;margin:0 auto;border-radius:14px;border:1px solid var(--line)" aria-label="코드가 한 줄씩 늘어날 때마다 개미 무리가 무작위 걷기, 증발, 더듬이, 확률 선택, 짧은 길, 균형, 최단 경로 순서로 완성되는 40초 영상"></video>
  <p style="font-size:13px;color:var(--sub);text-align:center">화면 아래 코드는 장별 요약 코드입니다. 실제 계산은 <a href="js/ant-core.js">ant-core.js</a>와 장마다 실린 파이썬 코드에 있습니다. 영상은 <a href="video/render.html">video/render.html</a>로 한 장면씩 그렸습니다.</p>"""
    if exists("video/ng_fruitfly.mp4") and exists("video/cinematic_16x9.mp4"):
        vid += """
  <h2>영상 모음</h2>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px">
    <figure style="margin:0"><video src="video/ng_fruitfly.mp4" controls playsinline preload="none" style="width:100%;border-radius:12px;border:1px solid var(--line)" aria-label="초파리의 NG 모음 30초: 가로세로 따로 뽑기, 같은 양 빼기, 왼쪽 오른쪽 뒤바꾸기, 진한 쪽만 고르기, 그리고 고친 모습"></video><figcaption style="font-size:13px;color:var(--sub)"><b>초파리의 NG 모음</b> (30초) — AI가 자주 빠뜨리는 한 줄과 고친 모습</figcaption></figure>
    <figure style="margin:0;grid-column:span 2"><video src="video/cinematic_16x9.mp4" controls playsinline preload="none" style="width:100%;border-radius:12px;border:1px solid var(--line)" aria-label="가로 30초 시네마틱: 숫자와 자모로 만든 개미 300마리가 냄새 길을 만드는 모습"></video><figcaption style="font-size:13px;color:var(--sub)"><b>가로 시네마틱</b> (16:9, 30초) — 길이 없던 바닥에 길이 생기기까지</figcaption></figure>
  </div>"""
    if exists("video/shorts/short_ch1.mp4"):
        vid += '\n  <p style="font-size:14px;margin-top:12px">장별 15초 쇼츠: ' + " · ".join(f'<a href="video/shorts/short_ch{k}.mp4">{k}장</a>' for k in range(1, 8)) + ' (각 장 페이지 실험 아래에도 있습니다)</p>'
    refs = "".join(f'<tr><td>{n}장</td><td><a href="{u}">{E(t)}</a></td><td>{E(why)}</td></tr>' for n, t, u, why in REFS)
    series = " · ".join(f'<a href="{u}">{E(t)}</a>' if u else f'<b>{E(t)}</b>' for t, u in SERIES_LINKS)
    return head + f"""</style>
</head>
<body>
<main>
  <div class="tag">creature_math_06 · 개미 · 생물 수학 시리즈 6편</div>
  <h1>{SERIES}</h1>
  <p class="by">글 · 안상선 ((주)M-Robo 대표)</p>

  <a class="hero" href="playground.html"><img src="{cover[0]}" alt="{E(cover[1])}"></a>

  <div class="cta">
    <a class="main" href="playground.html">3D 놀이터 열기</a>
    <a class="sub" href="playground.html?bridge=1">두 갈래 다리로 열기</a>
    <a class="sub" href="https://github.com/{REPO}">저장소 보기</a>
  </div>

  <p>이 개미는 머리 ㅇ, 가슴 ㅁ, 배 ㅎ, 다리 ㅣ로 되어 있고, 개미가 남긴 냄새 길은 진하기를 뜻하는 숫자 0~9로 바닥에 찍힙니다. 처음엔 아무 데로나 흩어지던 개미들이 먹이를 찾으면 냄새를 남기고, 냄새가 진한 길을 더 자주 고르고, 그 길이 더 진해지면서 어느새 집과 먹이 사이에 짧은 길이 하나 생깁니다. 대장 개미는 없습니다. 이 모두가 몇 줄의 수학으로 계산됩니다.</p>

  <div class="three" style="border:1px solid var(--line);background:#f6f8fb;border-radius:14px;padding:18px 20px;margin:20px 0">
    <h3 style="margin:0 0 8px;font-size:15px">처음 오신 분께 — 이 연구실을 3줄로</h3>
    <ol style="margin:0;padding-left:20px">
      <li><b>무엇을:</b> 숫자와 한글 자모로 만든 개미 무리가 대장 없이 짧은 길을 찾아내는 원리를 일곱 장으로 나눠 봅니다.</li>
      <li><b>왜 중요한가:</b> 무작위 걷기, 지수 감소, 삼각함수, 확률, 되먹임, 등비급수, 경우의 수 — 계산 과학과 인공지능의 기본 도구가 모두 들어 있습니다.</li>
      <li><b>현장에서는:</b> 택배 배송 경로, 통신망 경로 찾기, 강화 학습, 추천 시스템, 약물 투여 간격 계산에서 같은 계산을 씁니다.</li>
    </ol>
    <p style="font-size:13px;color:var(--sub);margin:8px 0 0">코드와 수식을 몰라도 됩니다. 장마다 그림 → 움직이는 실험 → 숫자 한 번 → 파이썬 코드(접기) → 그 코드를 만드는 프롬프트 순서로 갑니다.</p>
  </div>

  <h2 id="toc">목차 — 개미 무리 속 수학 일곱 가지</h2>
  <p class="toc-lead">그림 한 장으로 미리 보는 일곱 장입니다. 카드를 누르면 그 장으로 갑니다. 큰 얼굴은 그 장에서 박사와 함께 묻고 답하는 조수입니다.</p>
  <div class="toc-grid">
    {toc}
    <a class="more" href="practice/"><img src="img/preview_many.webp" alt="" loading="lazy"><b>마지막 장 · 실전 연습장</b><span>물류 센터 · 로봇 탐사대 · 놀이공원 동선 관리실에서 일곱 가지를 섞어 푸는 미션 9개</span></a>
    <a class="more" href="playground.html"><img src="img/preview_zoom.webp" alt="" loading="lazy"><b>3D 놀이터</b><span>일곱 가지를 한꺼번에 바꿔 보기</span></a>
  </div>
  <div class="toc-more">
    <div class="more"><b>수업 자료</b><span>인쇄용 활동지 {ws} · <a href="https://github.com/{REPO}/tree/main/python/notebooks">Colab 노트북</a> · <a href="python/check_ai.py">AI 코드 검사기</a></span></div>
  </div>
  {vid}

  {gal}

  <h2 id="more">참고 학습 — 함께 읽으면 좋은 글</h2>
  <p style="font-size:14px;color:var(--sub);margin:0 0 8px">같은 연구실의 다른 해설 가운데, 이 편의 장과 이어지는 글을 골랐습니다(목록 기준 2026-12-19).</p>
  <table class="refs">
    <tr><th>장</th><th>글</th><th>이어지는 점</th></tr>{refs}
  </table>
  <p style="font-size:14px;margin-top:10px"><b>더 보기</b>: <a href="https://adminmrobo.github.io/">adminmrobo.github.io 전체 해설</a> · <a href="https://ahnboat.xyz/articlestudy/">ahnboat.xyz 글 모음 (Article &amp; Study)</a></p>

  <h2>연구실 식구</h2>
  <div class="crew">
    <div><img src="img/cast/doctor.png" alt="박사: 안경을 쓴 흰 가운의 연구실 책임자" width="96" height="96"><b>박사</b><span>연구실 책임자이자 친절한 선생님. 장마다 질문으로 문을 엽니다.</span></div>
    <div><img src="img/cast/jupanbot.png" alt="주판봇: 모니터 얼굴에 주판 몸을 가진 로봇" width="96" height="96"><b>주판봇</b><span>계산은 빠르지만 성급하게 확신합니다. 'AI가 낸 결과'를 맡습니다.</span></div>
    <div><img src="img/cast/fruitfly.png" alt="초파리: 빨간 눈의 픽셀 초파리" width="96" height="96"><b>초파리</b><span>의심이 많습니다. "이걸 눌러 봐"로 실험을 망가뜨려 원리를 드러냅니다.</span></div>
    <div><img src="img/cast/haru.png" alt="하루: 분홍 머리 조수" width="96" height="96"><b>하루</b><span>조수. 실험을 먼저 돌려 보고 숫자를 보고합니다.</span></div>
    <div><img src="img/cast/sia.png" alt="시아: 검은 긴 머리 조수" width="96" height="96"><b>시아</b><span>조수. 수식이 낯선 분 대신 '왜'를 묻습니다.</span></div>
    <div><img src="img/cast/moa.png" alt="모아: 밝은 갈색 머리 조수" width="96" height="96"><b>모아</b><span>조수. 일상의 예로 바꿔 말해 줍니다.</span></div>
  </div>

  <h2>실제 놀이터 화면</h2>
  <div class="cast">
    <figure><a href="playground.html?zoom=1"><img src="img/preview_zoom.webp" alt="{E(PREVIEWS['zoom'][1])}" loading="lazy"></a><figcaption><b>가까이 보기</b> — 개미는 자모, 냄새 길은 숫자입니다.</figcaption></figure>
    <figure><a href="playground.html?bridge=1"><img src="img/preview_bridge.webp" alt="{E(PREVIEWS['bridge'][1])}" loading="lazy"></a><figcaption><b>두 갈래 다리</b> — 처음엔 반반, 곧 짧은 틈으로 모입니다.</figcaption></figure>
  </div>

  <section id="kg" style="margin-top:36px">
    <h2>지식 색인</h2>
    <dl style="display:grid;grid-template-columns:max-content 1fr;gap:4px 14px;font-size:14px">{kg}</dl>
  </section>
  <section id="export" style="margin-top:28px">
    <h2>꾸러미 (온톨로지·서지)</h2>
    <p style="font-size:14px">장·개념·관계(무작위 걷기 → 확률 선택, 지수 감소 → 등비급수, 확률 선택·증발·되먹임 → 개미 군집 최적화 등)와 참고 문헌을 JSON 하나로 묶었습니다. <a href="data/ontology.json" download>ontology.json 받기</a></p>
  </section>

  <p style="font-size:14px;margin-top:28px">생물 수학 시리즈: {series}</p>

  <footer>
    글 · 안상선 (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표 · <a href="https://ahnboat.xyz/">ahnboat.xyz</a><br>
    creature_math_06_ant · 엔진 <a href="js/ant-core.js">ant-core.js</a> · 그리기 Three.js (MIT)
  </footer>
</main>
</body>
</html>
"""

if __name__ == "__main__":
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f: f.write(index_page())
    import blueprint; blueprint.inject(ROOT)   # 첫 화면 설계도 + 부품별 수학 원리 카드(build/blueprint_conf.py)
    print("wrote index.html")
