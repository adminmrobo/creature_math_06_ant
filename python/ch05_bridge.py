# 5장 짧은 길이 이기는 이유 — 두 다리 실험. 짧은 길은 같은 시간에 더 자주 왕복해 냄새가 더 빨리 쌓인다(되먹임).
# 매 회: τ ← 0.9 × τ + (그 길로 간 개미 수) ÷ (길이),  다음 회 확률은 4장 식 (k = 1, α = 2)
# 실행: python ch05_bridge.py  →  ch05_bridge.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

def p_choose(ta, tb, k=1.0, a=2.0):
    return (k + ta) ** a / ((k + ta) ** a + (k + tb) ** a)
def bridge(Ls=1.0, Ll=2.0, ants=10, rounds=30):
    ts = tl = 0.0; P = []
    for _ in range(rounds):
        p = p_choose(ts, tl); P.append(p)
        ts = 0.9 * ts + ants * p / Ls
        tl = 0.9 * tl + ants * (1 - p) / Ll
    return np.array(P), ts, tl
P, ts, tl = bridge()
print(f"1회: 짧은 길 확률 {P[0]:.3f} → 짧은 길 냄새 {10 * 0.5 / 1:.1f}, 긴 길 냄새 {10 * 0.5 / 2:.1f}")
for r in (2, 3, 5, 10, 20):
    print(f"{r:>2}회: 짧은 길을 고를 확률 {P[r - 1]:.3f}")
print(f"30회 뒤 냄새: 짧은 길 {ts:.1f}, 긴 길 {tl:.2f}")
Pe, _, _ = bridge(Ll=1.0)
print(f"두 길 길이가 같으면(평균만 보면) 확률은 계속 {Pe[-1]:.3f} — 한쪽이 이기려면 우연이 필요")

rng = np.random.default_rng(11)
def bridge_random(Ls, Ll, ants=10, rounds=30):
    ts = tl = 0.0
    for _ in range(rounds):
        n = rng.binomial(ants, p_choose(ts, tl))     # 개미 한 마리씩 확률로 고름
        ts = 0.9 * ts + n / Ls; tl = 0.9 * tl + (ants - n) / Ll
    return p_choose(ts, tl)
same = [bridge_random(1, 1) for _ in range(200)]
diff = [bridge_random(1, 2) for _ in range(200)]
print(f"같은 길이, 200번 실험: 한쪽이 90% 넘게 이긴 실험 {np.mean([max(s, 1 - s) > 0.9 for s in same]) * 100:.0f}%")
print(f"길이 1 대 2, 200번 실험: 짧은 길이 90% 넘게 이긴 실험 {np.mean([d > 0.9 for d in diff]) * 100:.0f}%")

fig, ax = plt.subplots(figsize=(6.4, 4), dpi=110)
ax.plot(np.arange(1, 31), P, "o-", color="#2f7fb8", lw=2, label="short 1 vs long 2")
for k in range(6):
    ts = tl = 0.0; Q = []
    for _ in range(30):
        Q.append(p_choose(ts, tl)); n = rng.binomial(10, Q[-1]); ts = 0.9 * ts + n; tl = 0.9 * tl + (10 - n)
    ax.plot(np.arange(1, 31), Q, color="#e0952f", alpha=.45, lw=1, label="equal lengths (random runs)" if k == 0 else None)
ax.axhline(0.5, color="#5b6878", ls=":"); ax.set_ylim(0, 1.02)
ax.set_xlabel("round"); ax.set_ylabel("probability of choosing branch 1"); ax.legend(fontsize=8)
ax.set_title("Double bridge: positive feedback picks the short branch")
plt.tight_layout(); plt.savefig("ch05_bridge.png")
