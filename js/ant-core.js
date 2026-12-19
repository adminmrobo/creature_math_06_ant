// ant-core.js — 개미 엔진 (계산만 하고 그리지는 않는다)
// creature_math_06_ant · 글 안상선 ((주)M-Robo)
//
// 이 파일 하나에 개미 무리를 움직이는 수학이 모두 들어 있다.
//   1장 무작위 걷기   : Ant.step() 의 wander  — 길을 모르면 아무 방향으로나 (n걸음 뒤 거리 ≈ √n)
//   2장 증발          : Colony.evaporate()  — 1초마다 남은 양의 ρ(10%)가 날아감: τ × (1 − ρ)^t
//   3장 더듬이        : antennae()          — 머리 방향 ±35도, 1.2 앞의 두 끝에서 냄새를 잼 (cos, sin)
//   4장 갈림길의 확률 : choose()            — p = (k + τ)^α ÷ Σ (k + τ)^α
//   5장 강화          : 짧은 길은 같은 시간에 더 자주 오가서 냄새가 더 쌓임 (되먹임)
//   6장 균형          : 더하기 Δ와 날아감 ρ가 맞서면 τ → Δ ÷ ρ (등비급수)
//   7장 최단 경로     : aco()               — 확률 선택 + 증발 + 1/길이 만큼 쌓기 = 개미 군집 최적화

export const DEFAULTS = {
  ants: 120,         // 개미 수
  speed: 3.0,        // 1초에 가는 거리
  wander: 0.5,       // 1장: 머리 방향이 무작위로 흔들리는 세기 (1초에 라디안, √시간에 비례)
  evap: 0.1,         // 2장: 1초에 날아가는 비율 ρ
  sensorAngle: 35,   // 3장: 더듬이가 벌어진 각도(도)
  sensorDist: 1.2,   // 3장: 더듬이 길이
  alpha: 2,          // 4장: 냄새 차이를 얼마나 크게 볼지 (지수)
  k: 0.2,            // 4장: 냄새 없는 쪽에도 주는 기본 점수
  turn: 32,          // 한 번에 꺾는 각도(도)
  think: 0.15,       // 몇 초마다 더듬이로 방향을 고를지
  deposit: 1.0,      // 6장: 1초에 한 칸에 더하는 냄새 Δ
  fade: 0.95,        // 출발한 지 1초 지날 때마다 남기는 양 × 0.95
  maxTau: 30,        // 한 칸에 쌓일 수 있는 최대 냄새 (그리기용 상한)
  glow: 0.45,
};

// 세계: 가로 -20 ~ 20, 세로 -12 ~ 12. 냄새는 0.5 간격 칸(80 × 48)에 담는다.
export const WORLD = { x0: -20, x1: 20, z0: -12, z1: 12, cell: 0.5 };
export const GW = Math.round((WORLD.x1 - WORLD.x0) / WORLD.cell), GH = Math.round((WORLD.z1 - WORLD.z0) / WORLD.cell);

// 글자 모양 번호 (그리기 쪽 글자판과 같은 순서)
// 0~9: 숫자(냄새 진하기), 10~23: 자음 ㄱ~ㅎ(개미 몸), 24~29: 모음 ㅏㅓㅗㅜㅡㅣ(다리), 30: ●(먹이), 31: ◆(바위)
export const GLYPHS = '0123456789ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎㅏㅓㅗㅜㅡㅣ●◆';
export const G = { O: 17, M: 14, H: 23, B: 15, LEG_V: 29, LEG_H: 28, FOOD: 30, ROCK: 31 };
export const KIND = { TRAIL_HOME: 0, TRAIL_FOOD: 1, ANT: 2, CARGO: 3, FOOD: 4, NEST: 5, ROCK: 6, GROUND: 7 };

export function rng(seed) {                        // 같은 씨앗이면 늘 같은 난수 (영상 재현용)
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export function gauss(R) {                         // 평균 0, 표준편차 1인 난수 (박스–뮬러)
  const u = Math.max(1e-12, R()), v = R();
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
}

// ── 1장. 무작위 걷기: 한 걸음마다 아무 방향 → n걸음 뒤 거리의 제곱 평균은 n (거리 ≈ √n) ──
export function randomWalk(n, R, step = 1) {
  let x = 0, z = 0;
  for (let i = 0; i < n; i++) { const a = R() * 2 * Math.PI; x += step * Math.cos(a); z += step * Math.sin(a); }
  return [x, z];
}

// ── 2장. 증발: 1초에 비율 ρ가 날아감 → dt초 동안은 (1 − ρ)^dt 가 남음 ─────────────
export const keepFactor = (rho, dt) => Math.pow(1 - rho, dt);
export const halfLife = rho => Math.log(0.5) / Math.log(1 - rho);

// ── 3장. 더듬이: 머리 방향 h에서 ±θ, 길이 s 앞의 두 끝 ─────────────────────────
export function antennae(x, z, h, s = 1.2, thetaDeg = 35) {
  const t = thetaDeg * Math.PI / 180;
  return { L: [x + s * Math.cos(h + t), z + s * Math.sin(h + t)], R: [x + s * Math.cos(h - t), z + s * Math.sin(h - t)] };
}

// ── 4장. 갈림길의 확률: 길마다 점수 (k + τ)^α, 고를 확률 = 내 점수 ÷ 점수 합 ──────────
export function chooseProbs(taus, k = 1, alpha = 2) {
  const w = taus.map(t => Math.pow(k + t, alpha)), s = w.reduce((a, b) => a + b, 0);
  return w.map(x => x / s);
}
export function choose(taus, R, k = 1, alpha = 2) {
  const p = chooseProbs(taus, k, alpha); let u = R();
  for (let i = 0; i < p.length; i++) { u -= p[i]; if (u <= 0) return i; }
  return p.length - 1;
}

// ── 6장. 균형: 매초 Δ를 더하고 ρ가 날아가면 τ(n) = Δ(1 − (1 − ρ)^n) ÷ ρ → Δ ÷ ρ ────────
export const steadyLevel = (delta, rho) => delta / rho;
export const levelAfter = (delta, rho, n) => delta * (1 - Math.pow(1 - rho, n)) / rho;

// ── 7장. 개미 군집 최적화 (여러 곳을 모두 들르는 가장 짧은 길) ──────────────────────
// pts: [[x, z], …] (0번 = 개미집). 한 회 = 개미 ants마리가 4장 확률로 한 바퀴씩 → 증발 → 1/길이 만큼 쌓기
export function makeACO(pts, opt = {}) {
  const n = pts.length, o = { alpha: 1, beta: 2, rho: 0.1, ants: 10, seed: 1, ...opt };
  const D = pts.map(a => pts.map(b => Math.hypot(a[0] - b[0], a[1] - b[1])));
  const tau = pts.map(() => pts.map(() => 1));
  const R = rng(o.seed);
  const len = r => r.reduce((s, a, i) => s + D[a][r[(i + 1) % n]], 0);
  const S = { n, D, tau, best: null, bestLen: Infinity, round: 0, walks: 0, last: [], o, len };
  S.step = () => {
    const tours = [];
    for (let a = 0; a < o.ants; a++) {
      const r = [0], left = new Set(pts.map((_, i) => i).slice(1));
      while (left.size) {
        const i = r[r.length - 1], cand = [...left];
        const w = cand.map(j => Math.pow(tau[i][j], o.alpha) * Math.pow(1 / D[i][j], o.beta));
        const s = w.reduce((x, y) => x + y, 0); let u = R() * s, pick = cand[cand.length - 1];
        for (let q = 0; q < cand.length; q++) { u -= w[q]; if (u <= 0) { pick = cand[q]; break; } }
        r.push(pick); left.delete(pick);
      }
      tours.push([r, len(r)]);
    }
    for (const row of tau) for (let j = 0; j < n; j++) row[j] *= 1 - o.rho;          // 2장: 증발
    for (const [r, L] of tours) for (let i = 0; i < n; i++) { const a = r[i], b = r[(i + 1) % n]; tau[a][b] += 1 / L; tau[b][a] += 1 / L; }   // 5장
    for (const [r, L] of tours) if (L < S.bestLen - 1e-9) { S.bestLen = L; S.best = r; }
    S.round++; S.walks += o.ants; S.last = tours;
    return S;
  };
  return S;
}

// ── 냄새 칸 ────────────────────────────────────────────────────────────────
export class Field {
  constructor() { this.v = new Float32Array(GW * GH); }
  idx(x, z) {
    const i = Math.floor((x - WORLD.x0) / WORLD.cell), j = Math.floor((z - WORLD.z0) / WORLD.cell);
    return i < 0 || j < 0 || i >= GW || j >= GH ? -1 : j * GW + i;
  }
  get(x, z) { const k = this.idx(x, z); return k < 0 ? 0 : this.v[k]; }
  add(x, z, a, cap) { const k = this.idx(x, z); if (k >= 0) this.v[k] = Math.min(cap, this.v[k] + a); }
  scale(f) { const v = this.v; for (let i = 0; i < v.length; i++) v[i] *= f; }
  clear() { this.v.fill(0); }
}

// ── 개미 한 마리 ──────────────────────────────────────────────────────────
export class Ant {
  constructor(col, R) {
    this.c = col; const n = col.nest;
    this.x = n.x + (R() - 0.5) * 0.6; this.z = n.z + (R() - 0.5) * 0.6;
    this.h = R() * Math.PI * 2; this.want = this.h;
    this.carry = false; this.clock = R() * col.p.think; this.phase = R() * 6.283; this.trip = 0;
  }
  step(dt) {
    const c = this.c, p = c.p, R = c.R;
    // 1장: 무작위 흔들림 — 걸음마다 머리 방향이 조금씩 무작위로 (√dt 에 비례)
    this.want += p.wander * gauss(R) * Math.sqrt(dt);
    // 3·4장: think초마다 더듬이 세 방향(왼쪽·가운데·오른쪽)의 냄새로 확률 선택
    this.clock -= dt;
    if (this.clock <= 0) {
      this.clock += p.think;
      const F = this.carry ? c.home : c.food, s = p.sensorDist, t = p.sensorAngle * Math.PI / 180;
      const read = a => F.get(this.x + s * Math.cos(this.h + a), this.z + s * Math.sin(this.h + a));
      const taus = [read(t), read(0), read(-t)];
      if (taus[0] + taus[1] + taus[2] > 0.02) {
        const k = choose(taus, R, p.k, p.alpha);
        this.want = this.h + [1, 0, -1][k] * p.turn * Math.PI / 180;
      }
      // 눈앞 목표: 먹이(찾는 중) 또는 집(나르는 중)이 가까우면 곧장
      const goal = this.carry ? c.nest : c.nearestFood(this.x, this.z);
      if (goal && Math.hypot(goal.x - this.x, goal.z - this.z) < (goal.r || 1) + 2.2) this.want = Math.atan2(goal.z - this.z, goal.x - this.x);
    }
    let dh = this.want - this.h; dh = Math.atan2(Math.sin(dh), Math.cos(dh));
    this.h += Math.max(-1, Math.min(1, dh * 8 * dt)) * 1;
    // 걷기 + 벽·바위에 부딪히면 튕기기
    let nx = this.x + Math.cos(this.h) * p.speed * dt, nz = this.z + Math.sin(this.h) * p.speed * dt;
    if (nx < WORLD.x0 + 0.3 || nx > WORLD.x1 - 0.3) { this.h = Math.PI - this.h; this.want = this.h; nx = this.x; }
    if (nz < WORLD.z0 + 0.3 || nz > WORLD.z1 - 0.3) { this.h = -this.h; this.want = this.h; nz = this.z; }
    if (c.blocked(nx, nz)) { this.h += Math.PI * (0.5 + R()); this.want = this.h; nx = this.x; nz = this.z; }
    this.x = nx; this.z = nz; this.phase += dt * p.speed * 6; this.trip += dt;
    // 6장: 지나간 칸에 냄새 더하기 — 찾는 중이면 '집 냄새', 나르는 중이면 '먹이 냄새'
    // 출발점(집 또는 먹이)에서 멀어질수록 조금씩 덜 남긴다 → 냄새가 출발점 쪽으로 진해져 방향이 생긴다
    (this.carry ? c.food : c.home).add(this.x, this.z, p.deposit * dt * 10 * Math.pow(p.fade, this.trip), p.maxTau);
    // 먹이 집기 / 내려놓기
    if (!this.carry) {
      const f = c.nearestFood(this.x, this.z);
      if (f && Math.hypot(f.x - this.x, f.z - this.z) < f.r) { this.carry = true; f.amount--; this.h += Math.PI; this.want = this.h; this.trip = 0; c.picked++; }
    } else if (Math.hypot(c.nest.x - this.x, c.nest.z - this.z) < c.nest.r) {
      this.carry = false; this.h += Math.PI; this.want = this.h; c.delivered++; c.log.push(c.time); this.trip = 0;
    }
  }
}

// ── 개미 무리 (집·먹이·바위·냄새 두 겹) ───────────────────────────────────────
export class Colony {
  constructor(opt = {}, init = {}) {
    this.p = { ...DEFAULTS, ...opt };
    this.R = rng(init.seed ?? 6);
    this.nest = { x: init.nestX ?? -14, z: init.nestZ ?? 0, r: 1.4 };
    this.foods = (init.foods || [{ x: 13, z: 7 }, { x: 11, z: -8 }]).map(f => ({ r: 1.2, amount: 400, ...f }));
    this.rocks = init.rocks || [];
    this.home = new Field(); this.food = new Field();
    this.ants = []; this.time = 0; this.delivered = 0; this.picked = 0; this.log = [];
    this.setCount(this.p.ants);
  }
  setCount(n) {
    while (this.ants.length < n) this.ants.push(new Ant(this, this.R));
    this.ants.length = Math.min(this.ants.length, n); this.p.ants = n;
  }
  nearestFood(x, z) {
    let best = null, d = 1e9;
    for (const f of this.foods) { if (f.amount <= 0) continue; const e = Math.hypot(f.x - x, f.z - z); if (e < d) { d = e; best = f; } }
    return best;
  }
  blocked(x, z) {
    for (const r of this.rocks) {
      if (r.w) { if (Math.abs(x - r.x) < r.w / 2 && Math.abs(z - r.z) < r.h / 2) return true; }
      else if (Math.hypot(x - r.x, z - r.z) < r.r) return true;
    }
    return false;
  }
  evaporate(dt) { const f = keepFactor(this.p.evap, dt); this.home.scale(f); this.food.scale(f); }   // 2장
  step(dt) {
    this.time += dt;
    for (const a of this.ants) a.step(dt);
    this.evaporate(dt);
    this.foods = this.foods.filter(f => f.amount > 0 || f.keep);
    while (this.log.length && this.log[0] < this.time - 10) this.log.shift();
  }
  rate() { return this.log.length / Math.min(10, Math.max(1, this.time)); }   // 최근 10초 동안 1초에 나른 먹이
  carrying() { return this.ants.filter(a => a.carry).length; }
  clearTrails() { this.home.clear(); this.food.clear(); }
}
