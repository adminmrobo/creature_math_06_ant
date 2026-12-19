# 4장 갈림길의 확률 — 길 A를 고를 확률 p = (k + τA)^α ÷ ((k + τA)^α + (k + τB)^α)
# 실행: python ch04_choice.py  →  ch04_choice.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

def p_choose(ta, tb, k=1.0, a=2.0):
    return (k + ta) ** a / ((k + ta) ** a + (k + tb) ** a)
print(f"τA=3, τB=1, k=1, α=2 → p(A) = 16 ÷ (16 + 4) = {p_choose(3, 1):.3f}")
print(f"τA=3, τB=1, k=1, α=1 → p(A) = 4 ÷ (4 + 2) = {p_choose(3, 1, a=1):.3f}")
print(f"τA=3, τB=1, k=0, α=2 → p(A) = 9 ÷ (9 + 1) = {p_choose(3, 1, k=0):.3f}")
print(f"둘 다 냄새 0 → p(A) = {p_choose(0, 0):.3f} (반반)")
rng = np.random.default_rng(4)
picks = rng.random(1000) < p_choose(3, 1)
print(f"개미 1000마리를 보내면 A로 간 수 = {picks.sum()} (기대 800)")

ta = np.linspace(0, 10, 200)
fig, ax = plt.subplots(figsize=(6.4, 4), dpi=110)
for a, col in ((1, "#2e9d6a"), (2, "#2f7fb8"), (4, "#e2577f")):
    ax.plot(ta, p_choose(ta, 1, a=a), color=col, lw=2, label=f"alpha = {a}")
ax.axhline(0.5, color="#5b6878", ls=":"); ax.axvline(1, color="#5b6878", ls=":")
ax.plot(3, p_choose(3, 1), "o", color="#e0952f"); ax.annotate("0.8", (3, p_choose(3, 1)), xytext=(4, 0.7), arrowprops=dict(arrowstyle="->"))
ax.set_xlabel("pheromone on A (B fixed at 1, k = 1)"); ax.set_ylabel("probability of choosing A"); ax.legend()
ax.set_title("Choice at a fork: bigger alpha = sharper preference")
plt.tight_layout(); plt.savefig("ch04_choice.png")
