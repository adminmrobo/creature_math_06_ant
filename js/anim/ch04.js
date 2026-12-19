// 4장 실험: 갈림길의 확률 — 개미가 갈림길에서 p = (k + τA)^α ÷ ((k + τA)^α + (k + τB)^α) 로 길을 고른다
import { panel, loop, C, label } from '../chapter.js';
import { rng, chooseProbs } from '../ant-core.js';
import { drawAnt, digitCell } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'ta', label: '왼쪽 길 A의 냄새 τA', min: 0, max: 10, step: 0.1, value: 3, dp: 1 },
    { key: 'tb', label: '오른쪽 길 B의 냄새 τB', min: 0, max: 10, step: 0.1, value: 1, dp: 1 },
    { key: 'alpha', label: '냄새 차이 키우기 α', min: 0, max: 5, step: 0.1, value: 2, dp: 1 },
  ], toggles: [{ key: 'greedy', label: '확률 없이 진한 쪽만 (AI가 자주 하는 실수)', value: false }] });
  const g = p.g;
  const J = [300, 250], A = [130, 60], B = [470, 60], S = [300, 410];
  let R, ants, nA, nB, acc;
  const reset = () => { R = rng(4); ants = []; nA = 0; nB = 0; acc = 0; };
  reset(); p.st.onReset = reset;
  const pos = a => { const seg = a.s < 1 ? [S, J, a.s] : [J, a.side ? B : A, a.s - 1]; const [P, Q, u] = seg; return [P[0] + (Q[0] - P[0]) * u, P[1] + (Q[1] - P[1]) * u, Math.atan2(-(Q[1] - P[1]), Q[0] - P[0])]; };
  loop(p, dt => {
    acc += dt * 3; while (acc >= 1) { acc--; ants.push({ s: 0, side: null }); }
    for (const a of ants) {
      a.s += dt * 0.9;
      if (a.s >= 1 && a.side === null) {
        const pa = chooseProbs([p.val.ta, p.val.tb], 1, p.val.alpha)[0];
        a.side = p.val.greedy ? (p.val.ta >= p.val.tb ? 0 : 1) : (R() < pa ? 0 : 1);
        a.side ? nB++ : nA++;
      }
    }
    ants = ants.filter(a => a.s < 2);
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const road = (P, Q, v, col) => { g.strokeStyle = `rgba(${col},${0.12 + 0.08 * Math.min(10, v)})`; g.lineWidth = 26 + 2 * v; g.beginPath(); g.moveTo(...P); g.lineTo(...Q); g.stroke(); g.lineWidth = 1;
      for (let u = 0.12; u < 0.95; u += 0.11) digitCell(g, P[0] + (Q[0] - P[0]) * u, P[1] + (Q[1] - P[1]) * u, v / 10, 14); };
    road(S, J, 0, '200,200,200'); road(J, A, p.val.ta, '255,122,156'); road(J, B, p.val.tb, '255,122,156');
    for (const a of ants) { const [x, y, h] = pos(a); drawAnt(g, x, y, h, 12, C.amber, false, a.s * 30); }
    label(g, 'A', A[0] - 30, A[1] - 8, C.text, 20); label(g, 'B', B[0] + 18, B[1] - 8, C.text, 20); label(g, '집에서 오는 개미', S[0] + 20, S[1] - 6, C.sub, 13);
    const [pa, pb] = chooseProbs([p.val.ta, p.val.tb], 1, p.val.alpha), wa = (1 + p.val.ta) ** p.val.alpha, wb = (1 + p.val.tb) ** p.val.alpha, tot = nA + nB;
    // 오른쪽: 확률 막대와 실제로 간 수
    const x0 = 610, w = 240;
    label(g, '계산한 확률', x0, 40, C.sub, 13);
    g.fillStyle = C.coral; g.fillRect(x0, 52, w * (p.val.greedy ? (p.val.ta >= p.val.tb ? 1 : 0) : pa), 26); g.fillStyle = C.cyan; g.fillRect(x0 + w * (p.val.greedy ? (p.val.ta >= p.val.tb ? 1 : 0) : pa), 52, w * (p.val.greedy ? (p.val.ta >= p.val.tb ? 0 : 1) : pb), 26);
    label(g, `A ${(p.val.greedy ? (p.val.ta >= p.val.tb ? 1 : 0) : pa).toFixed(3)}`, x0 + 6, 71, C.bg, 14);
    label(g, '실제로 간 개미', x0, 120, C.sub, 13);
    if (tot) { g.fillStyle = C.coral; g.fillRect(x0, 132, w * nA / tot, 26); g.fillStyle = C.cyan; g.fillRect(x0 + w * nA / tot, 132, w * nB / tot, 26); }
    label(g, `A ${nA} · B ${nB}`, x0 + 6, 151, C.bg, 14);
    label(g, `점수 A = (1 + ${p.val.ta.toFixed(1)})^${p.val.alpha.toFixed(1)} = ${wa.toFixed(2)}`, x0, 200, C.text, 13);
    label(g, `점수 B = (1 + ${p.val.tb.toFixed(1)})^${p.val.alpha.toFixed(1)} = ${wb.toFixed(2)}`, x0, 222, C.text, 13);
    label(g, `p(A) = ${wa.toFixed(2)} ÷ ${(wa + wb).toFixed(2)} = ${pa.toFixed(3)}`, x0, 250, C.amber, 14);
    p.read.textContent = `k = 1, α = ${p.val.alpha.toFixed(1)} → A를 고를 확률 ${pa.toFixed(3)} · 실제 A ${tot ? (nA / tot).toFixed(3) : '-'} (${tot}마리 중 ${nA})\n`
      + (p.val.greedy ? '진한 쪽만 고르면 B는 영영 아무도 안 감 → 더 좋은 길이 생겨도 모름' : p.val.alpha === 0 ? 'α = 0 이면 냄새와 상관없이 반반' : '냄새가 약한 길도 가끔 고름 → 새 길을 시험해 볼 기회');
  });
}
