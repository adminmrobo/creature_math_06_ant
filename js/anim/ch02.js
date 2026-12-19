// 2장 실험: 증발 — 개미가 남긴 냄새 길이 1초마다 남은 양의 ρ만큼 날아간다
import { panel, loop, C, label } from '../chapter.js';
import { frame, drawAnt, digitCell, plotBox } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'rho', label: '1초에 날아가는 비율 ρ', min: 0.02, max: 0.5, step: 0.01, value: 0.1 },
  ], toggles: [{ key: 'sub', label: '비율 대신 같은 양 빼기 (AI가 자주 하는 실수)', value: false }] });
  const g = p.g, F = frame(40, 210, 1), N = 34;
  const path = Array.from({ length: N }, (_, i) => [60 + i * 15, 210 - 110 * Math.sin(i / (N - 1) * Math.PI * 1.5) * (i % 2 ? 1 : 1)]);
  let tau, t, hist, ant;
  const reset = () => { tau = new Float32Array(N); t = -2; hist = []; ant = 0; };
  reset(); p.st.onReset = reset;
  const W = 17;                                                    // 그래프로 보는 칸
  loop(p, dt => {
    t += dt;
    if (t < 0) { ant = Math.min(N - 1, (t + 2) / 2 * (N - 1)); tau[Math.floor(ant)] = 1; for (let i = 0; i < ant; i++) tau[i] = Math.max(tau[i], 1); return; }   // 처음 2초: 개미가 지나가며 1씩 남김
    for (let i = 0; i < N; i++) tau[i] = p.val.sub ? Math.max(0, tau[i] - p.val.rho * dt) : tau[i] * Math.pow(1 - p.val.rho, dt);
    hist.push([t, tau[W]]);
    if (t > 30) reset();
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    g.strokeStyle = 'rgba(255,122,156,.15)'; g.lineWidth = 16; g.beginPath(); path.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); g.lineWidth = 1;
    path.forEach(([x, y], i) => digitCell(g, x, y, tau[i], 15));
    g.strokeStyle = C.amber; g.lineWidth = 2; g.strokeRect(path[W][0] - 10, path[W][1] - 12, 20, 24); g.lineWidth = 1;
    if (t < 0) { const i = Math.floor(ant), a = path[i], b = path[Math.min(N - 1, i + 1)]; drawAnt(g, a[0], a[1], Math.atan2(-(b[1] - a[1]), b[0] - a[0]), 12, C.amber, true, t * 20); }
    label(g, '숫자 = 냄새 진하기 × 10 (처음엔 모두 1 → 9로 보임)', 14, 24, C.text, 13);
    const rho = p.val.rho, x0 = 590, y0 = 50, w = 270, h = 250;
    const th = []; for (let s = 0; s <= 30; s += 0.25) th.push([s, Math.pow(1 - rho, s)]);
    const { X, Y } = plotBox(g, x0, y0, w, h, [{ pts: th, col: C.amber, dash: [5, 4], lw: 1.5 }, { pts: hist, col: C.white }], { ymax: 1.05, xmax: 30, lines: [[0.5, 'rgba(127,211,255,.6)']] });
    const half = Math.log(0.5) / Math.log(1 - rho);
    if (half < 30) { g.strokeStyle = C.cyan; g.setLineDash([3, 3]); g.beginPath(); g.moveTo(X(half), Y(0)); g.lineTo(X(half), Y(0.5)); g.stroke(); g.setLineDash([]); label(g, `반감기 ${half.toFixed(1)}초`, X(half) + 4, Y(0.5) - 6, C.cyan, 12); }
    label(g, '네모 칸의 냄새 (흰 선) · 0.9^t 같은 곡선 (주황 점선)', x0, y0 - 12, C.sub, 12);
    label(g, '0초', x0, y0 + h + 18, C.sub, 12); label(g, '30초', x0 + w, y0 + h + 18, C.sub, 12, 'right');
    const now = Math.max(0, t), v = tau[W];
    p.read.textContent = `${now.toFixed(1)}초 · 네모 칸 냄새 ${v.toFixed(4)}  (식 (1 − ${rho.toFixed(2)})^${now.toFixed(1)} = ${Math.pow(1 - rho, now).toFixed(4)})\n`
      + (p.val.sub ? `같은 양 ${rho.toFixed(2)}씩 빼면 ${(1 / rho).toFixed(1)}초 뒤 0 — 길이 통째로 사라짐` : `반감기 log 0.5 ÷ log ${(1 - rho).toFixed(2)} = ${half.toFixed(2)}초 · 아무리 지나도 0이 되지는 않음`);
  });
}
