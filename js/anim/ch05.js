// 5장 실험: 두 다리 — 짧은 길과 긴 길. 짧은 길은 같은 시간에 더 자주 오가서 냄새가 더 쌓인다 (되먹임)
import { panel, loop, C, label } from '../chapter.js';
import { rng, chooseProbs } from '../ant-core.js';
import { drawAnt, digitCell, plotBox } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'ratio', label: '긴 길 ÷ 짧은 길', min: 1, max: 3, step: 0.05, value: 2 },
    { key: 'ants', label: '개미 수', min: 4, max: 60, step: 1, value: 30, dp: 0 },
  ], toggles: [] });
  const g = p.g, N = [70, 160], Fd = [530, 160];
  const shortPt = u => [N[0] + (Fd[0] - N[0]) * u, 160 - 70 * Math.sin(Math.PI * u)];
  const longPt = (u, r) => { const a = Math.PI * u; return [300 - 230 * Math.cos(a), 160 + (30 + 120 * (r - 1)) * Math.sin(a) + 60 * Math.sin(a)]; };
  let R, ants, tau, hist, t;
  const reset = () => { R = rng(11); ants = []; tau = [0, 0]; hist = []; t = 0; };
  reset(); p.st.onReset = reset;
  const LEN = [1, 1];
  loop(p, dt => {
    t += dt; LEN[1] = p.val.ratio;
    while (ants.length < p.val.ants) ants.push({ u: 0, dir: 1, b: null, ph: R() * 6 });
    ants.length = p.val.ants;
    for (const a of ants) {
      if (a.b === null) a.b = R() < chooseProbs(tau, 1, 2)[0] ? 0 : 1;          // 4장의 식으로 길 고르기 (양 끝에서)
      a.u += a.dir * dt * 0.35 / LEN[a.b];                                      // 긴 길은 그만큼 오래 걸림
      tau[a.b] += dt * 0.35 / LEN[a.b];                                         // 걷는 동안 남김 → 1초에 쌓이는 양은 1/길이에 비례
      if (a.u >= 1 || a.u <= 0) { a.u = Math.min(1, Math.max(0, a.u)); a.dir *= -1; a.b = null; }
    }
    tau = tau.map(v => v * Math.pow(0.9, dt));                                  // 2장 증발
    if (!hist.length || t - hist[hist.length - 1][0] > 0.25) hist.push([t, chooseProbs(tau, 1, 2)[0]]);
    if (t > 60) reset();
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const mx = Math.max(1, tau[0], tau[1]);
    const draw = (f, v) => { v = 10 * v / mx; g.strokeStyle = `rgba(255,122,156,${0.1 + 0.6 * Math.min(1, v / 8)})`; g.lineWidth = 8 + 2.2 * Math.min(10, v); g.beginPath(); for (let u = 0; u <= 1.001; u += 0.02) { const [x, y] = f(u); u ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); g.lineWidth = 1;
      for (let u = 0.1; u < 0.95; u += 0.1) { const [x, y] = f(u); digitCell(g, x, y, Math.min(1, v / 10), 13); } };
    draw(shortPt, tau[0]); draw(u => longPt(u, p.val.ratio), tau[1]);
    for (const a of ants) { const f = a.b === 1 ? u => longPt(u, p.val.ratio) : shortPt, [x, y] = f(a.u), [x2, y2] = f(Math.min(1, Math.max(0, a.u + 0.01 * a.dir))); drawAnt(g, x, y, Math.atan2(-(y2 - y), x2 - x), 9, C.amber, a.dir < 0, t * 25 + a.ph); }
    g.fillStyle = C.lilac; g.font = '700 16px sans-serif'; g.textAlign = 'center'; g.fillText('집', N[0] - 22, N[1] + 5); g.fillStyle = C.green; g.fillText('먹이', Fd[0] + 28, Fd[1] + 5);
    label(g, '짧은 길', 280, 76, C.text, 13); label(g, `긴 길 (×${p.val.ratio.toFixed(2)})`, 270, Math.min(400, longPt(0.5, p.val.ratio)[1] + 30), C.text, 13);
    const pS = chooseProbs(tau, 1, 2)[0];
    plotBox(g, 620, 50, 240, 200, [{ pts: hist, col: C.white }], { ymax: 1, xmax: 60, lines: [[0.5, C.sub]] });
    label(g, '짧은 길을 고를 확률 (0~1, 60초)', 620, 38, C.sub, 12);
    label(g, `냄새: 짧은 ${tau[0].toFixed(1)} · 긴 ${tau[1].toFixed(1)}`, 620, 280, C.text, 13);
    label(g, `p(짧은 길) = ${pS.toFixed(3)}`, 620, 306, C.amber, 15);
    p.read.textContent = `${t.toFixed(1)}초 · 짧은 길 냄새 ${tau[0].toFixed(2)}, 긴 길 ${tau[1].toFixed(2)} → 짧은 길을 고를 확률 ${pS.toFixed(3)}\n`
      + (p.val.ratio < 1.05 ? '길이가 같으면 처음의 우연이 커져 어느 한쪽으로 쏠림 (어느 쪽인지는 그때그때)' : `같은 시간에 짧은 길은 ${p.val.ratio.toFixed(2)}배 자주 오감 → 냄새가 더 빨리 쌓이고 → 더 많이 고름 (되먹임)`);
  });
}
