// 장 실험 공통: 좌표 바꾸기, 글자 개미 그리기, 숫자 냄새 칸 그리기
import { C } from '../chapter.js';

// 화면 좌표 (px) ↔ 수학 좌표: 가운데 (cx, cy), 1 = S 픽셀 (세로는 위가 +)
export function frame(cx, cy, S) { return { X: x => cx + x * S, Y: y => cy - y * S, ix: px => (px - cx) / S, iy: py => (cy - py) / S, S }; }

const FONT = "'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif";
// 글자 개미: 머리 ㅇ · 가슴 ㅁ · 배 ㅎ, 다리 ㅣ (화면 좌표, 머리 방향 h는 수학 각도)
export function drawAnt(g, x, y, h, size = 14, col = C.amber, carry = false, phase = 0) {
  g.save(); g.translate(x, y); g.rotate(-h);
  g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle';
  const t = (s, px, py, k = 1) => { g.font = `700 ${size * k}px ${FONT}`; g.fillText(s, px, py); };
  for (let l = 0; l < 3; l++) for (const sd of [-1, 1]) { const sw = size * 0.18 * Math.sin(phase + l * 2.1 + (sd > 0 ? Math.PI : 0)); g.globalAlpha = 0.75; t('ㅣ', size * (0.3 - l * 0.45) + sw, sd * size * 0.62, 0.62); }
  g.globalAlpha = 1;
  t('ㅇ', size * 0.85, 0, 0.8); t('ㅁ', 0, 0, 0.8); t('ㅎ', -size * 1.0, 0, 1.05);
  if (carry) { g.fillStyle = C.green; t('●', size * 1.65, 0, 0.8); }
  g.restore();
}

// 냄새 칸 하나: 진하기 0~1 → 숫자 0~9, 진할수록 밝게
export function digitCell(g, x, y, v, size = 12, col = [255, 122, 156]) {
  if (v < 0.02) return;
  const d = Math.min(9, Math.floor(v * 10)), a = 0.25 + 0.75 * Math.min(1, v);
  g.fillStyle = `rgba(${col[0]},${col[1]},${col[2]},${a})`; g.font = `700 ${size}px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText(String(d), x, y);
}

export function arrowLine(g, x1, y1, x2, y2, col, w = 2) {
  g.strokeStyle = col; g.fillStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.stroke();
  const a = Math.atan2(y2 - y1, x2 - x1); g.beginPath(); g.moveTo(x2, y2); g.lineTo(x2 - 9 * Math.cos(a - 0.4), y2 - 9 * Math.sin(a - 0.4)); g.lineTo(x2 - 9 * Math.cos(a + 0.4), y2 - 9 * Math.sin(a + 0.4)); g.fill(); g.lineWidth = 1;
}

// 작은 꺾은선 그래프 상자
export function plotBox(g, x, y, w, h, series, { ymax = 1, xmax = 1, title = '', lines = [] } = {}) {
  g.fillStyle = 'rgba(255,255,255,.04)'; g.fillRect(x, y, w, h);
  g.strokeStyle = C.grid; g.strokeRect(x + 0.5, y + 0.5, w, h);
  const X = t => x + t / xmax * w, Y = v => y + h - Math.min(1, Math.max(0, v / ymax)) * h;
  for (const [v, col, dash] of lines) { g.strokeStyle = col; g.setLineDash(dash || [4, 4]); g.beginPath(); g.moveTo(x, Y(v)); g.lineTo(x + w, Y(v)); g.stroke(); g.setLineDash([]); }
  for (const { pts, col, dash, lw } of series) {
    g.strokeStyle = col; g.lineWidth = lw || 2; g.setLineDash(dash || []); g.beginPath();
    pts.forEach(([t, v], i) => i ? g.lineTo(X(t), Y(v)) : g.moveTo(X(t), Y(v))); g.stroke(); g.setLineDash([]); g.lineWidth = 1;
  }
  return { X, Y };
}
