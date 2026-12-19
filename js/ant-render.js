// ant-render.js — 엔진이 계산한 개미·냄새·먹이를 글자로 그리기 (Three.js)
// 냄새 길은 숫자(진하기 0~9), 개미 몸은 자음(머리 ㅇ · 가슴 ㅁ · 배 ㅎ), 다리는 모음(ㅣ, ㅡ).
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { GLYPHS, G, KIND, WORLD, GW, GH } from './ant-core.js';

const COLS = 8, ROWS = 4, CELL = 64, MAX = 16000;

export function glyphAtlasCanvas() {
  const c = document.createElement('canvas');
  c.width = COLS * CELL; c.height = ROWS * CELL;
  const g = c.getContext('2d');
  g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = "700 50px 'Noto Sans KR','Noto Sans CJK KR','Apple SD Gothic Neo','Malgun Gothic','WenQuanYi Zen Hei',sans-serif";
  [...GLYPHS].forEach((ch, i) => g.fillText(ch, (i % COLS + 0.5) * CELL, (Math.floor(i / COLS) + 0.54) * CELL));
  return c;
}

function groundBackground() {               // 밤의 흙바닥: 가운데가 조금 밝은 짙은 갈색
  const c = document.createElement('canvas'); c.width = 512; c.height = 512;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(256, 200, 20, 256, 256, 400);
  grd.addColorStop(0, '#2a1d14'); grd.addColorStop(0.55, '#140d09'); grd.addColorStop(1, '#050302');
  g.fillStyle = grd; g.fillRect(0, 0, 512, 512);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; return t;
}

const VERT = /* glsl */`
attribute vec3 aColor; attribute float aSize; attribute float aGlyph;
uniform float uScale;
varying vec3 vColor; varying float vGlyph;
void main(){
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  float dist = -mv.z;
  float px = aSize * uScale / dist;
  gl_PointSize = max(2.0, px);
  vColor = aColor * (min(1.0, px / 2.0) * 0.6 + 0.4);
  vGlyph = aGlyph;
  gl_Position = projectionMatrix * mv;
}`;
const FRAG = /* glsl */`
uniform sampler2D uAtlas;
varying vec3 vColor; varying float vGlyph;
void main(){
  float col = mod(vGlyph, ${COLS}.0), row = floor(vGlyph / ${COLS}.0);
  vec2 uv = vec2((col + gl_PointCoord.x) / ${COLS}.0, 1.0 - (row + gl_PointCoord.y) / ${ROWS}.0);
  float a = texture2D(uAtlas, uv).r;
  if (a < 0.02) discard;
  gl_FragColor = vec4(vColor, a);
}`;

const COL = {
  home: [0.45, 0.80, 1.00], food: [1.00, 0.45, 0.62], ant: [1.00, 0.72, 0.42], antCarry: [1.00, 0.86, 0.55],
  cargo: [0.62, 1.00, 0.50], foodPile: [0.62, 1.00, 0.50], nest: [0.85, 0.75, 1.00], rock: [0.55, 0.52, 0.50], ground: [0.30, 0.22, 0.16],
};

// 무리(colony)를 점 목록으로 바꾸기: 그리기만 하고 계산은 바꾸지 않는다
export function buildPoints(col, buf, show = {}) {
  let n = 0;
  const put = (x, y, z, c, b, size, glyph) => {
    if (n >= MAX) return;
    buf.position[n * 3] = x; buf.position[n * 3 + 1] = y; buf.position[n * 3 + 2] = z;
    buf.color[n * 3] = c[0] * b; buf.color[n * 3 + 1] = c[1] * b; buf.color[n * 3 + 2] = c[2] * b;
    buf.size[n] = size; buf.glyph[n] = glyph; n++;
  };
  const cell = WORLD.cell, cap = col.p.maxTau;
  // 바닥 격자 (흐린 점) — 거리 감을 주기 위해
  if (show.ground !== false) for (let x = WORLD.x0; x <= WORLD.x1; x += 2) for (let z = WORLD.z0; z <= WORLD.z1; z += 2) put(x, 0, z, COL.ground, 0.35, 0.18, 28);
  // 냄새 길: 숫자로 진하기 표시 (집 냄새 = 파랑, 먹이 냄새 = 분홍)
  const layers = [];
  if (show.home !== false) layers.push([col.home.v, COL.home, 0.02]);
  if (show.food !== false) layers.push([col.food.v, COL.food, 0.05]);
  for (const [v, c, y] of layers) for (let j = 0; j < GH; j++) for (let i = 0; i < GW; i++) {
    const t = v[j * GW + i]; if (t < 0.25) continue;
    const d = Math.min(9, Math.floor(10 * Math.sqrt(t / cap)));
    put(WORLD.x0 + (i + 0.5) * cell, y, WORLD.z0 + (j + 0.5) * cell, c, 0.10 + 0.55 * Math.sqrt(t / cap), 0.36, d);
  }
  // 집: 'ㅂ' 고리 두 겹
  const N = col.nest;
  for (let r = 0; r < 2; r++) for (let k = 0; k < 18 + r * 8; k++) { const a = k / (18 + r * 8) * 6.283; put(N.x + Math.cos(a) * N.r * (0.6 + 0.45 * r), 0.1, N.z + Math.sin(a) * N.r * (0.6 + 0.45 * r), COL.nest, 0.9, 0.36, G.B); }
  // 먹이: 남은 양만큼 ● 무더기
  for (const f of col.foods) {
    const m = Math.min(40, Math.ceil(f.amount / 10));
    for (let k = 0; k < m; k++) { const a = k * 2.39996, rr = f.r * 0.9 * Math.sqrt((k + 0.5) / 40); put(f.x + Math.cos(a) * rr, 0.12 + 0.05 * (k % 3), f.z + Math.sin(a) * rr, COL.foodPile, 0.45, 0.32, G.FOOD); }
  }
  // 바위
  for (const r of col.rocks) {
    if (r.w) { for (let x = -r.w / 2; x <= r.w / 2 + 1e-6; x += 0.45) for (let z = -r.h / 2; z <= r.h / 2 + 1e-6; z += 0.45) put(r.x + x, 0.15, r.z + z, COL.rock, 0.8, 0.4, G.ROCK); }
    else for (let k = 0; k < 40; k++) { const a = k * 2.39996, rr = r.r * Math.sqrt((k + 0.5) / 40); put(r.x + Math.cos(a) * rr, 0.15, r.z + Math.sin(a) * rr, COL.rock, 0.8, 0.4, G.ROCK); }
  }
  // 개미: 머리 ㅇ · 가슴 ㅁ · 배 ㅎ, 다리 ㅣ 6개 (걸음에 따라 앞뒤로 흔들림)
  const S = show.antScale || 1;
  for (const a of col.ants) {
    const cx = Math.cos(a.h), sz = Math.sin(a.h), c = a.carry ? COL.antCarry : COL.ant;
    const P = (f, s) => [a.x + cx * f * S - sz * s * S, a.z + sz * f * S + cx * s * S];
    let q = P(0.32, 0); put(q[0], 0.22, q[1], c, 0.8, 0.30 * S, G.O);
    q = P(0.02, 0); put(q[0], 0.22, q[1], c, 0.7, 0.30 * S, G.M);
    q = P(-0.36, 0); put(q[0], 0.22, q[1], c, 0.7, 0.42 * S, G.H);
    for (let l = 0; l < 3; l++) for (const side of [-1, 1]) {
      const sw = 0.09 * Math.sin(a.phase + l * 2.1 + (side > 0 ? Math.PI : 0));
      q = P(0.14 - l * 0.16 + sw, side * 0.24); put(q[0], 0.16, q[1], c, 0.5, 0.20 * S, G.LEG_V);
    }
    if (a.carry) { q = P(0.6, 0); put(q[0], 0.26, q[1], COL.cargo, 0.9, 0.3 * S, G.FOOD); }
  }
  return n;
}

export function createView(container, col, opt = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: !!opt.capture });
  renderer.setPixelRatio(opt.pixelRatio ?? Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
  container.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  scene.background = groundBackground();
  const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 300);
  camera.position.set(0, 30, 26);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true; controls.target.set(0, 0, 0);
  controls.minDistance = 2; controls.maxDistance = 90; controls.maxPolarAngle = Math.PI * 0.47;

  const atlas = new THREE.CanvasTexture(glyphAtlasCanvas());
  atlas.colorSpace = THREE.NoColorSpace; atlas.generateMipmaps = true; atlas.minFilter = THREE.LinearMipmapLinearFilter;
  const uniforms = { uAtlas: { value: atlas }, uScale: { value: 500 } };
  new THREE.TextureLoader().load(new URL('../img/glyph_atlas.png', import.meta.url).href, t => {
    t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter;
    uniforms.uAtlas.value = t;            // 한글 글꼴이 없는 기기에서도 자모가 깨지지 않게
  }, undefined, () => {});
  const mat = new THREE.ShaderMaterial({ uniforms, vertexShader: VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
  const buf = { position: new Float32Array(MAX * 3), color: new Float32Array(MAX * 3), size: new Float32Array(MAX), glyph: new Float32Array(MAX) };
  const geo = new THREE.BufferGeometry();
  const A = (arr, k) => new THREE.BufferAttribute(arr, k).setUsage(THREE.DynamicDrawUsage);
  geo.setAttribute('position', A(buf.position, 3)); geo.setAttribute('aColor', A(buf.color, 3));
  geo.setAttribute('aSize', A(buf.size, 1)); geo.setAttribute('aGlyph', A(buf.glyph, 1));
  geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e4);
  const points = new THREE.Points(geo, mat); points.frustumCulled = false; scene.add(points);
  // 세계 테두리
  const edge = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints([[WORLD.x0, WORLD.z0], [WORLD.x1, WORLD.z0], [WORLD.x1, WORLD.z1], [WORLD.x0, WORLD.z1]].map(([x, z]) => new THREE.Vector3(x, 0, z))),
    new THREE.LineBasicMaterial({ color: 0x4a3626 }));
  scene.add(edge);

  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), col.p.glow, 0.4, 0.25);
  composer.addPass(bloom);

  let fitted = false;
  function resize() {
    const w = container.clientWidth, h = container.clientHeight;
    if (!fitted && !opt.capture && w / h < 1.2) {          // 세로로 긴 화면이면 조금 멀리서
      const k = Math.pow(1.2 / (w / h), 0.8);
      camera.position.sub(controls.target).multiplyScalar(k).add(controls.target);
    }
    fitted = true;
    renderer.setSize(w, h, false);
    renderer.domElement.style.width = w + 'px'; renderer.domElement.style.height = h + 'px';
    composer.setSize(w, h);
    camera.aspect = w / h; camera.updateProjectionMatrix();
    uniforms.uScale.value = renderer.getDrawingBufferSize(new THREE.Vector2()).y / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
  }
  resize();

  const show = { home: true, food: true, ground: true, antScale: 1, ...(opt.show || {}) };
  let follow = null;
  function render() {
    const n = buildPoints(col, buf, show);
    for (const k of ['position', 'aColor', 'aSize', 'aGlyph']) { const a = geo.attributes[k]; a.needsUpdate = true; a.clearUpdateRanges?.(); }
    geo.setDrawRange(0, n);
    bloom.strength = col.p.glow;
    if (follow) {                                            // 개미 한 마리를 부드럽게 따라감
      const tg = controls.target, dx = (follow.x - tg.x) * 0.08, dz = (follow.z - tg.z) * 0.08;
      tg.x += dx; tg.z += dz; camera.position.x += dx; camera.position.z += dz;
    }
    controls.update();
    composer.render();
    return n;
  }
  return {
    renderer, scene, camera, controls, bloom, composer, resize, render, uniforms, show,
    follow(a) { follow = a; },
    lookAt(x, z, dist, el = 0.9, az = 0) {
      controls.target.set(x, 0, z);
      camera.position.set(x + dist * Math.sin(az) * Math.cos(el), dist * Math.sin(el), z + dist * Math.cos(az) * Math.cos(el));
      camera.lookAt(controls.target);
    },
    pick(clientX, clientY) {                                   // 화면 위치 → 바닥(y = 0)의 자리
      const r = renderer.domElement.getBoundingClientRect();
      const v = new THREE.Vector2(((clientX - r.left) / r.width) * 2 - 1, -((clientY - r.top) / r.height) * 2 + 1);
      const ray = new THREE.Raycaster(); ray.setFromCamera(v, camera);
      const p = new THREE.Vector3(); return ray.ray.intersectPlane(new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), p) ? p : null;
    },
  };
}
