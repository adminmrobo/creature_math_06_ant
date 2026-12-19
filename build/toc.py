# 첫 화면 목차 카드: 장마다 미니 인포그래픽 + 그 장을 이끄는 조수 얼굴
from html import escape as E
from chapters import CAST, CHAPTERS

GUIDE = {1: "haru", 2: "moa", 3: "sia", 4: "haru", 5: "moa", 6: "sia", 7: "haru"}   # 장 대화에서 박사와 묻고 답하는 조수
G, GD, A, C, B, S = "#e0a060", "#b5651d", "#2e9d6a", "#e2577f", "#2f7fb8", "#5b6878"


def t(x, y, s, size=12, col=GD, anchor="middle", w="700"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{w}">{s}</text>'


def arrow(i, col):
    return f'<defs><marker id="ar{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5 0 10z" fill="{col}"/></marker></defs>'


def ant(x, y, k=1.0, col=GD):   # 글자 개미 (ㅎ ㅁ ㅇ)
    return t(x - 9 * k, y + 4, "ㅎ", int(13 * k), col) + t(x, y + 4, "ㅁ", int(10 * k), col) + t(x + 8 * k, y + 4, "ㅇ", int(9 * k), col)


def art(n):
    if n == 1:   # 무작위 걷기: 구불구불 경로와 √n 원
        return (f'<circle cx="120" cy="54" r="40" fill="none" stroke="{G}" stroke-dasharray="4 4" stroke-width="2"/>'
                f'<path d="M120 54l10-8-4 14 14 2-6-16 12-6 4 14 10-4-2-16" fill="none" stroke="{B}" stroke-width="2"/>'
                f'<path d="M120 54l-12 4-2-14-14 6 4 16-16 8" fill="none" stroke="{C}" stroke-width="2"/>'
                f'<rect x="113" y="47" width="14" height="14" rx="3" fill="#8a6fd1"/>' + t(120, 110, "100걸음 → 거리 √100 = 10"))
    if n == 2:   # 증발: 숫자가 9,8,7… 흐려짐
        out = "".join(f'<text x="{24 + i * 22}" y="{58 - 18 * __import__("math").sin(i / 2.2)}" font-size="16" font-weight="700" fill="{C}" opacity="{0.9 ** (i * 2.2):.2f}">{max(0, 9 - i)}</text>' for i in range(10))
        return out + t(120, 110, "1초마다 × 0.9 · 반감기 6.6초")
    if n == 3:   # 더듬이 두 개
        return (f'<path d="M20 84 C80 80 120 40 220 30" fill="none" stroke="#f3c6d3" stroke-width="16" stroke-linecap="round"/>'
                + f'<line x1="104" y1="64" x2="132" y2="42" stroke="{B}" stroke-width="2"/><circle cx="132" cy="42" r="4" fill="{B}"/>'
                + f'<line x1="104" y1="64" x2="136" y2="72" stroke="{C}" stroke-width="2"/><circle cx="136" cy="72" r="4" fill="{C}"/>'
                + ant(92, 62) + t(120, 110, "끝 = (x + s·cos(h ± θ), …)"))
    if n == 4:   # 갈림길 확률
        return (f'<path d="M120 100 L120 62 L60 18" fill="none" stroke="#f3c6d3" stroke-width="16" stroke-linejoin="round"/><path d="M120 62 L180 18" fill="none" stroke="#f3c6d3" stroke-width="6"/>'
                + t(66, 52, "0.8", 15, C) + t(176, 52, "0.2", 15, S) + ant(120, 84, 0.9) + t(120, 116, "16 ÷ (16 + 4) = 0.8"))
    if n == 5:   # 두 다리
        return (f'<rect x="18" y="44" width="22" height="20" rx="5" fill="#8a6fd1"/><rect x="200" y="44" width="22" height="20" rx="5" fill="{A}"/>'
                f'<path d="M40 50 C90 14 150 14 200 50" fill="none" stroke="{C}" stroke-width="7"/>'
                f'<path d="M40 60 C60 104 180 104 200 60" fill="none" stroke="#f3c6d3" stroke-width="2.5"/>'
                + t(120, 30, "짧은 길", 11, C) + t(120, 112, "냄새 → 더 고름 → 더 쌓임"))
    if n == 6:   # 균형: 10으로 다가가는 곡선
        return (f'<line x1="24" y1="22" x2="220" y2="22" stroke="{G}" stroke-dasharray="4 4" stroke-width="2"/>'
                f'<path d="M24 92 C60 50 110 30 220 24" fill="none" stroke="{B}" stroke-width="3"/>'
                + t(206, 16, "10", 11, GD) + t(120, 112, "1 + 0.9 + 0.81 + … = 10"))
    if n == 7:   # 최단 경로
        pts = [(30, 70), (56, 24), (96, 14), (130, 44), (168, 16), (206, 40), (190, 86), (130, 94), (80, 92)]
        path = "M" + " L".join(f"{x} {y}" for x, y in pts) + " Z"
        return (f'<path d="{path}" fill="none" stroke="#f3c6d3" stroke-width="7" stroke-linejoin="round"/><path d="{path}" fill="none" stroke="{S}" stroke-width="1.2" stroke-dasharray="4 3"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{A}"/>' for x, y in pts[1:]) + f'<rect x="23" y="63" width="14" height="14" rx="3" fill="#8a6fd1"/>'
                + t(120, 114, "9! ÷ 2 = 181,440가지 → 170번에"))


def cards():
    out = []
    for c in CHAPTERS:
        q, _, concept = c["title"].partition(" — ")
        g = GUIDE[c["num"]]
        faces = "".join(f'<img src="{CAST[k][1]}" alt="{CAST[k][0]}" title="{CAST[k][0]}" width="26" height="26">' for k in ("doctor", g, "bot", "fly"))
        out.append(
            f'<a class="toc-card" href="{c["slug"]}.html">'
            f'<div class="art"><svg viewBox="0 0 240 120" role="img" aria-label="{E(concept)} 미리보기 그림">{art(c["num"])}</svg><span class="no">{c["num"]}</span></div>'
            f'<div class="body"><div class="q">{E(q)}</div><div class="concept">{E(concept)}</div>'
            f'<div class="who"><img class="guide" src="{CAST[g][1]}" alt="" width="40" height="40"><span><b>{CAST[g][0]}</b>와 함께</span><span class="faces">{faces}</span></div></div></a>')
    return "\n    ".join(out)
