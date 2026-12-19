# 6장 쌓임과 날아감의 균형 — 1초마다 1을 더하고 10%가 날아가면: τ → 1 ÷ 0.1 = 10 (등비급수)
# 실행: python ch06_balance.py  →  ch06_balance.png
import math
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

d, rho = 1.0, 0.1
tau, T = 0.0, []
for t in range(60):
    tau = (1 - rho) * tau + d; T.append(tau)
print(f"1초 {T[0]:.3f}, 2초 {T[1]:.3f}, 10초 {T[9]:.3f}, 30초 {T[29]:.3f}")
print(f"끝없이 더하면 1 + 0.9 + 0.81 + … = 1 ÷ (1 − 0.9) = {d / rho:.1f}")
print(f"10초 식으로: 10 × (1 − 0.9^10) = {10 * (1 - 0.9 ** 10):.3f}")
print(f"먹이가 사라진 뒤 10에서 1 아래로: log(0.1) ÷ log(0.9) = {math.log(0.1) / math.log(0.9):.2f}초")
# 증발이 없으면(ρ = 0): 옛 길이 계속 쌓여 새 길이 이길 수 없다
old, new = 0.0, 0.0
for t in range(60): old += 1          # 60초 동안 옛 먹이로 다님
for t in range(30): new += 1          # 먹이가 옮겨진 뒤 30초 동안 새 길에 쌓임 (옛 길은 그대로)
print(f"증발 없음: 30초 뒤 옛 길 {old:.0f}, 새 길 {new:.0f} → 새 길 확률 {(1 + new) ** 2 / ((1 + new) ** 2 + (1 + old) ** 2):.3f}")
old, new = 10 * (1 - 0.9 ** 60), 0.0
for t in range(30): old *= 0.9; new = 0.9 * new + 1
print(f"증발 0.1: 30초 뒤 옛 길 {old:.2f}, 새 길 {new:.2f} → 새 길 확률 {(1 + new) ** 2 / ((1 + new) ** 2 + (1 + old) ** 2):.3f}")

fig, ax = plt.subplots(1, 2, figsize=(10, 4), dpi=110)
for r, col in ((0.05, "#2e9d6a"), (0.1, "#2f7fb8"), (0.3, "#e2577f")):
    tau, Y = 0.0, []
    for t in range(60): tau = (1 - r) * tau + 1; Y.append(tau)
    ax[0].plot(range(1, 61), Y, color=col, lw=2, label=f"rho = {r} -> {1 / r:.1f}")
    ax[0].axhline(1 / r, color=col, ls=":", lw=1)
ax[0].set_xlabel("seconds"); ax[0].set_ylabel("pheromone"); ax[0].set_ylim(0, 22); ax[0].legend(); ax[0].set_title("Add 1 per second, lose rho: level = 1 / rho")
t = np.arange(0, 90)
oldE = np.where(t < 60, 10 * (1 - 0.9 ** (t + 1)), 10 * (1 - 0.9 ** 60) * 0.9 ** (t - 59))
newE = np.where(t < 60, 0, 10 * (1 - 0.9 ** (t - 59)))
ax[1].plot(t, oldE, color="#5b6878", lw=2, label="old trail (food removed at 60 s)")
ax[1].plot(t, newE, color="#e0952f", lw=2, label="new trail")
ax[1].plot(t, np.where(t < 60, t + 1, 60), "--", color="#5b6878", lw=1, label="old trail, no evaporation")
ax[1].set_ylim(0, 22); ax[1].set_xlabel("seconds"); ax[1].legend(fontsize=8); ax[1].set_title("Evaporation lets a new trail win")
plt.tight_layout(); plt.savefig("ch06_balance.png")
