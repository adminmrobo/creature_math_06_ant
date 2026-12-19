# -*- coding: utf-8 -*-
"""AI가 만든 코드 검사기 — 장 페이지의 프롬프트로 AI가 만든 코드를 실행해, 출력 숫자가 기준값과 맞는지 확인합니다.

사용법:
    python check_ai.py ch05 ai_bridge.py

- AI 코드를 따로 만든 빈 폴더에서 실행하고(최대 120초), 화면에 찍힌 숫자를 모읍니다.
- 기준값(이 저장소의 python/ch0N_*.py가 낸 값)이 출력에 있는지 허용 오차 안에서 찾습니다.
- '흔한 실수 신호'에 해당하는 숫자가 보이면 따로 알려 줍니다.
- 결과는 판정을 돕는 참고입니다. 출력 형식이 다르면 숫자를 못 찾을 수 있으니, 이상하면 출력을 직접 읽어 보세요.
"""
import os, re, shutil, subprocess, sys, tempfile

# 장별 기준값: (설명, 값, 허용 오차)
EXPECT = {
    "ch01": [("100걸음 제곱 평균 거리 (√100)", 10.0, 0.25), ("4걸음 (√4)", 2.0, 0.08), ("100걸음 보통 거리 이론값", 8.862, 0.01)],
    "ch02": [("10초 뒤 0.9^10", 0.3487, 0.0005), ("30초 뒤", 0.0424, 0.0005), ("반감기", 6.579, 0.002)],
    "ch03": [("왼쪽 끝 가로", 0.983, 0.002), ("왼쪽 끝 세로", 0.688, 0.002), ("90도 왼쪽 끝 가로", -0.688, 0.002)],
    "ch04": [("k=1, α=2", 0.8, 0.001), ("k=1, α=1", 0.667, 0.001), ("k=0, α=2", 0.9, 0.001)],
    "ch05": [("2회 확률", 0.746, 0.002), ("3회 확률", 0.892, 0.002), ("5회 확률", 0.974, 0.002), ("30회 뒤 짧은 길 냄새", 95.2, 0.2)],
    "ch06": [("2초 값", 1.9, 0.001), ("10초 값", 6.513, 0.002), ("끝값 Δ ÷ ρ", 10.0, 0.01), ("증발 있을 때 새 길 확률", 0.982, 0.002)],
    "ch07": [("10곳 가짓수", 181440, 0), ("5곳 가짓수", 12, 0), ("가장 짧은 한 바퀴", 50.68, 0.01)],
}
# 흔한 실수 신호: (설명, 판정 함수(숫자 목록) → 참이면 경고)
FLAGS = {
    "ch01": [("100걸음 거리가 8.2 근처 → 가로·세로를 따로 −1~1에서 뽑았을 수 있음", lambda xs: any(abs(x - 8.16) < 0.2 for x in xs) and not any(abs(x - 10) < 0.25 for x in xs))],
    "ch02": [("10초 뒤 0 → 비율이 아니라 같은 양을 뺐을 수 있음", lambda xs: not any(abs(x - 0.3487) < 5e-4 for x in xs))],
    "ch03": [("90도일 때 가로가 0.983 → 머리 방향 h를 빼먹었을 수 있음", lambda xs: not any(abs(x + 0.688) < 2e-3 for x in xs))],
    "ch04": [("0.800 대신 0.900 → k를 빼먹었을 수 있음", lambda xs: any(abs(x - 0.9) < 1e-3 for x in xs) and not any(abs(x - 0.8) < 1e-3 for x in xs))],
    "ch05": [("확률이 0.5에 머묾 → 길이로 나누지 않았을 수 있음", lambda xs: not any(abs(x - 0.746) < 2e-3 for x in xs))],
    "ch06": [("끝값이 9 또는 0.91 → 순서나 공식이 바뀌었을 수 있음", lambda xs: (any(abs(x - 0.909) < 2e-3 for x in xs) or any(abs(x - 9.0) < 1e-3 for x in xs)) and not any(abs(x - 10) < 0.01 for x in xs))],
    "ch07": [("가짓수 3,628,800 → n!로 셌을 수 있음 (출발점·방향 중복)", lambda xs: 3628800 in xs)],
}

def numbers(text):
    return [float(m) for m in re.findall(r"-?\d+(?:\.\d+)?", text.replace(",", ""))]

def main():
    if len(sys.argv) != 3 or sys.argv[1] not in EXPECT:
        print(__doc__); print("장 이름:", ", ".join(EXPECT)); sys.exit(1)
    ch, code = sys.argv[1], os.path.abspath(sys.argv[2])
    d = tempfile.mkdtemp(); shutil.copy(code, d)
    try:
        r = subprocess.run([sys.executable, os.path.basename(code)], cwd=d, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        print("✗ 120초 안에 끝나지 않았습니다. 그래프 창(plt.show)을 띄우는 코드라면 닫거나 저장만 하게 바꿔 보세요."); sys.exit(2)
    out = r.stdout
    print("── AI 코드 출력 ──────────────"); print(out.strip() or "(출력 없음)")
    if r.returncode:
        print("── 오류 ──"); print(r.stderr.strip()[-800:])
    xs = numbers(out)
    print("── 기준값 대조 ──────────────")
    ok = 0
    for label, val, tol in EXPECT[ch]:
        hit = any(abs(x - val) <= tol + 1e-12 for x in xs)
        ok += hit
        print(f"{'✓' if hit else '✗'} {label}: 기준 {val}" + ("" if hit else "  ← 출력에서 찾지 못함"))
    for label, f in FLAGS.get(ch, []):
        if f(xs): print("⚠", label)
    print(f"── {ok}/{len(EXPECT[ch])} 일치 ──")
    print("숫자가 다르면 장 페이지의 'AI 판단 코너'에서 무엇을 빼먹었는지 찾아보세요.")

if __name__ == "__main__":
    main()
