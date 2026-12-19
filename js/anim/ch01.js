// 1장 실험: 무작위 걷기 — 정찰 개미 여럿이 아무 방향으로나 한 걸음씩. 거리는 걸음 수의 제곱근만큼만 늘어난다
import { panel, loop, C, label } from '../chapter.js';
import { rng } from '../ant-core.js';
import { frame, drawAnt } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'ants', label: '정찰 개미 수', min: 1, max: 300, step: 1, value: 120, dp: 0 },
    { key: 'rate', label: '1초에 걷는 걸음 수', min: 2, max: 60, step: 1, value: 20, dp: 0 },
  ], toggles: [{ key: 'box', label: '가로·세로를 따로 뽑기 (AI가 자주 하는 실수)', value: false }, { key: 'straight', label: '곧장 걷는 개미와 비교', value: true }] });
  const g = p.g, F = frame(300, 210, 9);
  let R, A, n, acc, hist;
  const reset = () => { R = rng(6); A = []; n = 0; acc = 0; hist = []; };
  reset(); p.st.onReset = reset;
  const stepAll = () => {
    while (A.length < p.val.ants) A.push({ x: 0, y: 0, h: 0, path: [[0, 0]] });
    A.length = p.val.ants;
    for (const a of A) {
      let dx, dy;
      if (p.val.box) { dx = R() * 2 - 1; dy = R() * 2 - 1; }            // 실수: 한 걸음 길이가 1이 아님
      else { const t = R() * 2 * Math.PI; dx = Math.cos(t); dy = Math.sin(t); }
      a.x += dx; a.y += dy; a.h = Math.atan2(dy, dx); if (a.path.length < 401) a.path.push([a.x, a.y]);
    }
    n++;
    const rms = Math.sqrt(A.reduce((s, a) => s + a.x * a.x + a.y * a.y, 0) / A.length);
    hist.push([n, rms]);
  };
  loop(p, dt => { acc += dt * p.val.rate; while (acc >= 1) { acc -= 1; if (n >= 400) reset(); stepAll(); } }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    // 왼쪽: 걷는 모습
    g.save(); g.beginPath(); g.rect(0, 0, 600, 420); g.clip();
    g.strokeStyle = C.grid; for (let r = 5; r <= 40; r += 5) { g.beginPath(); g.arc(F.X(0), F.Y(0), r * F.S, 0, 7); g.stroke(); }
    const cols = [C.cyan, C.coral, C.green, C.lilac, C.amber];
    A.slice(0, 5).forEach((a, k) => { g.strokeStyle = cols[k]; g.globalAlpha = 0.55; g.beginPath(); a.path.forEach(([x, y], i) => i ? g.lineTo(F.X(x), F.Y(y)) : g.moveTo(F.X(x), F.Y(y))); g.stroke(); g.globalAlpha = 1; });
    for (const a of A) { g.fillStyle = 'rgba(242,177,85,.75)'; g.fillRect(F.X(a.x) - 1.5, F.Y(a.y) - 1.5, 3, 3); }
    A.slice(0, 5).forEach((a, k) => drawAnt(g, F.X(a.x), F.Y(a.y), a.h, 9, cols[k], false, n));
    const rms = hist.length ? hist[hist.length - 1][1] : 0;
    g.setLineDash([6, 5]); g.strokeStyle = C.amber; g.lineWidth = 2; g.beginPath(); g.arc(F.X(0), F.Y(0), Math.sqrt(n) * F.S, 0, 7); g.stroke();
    g.setLineDash([]); g.strokeStyle = C.white; g.lineWidth = 1.5; g.beginPath(); g.arc(F.X(0), F.Y(0), rms * F.S, 0, 7); g.stroke(); g.lineWidth = 1;
    if (p.val.straight) { const d = Math.min(n, 60); g.strokeStyle = C.coral; g.lineWidth = 2; g.beginPath(); g.moveTo(F.X(0), F.Y(0)); g.lineTo(F.X(d), F.Y(0)); g.stroke(); g.lineWidth = 1; drawAnt(g, F.X(d), F.Y(0), 0, 11, C.coral); if (n > 60) label(g, `곧장 ${n}걸음 → ${n} (화면 밖)`, F.X(36), F.Y(0) - 14, C.coral, 12); }
    g.fillStyle = C.white; g.font = '700 15px sans-serif'; g.textAlign = 'center'; g.fillText('집', F.X(0), F.Y(0) + 5);
    g.restore();
    label(g, '주황 점선 = √n,  흰 원 = 실제 제곱 평균 거리', 12, 22, C.text, 13);
    // 오른쪽: 거리 ↔ 걸음 수
    const x0 = 620, y0 = 40, w = 240, h = 300;
    g.strokeStyle = C.grid; g.strokeRect(x0 + 0.5, y0 + 0.5, w, h);
    const X = k => x0 + k / 400 * w, Y = v => y0 + h - v / 25 * h;
    g.strokeStyle = C.amber; g.setLineDash([4, 4]); g.beginPath(); for (let k = 0; k <= 400; k += 4) k ? g.lineTo(X(k), Y(Math.sqrt(k))) : g.moveTo(X(k), Y(0)); g.stroke(); g.setLineDash([]);
    g.strokeStyle = C.white; g.lineWidth = 2; g.beginPath(); hist.forEach(([k, v], i) => i ? g.lineTo(X(k), Y(v)) : g.moveTo(X(k), Y(v))); g.stroke(); g.lineWidth = 1;
    if (p.val.straight) { g.strokeStyle = C.coral; g.beginPath(); g.moveTo(X(0), Y(0)); g.lineTo(X(25), Y(25)); g.stroke(); }
    label(g, '거리 (세로, 0~25)', x0, y0 - 10, C.sub, 12); label(g, '걸음 수 n (가로, 0~400)', x0, y0 + h + 20, C.sub, 12);
    label(g, `${n}걸음`, x0 + w, y0 + h + 40, C.text, 14, 'right');
    p.read.textContent = `${n}걸음 · 개미 ${A.length}마리의 제곱 평균 거리 ${rms.toFixed(2)}  (√${n} = ${Math.sqrt(n).toFixed(2)}${p.val.box ? `,  따로 뽑으면 이론 √(2n/3) = ${Math.sqrt(2 * n / 3).toFixed(2)}` : ''})\n`
      + `곧장 걸으면 ${n} → 무작위 걷기는 ${n ? (n / Math.max(rms, 1e-9)).toFixed(1) : '-'}배 덜 멀리 감`;
  });
}
