# -*- coding: utf-8 -*-
"""개미 봇 설계도 설정(공통 틀 build/blueprint.py가 읽음). 부품 k번 = k장."""
import math, random
from blueprint import INK, LINE, AMB, COR, LIL, GRN, CYN, BG, arrow, dim, rep

CONF = dict(
    creature="개미 봇", code="AN-06", view="평면도", scale="1 : 2 (놀이용 값)", date="2026-12-21",
    designer="haru", reviewer="doctor", helper="bot",
    note="하루가 위에서 내려다보고 그린 평면도입니다. 숫자는 놀이터와 같은 값입니다. 부품 번호를 누르면 아래 원리 카드로, 카드를 누르면 그 장으로 갑니다.",
    parts=[
        ("정찰 걸음", "n걸음 뒤 보통 거리 ≈ √n", "아무 방향으로 걸어도 조금씩 멀어짐", "walk", (262, 470)),
        ("냄새 꼬리", "τ(t) = τ₀ × 0.9^t", "1초마다 남은 냄새의 10%가 날아감", "decay", (290, 300)),
        ("더듬이 두 개", "끝 = (x + s cos(h ± θ), z + s sin(h ± θ))", "두 끝 냄새를 비교해 진한 쪽으로", "antenna", (588, 250)),
        ("갈림길 판단기", "p(A) = (k + τA)^α ÷ 합", "진한 길을 자주, 옅은 길도 가끔", "fork", (650, 170)),
        ("되먹임 다리", "τ ← 0.9τ + 지나간 개미 수 ÷ 길이", "짧은 다리에 냄새가 더 빨리 쌓임", "feedback", (480, 470)),
        ("냄새 균형 계기", "τ → Δ ÷ ρ", "더하고 날아가다 Δ ÷ ρ에서 멈춤", "series", (660, 370)),
        ("길 찾기 지도", "가짓수 = (n − 1)! ÷ 2", "다 잴 수 없으니 냄새로 좁힘", "route", (330, 150)),
    ],
)

def drawing():
    # 개미(머리가 오른쪽): 배 · 가슴 · 머리, 다리 6개, 더듬이 2개
    body = (f'<ellipse cx="400" cy="300" rx="62" ry="40" fill="rgba(159,224,255,.10)" stroke="{INK}" stroke-width="2.2"/>'
            f'<ellipse cx="492" cy="300" rx="30" ry="20" fill="rgba(159,224,255,.10)" stroke="{INK}" stroke-width="2.2"/>'
            f'<ellipse cx="552" cy="300" rx="26" ry="24" fill="rgba(159,224,255,.10)" stroke="{INK}" stroke-width="2.2"/>'
            + "".join(f'<path d="M{365 + k * 22} {300 - 38 * math.sqrt(max(0, 1 - ((365 + k * 22 - 400) / 62) ** 2)):.0f} v{38 * 2 * math.sqrt(max(0, 1 - ((365 + k * 22 - 400) / 62) ** 2)):.0f}" stroke="{CYN}" stroke-dasharray="2 4"/>' for k in range(4))
            + f'<circle cx="566" cy="288" r="4" fill="#fff"/><circle cx="566" cy="312" r="4" fill="#fff"/>')
    legs = ""
    for k, x in enumerate((476, 492, 508)):
        for s in (-1, 1):
            legs += (f'<g><path d="M{x} {300 + s * 16} l{-30 + k * 22} {s * 42} l{-16 + k * 12} {s * 30}" fill="none" stroke="{INK}" stroke-width="2"/>'
                     f'<animateTransform attributeName="transform" type="rotate" values="{-6 * s} {x} 300;{6 * s} {x} 300;{-6 * s} {x} 300" {rep(".8s", f"-{(k + (s > 0)) % 2 * .4:.1f}s")}/></g>')
    ants = (f'<g><path d="M572 286 Q585 262 590 250" fill="none" stroke="{LIL}" stroke-width="2.4"/><circle cx="590" cy="250" r="4" fill="{AMB}"/>'
            f'<path d="M572 314 Q585 338 590 350" fill="none" stroke="{LIL}" stroke-width="2.4"/><circle cx="590" cy="350" r="4" fill="#fff" opacity=".6"/>'
            f'<animateTransform attributeName="transform" type="rotate" values="0 552 300;-6 552 300;0 552 300" {rep("2s")}/></g>'
            f'<path d="M552 300 L612 300" stroke="{LINE}" stroke-dasharray="3 4" opacity=".6"/><path d="M590 300 A38 38 0 0 0 583 278" fill="none" stroke="{AMB}"/><text x="602" y="290" font-size="12" fill="{AMB}">θ</text>')
    # 냄새 꼬리: 뒤로 갈수록 옅어지는 점(0.9배씩)
    trail = "".join(f'<circle cx="{330 - k * 16}" cy="300" r="6" fill="{AMB}" opacity="{.9 ** (k * 2.2):.2f}"/>' for k in range(6))
    # 정찰 걸음(왼쪽 아래)
    rnd = random.Random(5); x, y = 262, 470; pts = [(x, y)]
    for _ in range(34):
        a = rnd.uniform(0, 2 * math.pi); x = min(360, max(225, x + 12 * math.cos(a))); y = min(560, max(420, y + 12 * math.sin(a))); pts.append((x, y))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    walk = (f'<rect x="254" y="462" width="16" height="16" fill="{GRN}"/><path d="{d}" fill="none" stroke="{CYN}" stroke-width="1.4" opacity=".6"/>'
            f'<circle r="5" fill="{AMB}"><animateMotion {rep("8s")} path="{d}"/></circle>')
    # 되먹임 다리(아래 가운데): 짧은 다리 / 긴 다리
    fb = (f'<circle cx="410" cy="500" r="8" fill="{GRN}"/><circle cx="560" cy="500" r="8" fill="{AMB}"/>'
          f'<path d="M418 500 Q485 470 552 500" fill="none" stroke="{AMB}" stroke-width="5"><animate attributeName="stroke-width" values="2;7;7" {rep("5s")}/></path>'
          f'<path d="M418 500 Q485 580 552 500" fill="none" stroke="{CYN}" stroke-width="3"><animate attributeName="stroke-width" values="3;1;1" {rep("5s")}/></path>'
          + "".join(f'<circle r="3.5" fill="#fff"><animateMotion {rep("1.8s", f"-{k * .6:.1f}s")} path="M418 500 Q485 470 552 500"/></circle>' for k in range(3))
          + f'<text x="485" y="465" font-size="12" fill="{AMB}" text-anchor="middle">짧은 다리</text><text x="485" y="560" font-size="12" fill="{CYN}" text-anchor="middle">긴 다리</text>')
    # 갈림길 판단기(오른쪽 위)
    fork = (f'<rect x="604" y="118" width="116" height="100" rx="8" fill="none" stroke="{LINE}" stroke-dasharray="4 4"/>'
            f'<path d="M612 170 H650 L712 132" fill="none" stroke="{AMB}" stroke-width="5" opacity=".75"/><path d="M650 170 L712 208" fill="none" stroke="{AMB}" stroke-width="2" opacity=".55"/>'
            f'<circle r="4" fill="#fff"><animateMotion {rep("2s")} path="M612 170 H650 L712 132"/></circle><text x="690" y="132" font-size="12" fill="{AMB}">0.8</text><text x="690" y="214" font-size="12" fill="{LINE}">0.2</text>')
    # 냄새 균형 계기(오른쪽 가운데)
    bars = "".join(f'<rect x="{610 + k * 13}" y="{430 - 70 * (1 - .9 ** (k * 3 + 1)):.1f}" width="9" height="{70 * (1 - .9 ** (k * 3 + 1)):.1f}" fill="{CYN}"/>' for k in range(8))
    bal = (f'<rect x="604" y="330" width="116" height="110" rx="8" fill="none" stroke="{LINE}" stroke-dasharray="4 4"/>{bars}'
           f'<line x1="608" y1="360" x2="716" y2="360" stroke="{AMB}" stroke-dasharray="3 3"/><text x="714" y="354" font-size="12" fill="{AMB}" text-anchor="end">Δ ÷ ρ = 10</text>')
    # 길 찾기 지도(위 왼쪽)
    P = [(260, 150), (290, 118), (340, 110), (390, 126), (410, 160), (380, 190), (330, 196), (285, 186)]
    rt = "M" + " L".join(f"{a} {b}" for a, b in P) + " Z"
    route = (f'<path d="{rt}" fill="none" stroke="{AMB}" stroke-width="2" stroke-dasharray="420" stroke-dashoffset="420"><animate attributeName="stroke-dashoffset" values="420;0;0" keyTimes="0;.7;1" {rep("4s")}/></path>'
             + "".join(f'<circle cx="{a}" cy="{b}" r="4" fill="{CYN}"/>' for a, b in P) + f'<rect x="254" y="144" width="12" height="12" fill="{GRN}"/>')
    dims = dim(338, 376, 578, 376, "몸길이 1.00", 1, 13)
    return trail + legs + body + ants + walk + fb + fork + bal + route + dims
