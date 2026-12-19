# 2장 페로몬 증발 — 1초마다 남은 양의 10%가 날아간다: τ(t) = τ0 × 0.9^t
# 실행: python ch02_evaporate.py  →  ch02_evaporate.png
import math
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

rho = 0.1                     # 1초에 날아가는 비율
keep = 1 - rho                # 1초 뒤 남는 비율 0.9
tau0 = 1.0
for t in (1, 2, 10, 30):
    print(f"{t:>2}초 뒤 남은 양 = 0.9^{t} = {tau0 * keep ** t:.4f}")
half = math.log(0.5) / math.log(keep)
print(f"반감기(반이 되는 시간) = log 0.5 ÷ log 0.9 = {half:.3f}초")
print(f"10%(0.1) 아래로 내려가는 시간 = log 0.1 ÷ log 0.9 = {math.log(0.1) / math.log(keep):.2f}초")
# 한 칸씩 빼면 틀림: 1초마다 0.1씩 '빼면' 10초 뒤 0이 된다
print(f"(틀린 계산) 1초마다 0.1씩 빼면 10초 뒤 {max(0, 1 - 0.1 * 10):.1f} — 비율이 아니라 양을 빼서 완전히 사라짐")

t = np.linspace(0, 40, 400)
fig, ax = plt.subplots(1, 2, figsize=(10, 4), dpi=110)
for r, col in ((0.05, "#2e9d6a"), (0.1, "#2f7fb8"), (0.3, "#e2577f")):
    ax[0].plot(t, (1 - r) ** t, color=col, lw=2, label=f"rho = {r}  (half-life {math.log(.5) / math.log(1 - r):.1f} s)")
ax[0].plot(t, np.maximum(0, 1 - 0.1 * t), ":", color="#5b6878", label="wrong: subtract 0.1 per second")
ax[0].axhline(0.5, color="#e0952f", ls="--", lw=1); ax[0].set_xlabel("seconds"); ax[0].set_ylabel("pheromone left")
ax[0].legend(fontsize=8); ax[0].set_title("Evaporation: tau = tau0 x (1 - rho)^t")
ax[1].semilogy(t, 0.9 ** t, color="#2f7fb8", lw=2); ax[1].set_xlabel("seconds"); ax[1].set_title("Same curve on a log scale: a straight line")
plt.tight_layout(); plt.savefig("ch02_evaporate.png")
