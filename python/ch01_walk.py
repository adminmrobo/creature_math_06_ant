# 1장 무작위 걷기 — 길을 모르는 정찰 개미는 아무 방향으로나 한 걸음씩 간다. n걸음 뒤 거리는 약 √n
# 실행: python ch01_walk.py  →  ch01_walk.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

rng = np.random.default_rng(6)
ANTS, N = 4000, 400
ang = rng.random((ANTS, N)) * 2 * np.pi                 # 걸음마다 아무 방향 (0 ~ 360도)
x = np.cumsum(np.cos(ang), axis=1); z = np.cumsum(np.sin(ang), axis=1)
d = np.hypot(x, z)                                       # 집(0, 0)에서 떨어진 거리
for n in (1, 4, 25, 100, 400):
    rms = np.sqrt(np.mean(d[:, n - 1] ** 2))
    print(f"{n:>3}걸음: 제곱 평균 거리 {rms:.2f} (√{n} = {np.sqrt(n):.2f}), 보통 거리 {d[:, n - 1].mean():.2f}")
print(f"100걸음 이론값: 제곱 평균 √100 = 10, 보통 거리 √(π·100)/2 = {np.sqrt(np.pi * 100) / 2:.3f}")
# 흔한 실수: 가로·세로를 따로 -1~1에서 뽑으면 한 걸음 길이가 1이 아니다 (평균 제곱 2/3)
sx, sz = rng.uniform(-1, 1, (ANTS, 100)).sum(1), rng.uniform(-1, 1, (ANTS, 100)).sum(1)
print(f"(실수) 가로·세로를 따로 뽑으면 100걸음 제곱 평균 거리 {np.sqrt(np.mean(sx**2 + sz**2)):.2f} (이론 √(2/3 × 100) = {np.sqrt(200 / 3):.2f})")
print(f"곧장 걸으면 100걸음에 100, 무작위면 약 10 → 10배 멀리 가려면 걸음 수는 100배")

fig, ax = plt.subplots(1, 2, figsize=(10, 4.4), dpi=110)
for k, col in zip(range(5), ["#2f7fb8", "#e0952f", "#e2577f", "#2e9d6a", "#8a6fd1"]):
    ax[0].plot(np.r_[0, x[k, :100]], np.r_[0, z[k, :100]], color=col, lw=1.2)
ax[0].add_patch(plt.Circle((0, 0), 10, fill=False, ls="--", color="#5b6878"))
ax[0].plot(0, 0, "ks"); ax[0].set_aspect("equal"); ax[0].set_title("5 scouts, 100 random steps (circle r = 10)")
n = np.arange(1, N + 1)
ax[1].plot(n, np.sqrt(np.mean(d ** 2, axis=0)), color="#2f7fb8", lw=2, label="simulated RMS distance")
ax[1].plot(n, np.sqrt(n), "--", color="#e0952f", label="sqrt(n)")
ax[1].plot(n[:25], n[:25], ":", color="#e2577f", label="straight line (= n)")
ax[1].set_xlabel("steps n"); ax[1].set_ylabel("distance from nest"); ax[1].set_ylim(0, 25); ax[1].legend()
ax[1].set_title("Random walk: distance grows like sqrt(n)")
plt.tight_layout(); plt.savefig("ch01_walk.png")
