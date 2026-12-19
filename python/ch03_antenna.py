# 3장 더듬이 — 머리 방향에서 ±35도, 1.2만큼 앞에 더듬이 끝이 있다. 두 끝의 냄새를 비교해 더 진한 쪽으로 돈다.
# 실행: python ch03_antenna.py  →  ch03_antenna.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

S, A = 1.2, np.radians(35)          # 더듬이 길이, 벌어진 각도
def tips(x, z, h):
    return ((x + S * np.cos(h + A), z + S * np.sin(h + A)),    # 왼쪽 더듬이
            (x + S * np.cos(h - A), z + S * np.sin(h - A)))    # 오른쪽 더듬이
(lx, lz), (rx, rz) = tips(0, 0, 0)
print(f"머리 방향 0도: 왼쪽 끝 ({lx:.3f}, {lz:.3f}), 오른쪽 끝 ({rx:.3f}, {rz:.3f})")
(lx, lz), (rx, rz) = tips(0, 0, np.radians(90))
print(f"머리 방향 90도: 왼쪽 끝 ({lx:.3f}, {lz:.3f}), 오른쪽 끝 ({rx:.3f}, {rz:.3f})")

def trail(x, z):                    # 냄새 길: z = 2 sin(x/3) 곡선을 따라 진함
    return np.exp(-((z - 2 * np.sin(x / 3)) ** 2) / 0.8)
def walk(turn=0.35, steps=260, flip=False):
    x, z, h, P = -9.0, 1.0, 0.0, []
    for _ in range(steps):
        (lx, lz), (rx, rz) = tips(x, z, h)
        L, R = trail(lx, lz), trail(rx, rz)
        if flip: L, R = R, L
        if L > R: h += turn        # 왼쪽이 진하면 왼쪽으로
        elif R > L: h -= turn
        x += 0.1 * np.cos(h); z += 0.1 * np.sin(h); P.append((x, z))
    return np.array(P)
P = walk()
on = np.mean(trail(P[:, 0], P[:, 1]) > 0.5)
Pf = walk(flip=True)
print(f"좌우를 바르게 비교: 걸음의 {on * 100:.0f}%가 냄새 길 위 (냄새 > 0.5)")
print(f"좌우를 뒤바꾸면: {np.mean(trail(Pf[:, 0], Pf[:, 1]) > 0.5) * 100:.0f}% — 길에서 튕겨 나감")

xs = np.linspace(-10, 10, 300); zs = np.linspace(-5, 5, 160); X, Z = np.meshgrid(xs, zs)
fig, ax = plt.subplots(figsize=(8, 4.2), dpi=110)
ax.imshow(trail(X, Z), extent=(-10, 10, -5, 5), origin="lower", cmap="magma", aspect="auto")
ax.plot(P[:, 0], P[:, 1], color="#7be0a8", lw=2, label="compare left vs right")
ax.plot(Pf[:, 0], Pf[:, 1], color="#7fd3ff", lw=2, ls="--", label="left/right swapped (bug)")
for k in range(0, len(P), 40):
    x, z = P[k]; h = np.arctan2(*(P[min(k + 1, len(P) - 1)] - P[k])[::-1])
    for tx, tz in tips(x, z, h): ax.plot([x, tx], [z, tz], color="white", lw=1)
ax.legend(loc="lower right", fontsize=8); ax.set_title("Two antennae at +-35 deg, length 1.2, following a trail")
plt.tight_layout(); plt.savefig("ch03_antenna.png")
