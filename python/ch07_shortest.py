# 7장 최단 경로 — 먹이 자리 n곳을 모두 들르고 집으로 오는 길의 가짓수는 (n−1)! ÷ 2. 개미 무리는 전부 재 보지 않고 짧은 길을 찾는다.
# 실행: python ch07_shortest.py  →  ch07_shortest.png
import itertools, math
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

for n in (4, 5, 8, 10, 20):
    print(f"{n:>2}곳: 길의 가짓수 (n−1)! ÷ 2 = {math.factorial(n - 1) // 2:,}")

P = np.array([[0, 0], [3, 7], [7, 9], [10, 5], [12, 9], [13, 1], [9, -2], [5, -4], [1, -6], [6, 3]], float)   # 0번 = 개미집, 먹이 9곳
n = len(P); D = np.hypot(*(P[:, None, :] - P[None, :, :]).transpose(2, 0, 1))
length = lambda r: sum(D[r[i], r[(i + 1) % n]] for i in range(n))
best = min(((0,) + p for p in itertools.permutations(range(1, n)) if p[0] < p[-1]), key=length)
print(f"10곳 전부 재기({math.factorial(n - 1) // 2:,}가지): 가장 짧은 길 {length(best):.2f}")

rng = np.random.default_rng(1)
tau = np.ones((n, n)); alpha, beta, rho, ants = 1.0, 2.0, 0.1, 10
eta = 1 / (D + np.eye(n))                       # 가까울수록 끌림 (1 ÷ 거리)
found, hist, gbest = None, [], (None, 1e9)
for it in range(1, 51):
    tours = []
    for _ in range(ants):
        r = [0]
        while len(r) < n:
            i = r[-1]; cand = [j for j in range(n) if j not in r]
            w = np.array([tau[i, j] ** alpha * eta[i, j] ** beta for j in cand])
            r.append(cand[rng.choice(len(cand), p=w / w.sum())])      # 4장의 확률 선택
        tours.append((r, length(r)))
    tau *= 1 - rho                                                    # 2장 증발
    for r, L in tours:
        for i in range(n):
            a, b = r[i], r[(i + 1) % n]; tau[a, b] += 1 / L; tau[b, a] += 1 / L   # 5장: 짧을수록 많이
    rb = min(tours, key=lambda x: x[1])
    if rb[1] < gbest[1]: gbest = rb
    hist.append(gbest[1])
    if found is None and abs(gbest[1] - length(best)) < 1e-9: found = it
print(f"개미 10마리 × {found}회 = {10 * found}번 걸어 보고 같은 길이 {gbest[1]:.2f}를 찾음 (전부 재기 {math.factorial(n - 1) // 2:,}가지)")
print(f"처음 1회의 가장 좋은 길 {hist[0]:.2f} → 50회 뒤 {hist[-1]:.2f}")

fig, ax = plt.subplots(1, 2, figsize=(10, 4.2), dpi=110)
m = tau.max()
for i in range(n):
    for j in range(i + 1, n):
        ax[0].plot(P[[i, j], 0], P[[i, j], 1], color="#e2577f", lw=6 * tau[i, j] / m, alpha=.5)
r = list(gbest[0]) + [0]; ax[0].plot(P[r, 0], P[r, 1], color="#2f7fb8", lw=1.5, ls="--")
ax[0].plot(P[1:, 0], P[1:, 1], "o", color="#e0952f", ms=9); ax[0].plot(*P[0], "s", color="#1b2430", ms=11)
ax[0].set_aspect("equal"); ax[0].set_title("Pheromone on edges after 50 rounds (nest = square)")
ax[1].plot(range(1, 51), hist, color="#2f7fb8", lw=2, label="best tour so far"); ax[1].axhline(length(best), color="#e0952f", ls="--", label="true shortest (brute force)")
ax[1].set_xlabel("round (10 ants each)"); ax[1].set_ylabel("tour length"); ax[1].legend(); ax[1].set_title("Ant colony search vs checking every tour")
plt.tight_layout(); plt.savefig("ch07_shortest.png")
