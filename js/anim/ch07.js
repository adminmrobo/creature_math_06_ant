// 7장 실험: 최단 경로 — 개미 10마리가 먹이 9곳을 모두 들르는 한 바퀴를 확률로 고르고, 짧은 길에 냄새를 더 남긴다 (개미 군집 최적화)
import { panel, loop, C, label } from '../chapter.js';
import { makeACO } from '../ant-core.js';
import { frame, drawAnt } from './common.js';
export const PTS = [[0, 0], [3, 7], [7, 9], [10, 5], [12, 9], [13, 1], [9, -2], [5, -4], [1, -6], [6, 3]];
export const BEST = 50.68;
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'beta', label: '가까운 곳 좋아하기 β', min: 0, max: 5, step: 0.1, value: 2, dp: 1 },
    { key: 'rho', label: '증발 ρ', min: 0, max: 0.6, step: 0.01, value: 0.1 },
    { key: 'speed', label: '1초에 도는 회수', min: 0.5, max: 10, step: 0.5, value: 2, dp: 1 },
  ], toggles: [{ key: 'tau', label: '냄새 굵기 보기', value: true }] });
  const g = p.g, F = frame(80, 250, 22);
  let S, acc, hist;
  const reset = () => { S = makeACO(PTS, { beta: p.val.beta, rho: p.val.rho, seed: 1 }); acc = 0; hist = []; };
  reset(); p.st.onReset = reset;
  loop(p, dt => {
    S.o.beta = p.val.beta; S.o.rho = p.val.rho;
    acc += dt * p.val.speed;
    while (acc >= 1) { acc--; if (S.round >= 120) reset(); S.step(); hist.push([S.round, S.bestLen]); }
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const n = PTS.length; let m = 0; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (i !== j) m = Math.max(m, S.tau[i][j]);
    if (p.val.tau) for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { const v = S.tau[i][j] / m; if (v < 0.03) continue; g.strokeStyle = `rgba(255,122,156,${0.15 + 0.6 * v})`; g.lineWidth = 1 + 9 * v; g.beginPath(); g.moveTo(F.X(PTS[i][0]), F.Y(PTS[i][1])); g.lineTo(F.X(PTS[j][0]), F.Y(PTS[j][1])); g.stroke(); }
    g.lineWidth = 1;
    if (S.best) { g.strokeStyle = C.white; g.setLineDash([6, 4]); g.lineWidth = 2; g.beginPath(); [...S.best, 0].forEach((k, i) => i ? g.lineTo(F.X(PTS[k][0]), F.Y(PTS[k][1])) : g.moveTo(F.X(PTS[k][0]), F.Y(PTS[k][1]))); g.stroke(); g.setLineDash([]); g.lineWidth = 1; }
    PTS.forEach(([x, y], i) => { if (i) { g.fillStyle = C.green; g.font = '700 18px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('●', F.X(x), F.Y(y)); g.fillStyle = C.sub; g.font = '12px sans-serif'; g.fillText(String(i), F.X(x) + 13, F.Y(y) - 12); } });
    g.fillStyle = C.lilac; g.font = '700 16px sans-serif'; g.fillText('집', F.X(0), F.Y(0) + 22); g.textBaseline = 'alphabetic';
    // 이번 회 첫 개미가 도는 모습
    if (S.last.length) { const r = S.last[0][0], k = (acc * n) % n | 0, a = PTS[r[k]], b = PTS[r[(k + 1) % n]], u = (acc * n) % 1; drawAnt(g, F.X(a[0] + (b[0] - a[0]) * u), F.Y(a[1] + (b[1] - a[1]) * u), Math.atan2(b[1] - a[1], b[0] - a[0]), 10, C.amber, false, acc * 40); }
    const x0 = 620, y0 = 50, w = 240, h = 180, X = k => x0 + k / 120 * w, Y = v => y0 + h - (v - 45) / (90 - 45) * h;
    g.strokeStyle = C.grid; g.strokeRect(x0 + 0.5, y0 + 0.5, w, h);
    g.strokeStyle = C.amber; g.setLineDash([4, 4]); g.beginPath(); g.moveTo(x0, Y(BEST)); g.lineTo(x0 + w, Y(BEST)); g.stroke(); g.setLineDash([]);
    g.strokeStyle = C.white; g.lineWidth = 2; g.beginPath(); hist.forEach(([k, v], i) => i ? g.lineTo(X(k), Y(Math.min(90, v))) : g.moveTo(X(k), Y(Math.min(90, v)))); g.stroke(); g.lineWidth = 1;
    label(g, '지금까지 가장 짧은 한 바퀴 (주황 = 참 답 50.68)', x0, y0 - 12, C.sub, 12);
    label(g, `${S.round}회 · ${S.walks}번 걸어 봄`, x0, y0 + h + 26, C.text, 14);
    label(g, `가장 짧은 길 ${isFinite(S.bestLen) ? S.bestLen.toFixed(2) : '-'}`, x0, y0 + h + 50, Math.abs(S.bestLen - BEST) < 0.01 ? C.green : C.amber, 15);
    label(g, '전부 재기: 9! ÷ 2 = 181,440가지', x0, y0 + h + 76, C.cyan, 13);
    p.read.textContent = `${S.round}회 (개미 10마리씩, ${S.walks}번 걸음) · 가장 짧은 길 ${isFinite(S.bestLen) ? S.bestLen.toFixed(2) : '-'} (참 답 ${BEST})\n`
      + `β = ${p.val.beta.toFixed(1)}${p.val.beta === 0 ? ' (거리를 안 보고 냄새로만)' : ''} · ρ = ${p.val.rho.toFixed(2)}${p.val.rho === 0 ? ' (증발 없음: 처음 우연히 진해진 길에 갇히기 쉬움)' : ''}`;
  });
}
