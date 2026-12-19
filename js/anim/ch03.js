// 3장 실험: 더듬이 — 머리 방향 ±θ, 길이 s 앞의 두 끝에서 냄새를 재고 진한 쪽으로 돈다
import { panel, loop, C, label } from '../chapter.js';
import { antennae } from '../ant-core.js';
import { frame, drawAnt, arrowLine } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'ang', label: '더듬이 각도 θ (도)', min: 5, max: 90, step: 1, value: 35, dp: 0 },
    { key: 'len', label: '더듬이 길이 s', min: 0.3, max: 3, step: 0.05, value: 1.2 },
  ], toggles: [{ key: 'flip', label: '왼쪽·오른쪽 뒤바꾸기 (AI가 자주 하는 실수)', value: false }] });
  const g = p.g, F = frame(440, 210, 40);
  const trail = (x, z) => Math.exp(-((z - 2 * Math.sin(x / 3)) ** 2) / 0.8);
  let a, on, steps;
  const reset = () => { a = { x: -10, z: 1, h: 0 }; on = 0; steps = 0; };
  reset(); p.st.onReset = reset;
  const map = document.createElement('canvas'); map.width = 880; map.height = 420; const mg = map.getContext('2d');
  for (let py = 0; py < 420; py += 4) for (let px = 0; px < 880; px += 4) { const v = trail(F.ix(px + 2), F.iy(py + 2)); mg.fillStyle = `rgb(${11 + 150 * v | 0},${29 + 50 * v | 0},${43 + 70 * v | 0})`; mg.fillRect(px, py, 4, 4); }
  let L = 0, Rv = 0, turn = 0;
  loop(p, dt => {
    for (let k = 0; k < 3; k++) {
      const T = antennae(a.x, a.z, a.h, p.val.len, p.val.ang);
      L = trail(...T.L); Rv = trail(...T.R); if (p.val.flip) [L, Rv] = [Rv, L];
      turn = L > Rv ? 1 : Rv > L ? -1 : 0;
      a.h += turn * 0.35 * 0.33;
      a.x += 0.1 * Math.cos(a.h) * 0.9; a.z += 0.1 * Math.sin(a.h) * 0.9;
      steps++; if (trail(a.x, a.z) > 0.5) on++;
      if (a.x > 11.5 || a.x < -11.5 || Math.abs(a.z) > 5.4) { a.x = -10; a.z = 2 * Math.sin(-10 / 3) + 0.6; a.h = 0; }
    }
  }, () => {
    g.drawImage(map, 0, 0);
    const T = antennae(a.x, a.z, a.h, p.val.len, p.val.ang);
    g.strokeStyle = C.white; g.lineWidth = 1.5;
    for (const tip of [T.L, T.R]) { g.beginPath(); g.moveTo(F.X(a.x), F.Y(a.z)); g.lineTo(F.X(tip[0]), F.Y(tip[1])); g.stroke(); }
    g.lineWidth = 1;
    g.fillStyle = C.cyan; g.beginPath(); g.arc(F.X(T.L[0]), F.Y(T.L[1]), 6, 0, 7); g.fill();
    g.fillStyle = C.coral; g.beginPath(); g.arc(F.X(T.R[0]), F.Y(T.R[1]), 6, 0, 7); g.fill();
    drawAnt(g, F.X(a.x), F.Y(a.z), a.h, 20, C.amber, false, steps * 0.4);
    if (turn) arrowLine(g, F.X(a.x), F.Y(a.z) - 30, F.X(a.x) + 26 * Math.cos(a.h + turn * 1.2), F.Y(a.z) - 30 - 26 * Math.sin(a.h + turn * 1.2), C.amber);
    label(g, '밝은 띠 = 냄새 길 · 파랑 = 왼쪽 더듬이, 분홍 = 오른쪽 더듬이', 12, 22, C.text, 13);
    label(g, `왼쪽 ${L.toFixed(2)}  ${L > Rv ? '>' : L < Rv ? '<' : '='}  오른쪽 ${Rv.toFixed(2)}`, 12, 404, C.amber, 14);
    const hd = (a.h * 180 / Math.PI % 360 + 360) % 360;
    p.read.textContent = `머리 ${hd.toFixed(0)}도 · 왼쪽 끝 (${T.L[0].toFixed(2)}, ${T.L[1].toFixed(2)}) = (x + s·cos(h + θ), z + s·sin(h + θ))\n`
      + `${turn > 0 ? '왼쪽이 진함 → 왼쪽으로' : turn < 0 ? '오른쪽이 진함 → 오른쪽으로' : '같음 → 곧장'} · 걸음의 ${steps ? (on / steps * 100).toFixed(0) : 0}%가 길 위${p.val.flip ? ' (뒤바꿈: 진한 쪽을 피해 감)' : ''}`;
  });
}
