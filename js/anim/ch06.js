// 6장 실험: 쌓임과 날아감의 균형 — 옛 먹이가 떨어지면, 증발이 있어야 새 먹이로 가는 길이 이긴다
import { panel, loop, C, label } from '../chapter.js';
import { rng, chooseProbs } from '../ant-core.js';
import { drawAnt, digitCell, plotBox } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'rho', label: '1초에 날아가는 비율 ρ', min: 0, max: 0.3, step: 0.01, value: 0.1 },
    { key: 'gone', label: '옛 먹이가 떨어지는 때 (초)', min: 2, max: 20, step: 1, value: 6, dp: 0 },
  ], toggles: [] });
  const g = p.g, N = [80, 210], A = [470, 80], B = [470, 340];
  let R, ants, tau, hist, t, eaten;
  const reset = () => { R = rng(9); ants = []; tau = [10, 0]; hist = []; t = 0; eaten = [0, 0]; for (let i = 0; i < 24; i++) ants.push({ u: i / 24, b: 0, carry: i % 2 === 0, ph: R() * 6 }); };
  reset(); p.st.onReset = reset;
  const pt = (b, u) => { const E = b ? B : A; return [N[0] + (E[0] - N[0]) * u, N[1] + (E[1] - N[1]) * u]; };
  loop(p, dt => {
    t += dt;
    for (const a of ants) {
      if (!a.carry) { a.u += dt * 0.33; if (a.u >= 1) { a.u = 1; const has = a.b === 1 || t < p.val.gone; a.carry = true; a.food = has; if (has) eaten[a.b]++; } }
      else { a.u -= dt * 0.33; if (a.food) tau[a.b] += dt * 0.08; if (a.u <= 0) { a.u = 0; a.carry = false; a.b = R() < chooseProbs(tau, 1, 2)[1] ? 1 : 0; } }
    }
    tau = tau.map(v => v * Math.pow(1 - p.val.rho, dt));
    if (!hist.length || t - hist[hist.length - 1][0] > 0.25) hist.push([t, tau[0], tau[1]]);
    if (t > 60) reset();
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    for (const b of [0, 1]) { const E = b ? B : A, v = tau[b]; g.strokeStyle = `rgba(255,122,156,${0.08 + 0.5 * Math.min(1, v / 12)})`; g.lineWidth = 10 + 1.6 * Math.min(14, v); g.beginPath(); g.moveTo(...N); g.lineTo(...E); g.stroke(); g.lineWidth = 1;
      for (let u = 0.12; u < 0.92; u += 0.1) { const [x, y] = pt(b, u); digitCell(g, x, y, Math.min(1, v / 12), 13); } }
    for (const a of ants) { const [x, y] = pt(a.b, a.u), E = a.b ? B : A, h = Math.atan2(-(E[1] - N[1]), E[0] - N[0]) + (a.carry ? Math.PI : 0); drawAnt(g, x, y, h, 9, C.amber, a.carry && a.food, t * 25 + a.ph); }
    g.font = '700 16px sans-serif'; g.textAlign = 'center';
    g.fillStyle = C.lilac; g.fillText('집', N[0] - 24, N[1] + 5);
    g.fillStyle = t < p.val.gone ? C.green : C.sub; g.fillText(t < p.val.gone ? '옛 먹이 A' : '옛 자리 A (빈 곳)', A[0] + 10, A[1] - 22);
    g.fillStyle = C.green; g.fillText('새 먹이 B', B[0] + 10, B[1] + 34);
    const pB = chooseProbs(tau, 1, 2)[1];
    plotBox(g, 610, 50, 250, 200, [{ pts: hist.map(h => [h[0], h[1]]), col: C.sub }, { pts: hist.map(h => [h[0], h[2]]), col: C.amber }], { ymax: Math.max(12, ...hist.map(h => Math.max(h[1], h[2]))) * 1.05, xmax: 60 });
    label(g, '냄새: 회색 = 옛 길 A, 주황 = 새 길 B (60초)', 610, 38, C.sub, 12);
    label(g, `옛 길 ${tau[0].toFixed(2)} · 새 길 ${tau[1].toFixed(2)}`, 610, 282, C.text, 13);
    label(g, `새 길을 고를 확률 ${pB.toFixed(3)}`, 610, 308, C.amber, 15);
    if (p.val.rho > 0) label(g, `10 → 1 까지 log 0.1 ÷ log ${(1 - p.val.rho).toFixed(2)} = ${(Math.log(0.1) / Math.log(1 - p.val.rho)).toFixed(1)}초`, 610, 334, C.cyan, 12);
    p.read.textContent = `${t.toFixed(1)}초 · 옛 길 ${tau[0].toFixed(2)}, 새 길 ${tau[1].toFixed(2)} → 새 길 확률 ${pB.toFixed(3)} · 나른 먹이 A ${eaten[0]}, B ${eaten[1]}\n`
      + (p.val.rho === 0 ? 'ρ = 0: 옛 길 냄새가 줄지 않아, 빈 자리로 가는 개미가 계속 많음' : `ρ = ${p.val.rho.toFixed(2)}: 혼자 남은 냄새는 줄고, 다니는 길은 Δ ÷ ρ 근처에서 멈춤`);
  });
}
