**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# creature_math_06_ant · 개미 수학 연구실

> 숫자와 한글 자모로 만든 개미 무리가 지도도 대장도 없이 개미집과 먹이 사이에 길을 냅니다. 무작위로 걷고, 냄새를 남기고, 냄새는 날아가고, 갈림길에서는 확률로 고릅니다. 코드 한 줄마다 어떤 수학이 들어 있는지 값을 직접 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

생물 수학 시리즈 6편 · 1편 [해파리](https://github.com/adminmrobo/creature_math_01_jellyfish) · 2편 [슬라임](https://github.com/adminmrobo/creature_math_02_slime) · 3편 [아메바](https://github.com/adminmrobo/creature_math_03_amoeba) · 4편 [바이러스](https://github.com/adminmrobo/creature_math_04_virus)

![3D 놀이터: 개미집에서 먹이 두 곳까지 숫자로 된 냄새 길](img/preview_many.webp)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/creature_math_06_ant/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/creature_math_06_ant/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/creature_math_06_ant/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/creature_math_06_ant/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/creature_math_06_ant/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/creature_math_06_ant/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/creature_math_06_ant/index.vi.html) |
<!-- /i18n:langtable -->

## 들어 있는 것

| 파일 | 하는 일 |
|---|---|
| `index.html` | 첫 화면 — 표지, 3줄 소개, 그림 목차 카드, 영상 모음, 참고 학습 링크, 지식 색인 |
| `playground.html` | 3D 놀이터 — 마우스로 돌려 보고, 걷기·증발·더듬이·냄새 따르기 값을 바꿔 보기. 30·120·300마리, 두 갈래 다리, 먹이 옮기기, 나른 먹이 그래프 |
| `js/ant-core.js` | 개미 엔진 — 계산만 담당 (그리기와 분리되어 해설 페이지·영상이 같은 식을 씀) |
| `js/ant-render.js` | Three.js로 점마다 글자를 찍고 빛 번짐을 입힘 |
| `js/vendor/three/` | Three.js r187 (MIT) — 인터넷 연결 없이도 열리도록 함께 넣음 |

개미는 머리 ㅇ · 가슴 ㅁ · 배 ㅎ, 다리 ㅣ로, 냄새 길은 숫자 0~9로 되어 있습니다. 가까이 가 보면 보입니다.

![가까이 보기](img/preview_zoom.webp)

## 개미 속 수학 (해설 페이지의 7개 장)

| 장 | 엔진 속 이름 | 하는 일 | 수학 |
|---|---|---|---|
| 1 | `randomWalk`, `wander` | 정찰 개미가 방향을 아무렇게나 골라 걸음 — n걸음 뒤 평균 거리 ≈ √n | 무작위 걷기 |
| 2 | `keepFactor`, `halfLife`, `evap` | 냄새가 1초마다 남은 양의 ρ만큼 날아감 — (1 − ρ)ⁿ, 반감기 | 지수 감소 |
| 3 | `antennae`, `sensorAngle`, `sensorDist` | 두 더듬이 끝 (s cos θ, ±s sin θ)의 냄새를 비교해 진한 쪽으로 돎 | 삼각함수 |
| 4 | `chooseProbs`, `choose`, `alpha`, `k` | 갈림길에서 (k + τ)^α에 비례하는 확률로 고름 | 확률과 비율 |
| 5 | `Ant.step`, `deposit`, `fade` | 짧은 길은 빨리 돌아와 냄새가 먼저 쌓이고 더 많이 선택됨 | 양의 되먹임 |
| 6 | `steadyLevel`, `levelAfter` | 쌓임 Δ와 날아감 ρ가 맞서는 높이 Δ ÷ ρ — 1 + 0.9 + 0.81 + … = 10 | 등비급수 |
| 7 | `makeACO` | 여러 곳을 들르는 짧은 길을 가상 개미로 찾음 — 10곳이면 9! ÷ 2 = 181,440가지 | 경우의 수, 개미 군집 최적화 |

## 직접 열어 보기

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

주소 뒤에 `?n=300`을 붙이면 300마리로, `?bridge=1`이면 두 갈래 다리로 시작합니다. `?evap=0.25`, `?alpha=4`처럼 값을 미리 정할 수도 있습니다.

## 구성

1. ✅ 엔진 + 3D 놀이터 (`playground.html`)
2. ✅ 해설 7개 장 (`ch01.html` ~ `ch07.html`) — 상황 대화, 조수 수식, 다이어그램, 실험 애니메이션, 일상·한계, 파이썬 코드(`python/`), 코드를 만드는 프롬프트와 AI 판단 코너, 확인 질문 3개, 15초 쇼츠
3. ✅ 실전 연습장 (`practice/`) — 물류 센터 · 로봇 탐사대 · 놀이공원 동선 관리실, 미션 9개
4. ✅ 영상
   - `video/ant_build.mp4` — 40초 세로, 코드 한 줄마다 완성되는 개미 무리 (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 장별 15초 쇼츠 (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — 초파리의 NG 모음 30초 (`video/short.html?ng=1`): 가로·세로 따로 뽑기, 같은 양 빼기, 더듬이 뒤바꾸기, 진한 쪽만 고르기
   - `video/cinematic_16x9.mp4` — 가로 30초 시네마틱, 개미 300마리 (`video/cinematic.html`)
   - 녹화: `node build/record_video.js "<영상 페이지 주소>?capture" <출력.mp4> 720 1280` (playwright + ffmpeg)
5. ✅ 수업 자료
   - `worksheet/ch01~07.html` — 인쇄용 활동지(질문 3개, 실험 기록표, AI 결과 확인표, 교사용 답)
   - `python/notebooks/*.ipynb` — Colab에서 설치 없이 실행 (장 페이지 ⑥의 링크)
   - `python/check_ai.py` — 프롬프트로 AI가 만든 코드를 실행해 기준값과 대조: `python check_ai.py ch07 ai.py`
6. ✅ 지식 색인·꾸러미 `data/ontology.json`(서지 포함), 페이지 빌드 `python3 build/build.py`

## 그림

`img/`의 표지와 장면 그림 4장은 GPT 이미지 생성(CHIBI 스타일)으로 만들었습니다(요청 목록 `img/jobs/gpt_jobs_r1.jsonl`, 개미 봇 설정 시트 `img/refs/ref_antbot_sheet.png`). 연구실 공통 수위 기준을 따랐습니다.

![연구실 식구 표지](img/cover_ant.webp)

![모아가 놓은 짧은 다리와 긴 다리 가운데 개미 봇들이 짧은 다리로 건너는 장면](img/scene_03_moa_bridge.webp)

## 참고

- Deneubourg, J.-L., Aron, S., Goss, S. & Pasteels, J. M. (1990). The self-organizing exploratory pattern of the Argentine ant. *Journal of Insect Behavior* 3, 159–168. — 갈림길 선택 확률
- Goss, S., Aron, S., Deneubourg, J.-L. & Pasteels, J. M. (1989). Self-organized shortcuts in the Argentine ant. *Naturwissenschaften* 76, 579–581. — 두 다리 실험
- Dorigo, M., Maniezzo, V. & Colorni, A. (1996). Ant System: optimization by a colony of cooperating agents. *IEEE Trans. SMC-B* 26(1), 29–41. — 개미 군집 최적화
- Pearson, K. (1905). The Problem of the Random Walk. *Nature* 72, 294. — 무작위 걷기
- three.js — https://threejs.org (MIT)

---

<a id="en"></a>

# creature_math_06_ant · Ant Math Lab

> An ant colony made of numbers and Hangul jamo builds a path between the anthill and food with no map and no leader. They walk randomly, leave scent, the scent fades, and at forks they choose by probability. It's a lab content piece where you check which math is in each line of code by changing values yourself.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · Ahn Sangsun

Creature Math series, 6 parts · Part 1 [Jellyfish](https://github.com/adminmrobo/creature_math_01_jellyfish) · Part 2 [Slime](https://github.com/adminmrobo/creature_math_02_slime) · Part 3 [Amoeba](https://github.com/adminmrobo/creature_math_03_amoeba) · Part 4 [Virus](https://github.com/adminmrobo/creature_math_04_virus)

![3D playground: scent trails between an ant nest and two food sources, shown as numbers](img/preview_many.webp)

## Language

This series is available in the original Korean and in 6 translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language edition. If you open a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open that language directly.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/creature_math_06_ant/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/creature_math_06_ant/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/creature_math_06_ant/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/creature_math_06_ant/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/creature_math_06_ant/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/creature_math_06_ant/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/creature_math_06_ant/index.vi.html) |
<!-- /i18n:langtable -->

## What's included

| Files | What it does |
|---|---|
| `index.html` | Front page — cover, three-line intro, figure index cards, video collection, reference links, knowledge index |
| `playground.html` | 3D playground — drag to rotate, change walking, evaporation, antennae, and scent-following values. 30, 120, or 300 ants, two-branch bridge, carrying food, carried-food graph |
| `js/ant-core.js` | Ant engine — handles only the calculations (separate from drawing, so the explanation pages and videos use the same formulas) |
| `js/ant-render.js` | Draws each dot as a character with Three.js and adds a glow |
| `js/vendor/three/` | Three.js r187 (MIT) — bundled so it opens without an internet connection |

The ant is made of a head ㅇ · chest ㅁ · abdomen ㅎ, legs ㅣ, and the scent trail is made of digits 0–9. Get close and you can see it.

![Close-up view](img/preview_zoom.webp)

## Math inside the ant (7 chapters of explanation pages)

| Chapter | Name inside the engine | What it does | Math |
|---|---|---|---|
| 1 | `randomWalk`, `wander` | Scout ants pick directions at random — average distance after n steps ≈ √n | Random walk |
| 2 | `keepFactor`, `halfLife`, `evap` | Scent fades by ρ of what remains every second — (1 − ρ)ⁿ, half-life | Exponential decay |
| 3 | `antennae`, `sensorAngle`, `sensorDist` | Compare scent at the two antenna tips (s cos θ, ±s sin θ) and turn toward the stronger side | Trigonometric functions |
| 4 | `chooseProbs`, `choose`, `alpha`, `k` | At a fork, choose with probability proportional to (k + τ)^α | Probabilities and ratios |
| 5 | `Ant.step`, `deposit`, `fade` | Shorter routes return sooner, so scent builds up first and they get chosen more | Positive feedback |
| 6 | `steadyLevel`, `levelAfter` | The height where deposit Δ and evaporation ρ balance, Δ ÷ ρ — 1 + 0.9 + 0.81 + … = 10 | Geometric series |
| 7 | `makeACO` | Finds short routes that visit several places using virtual ants — for 10 places, 9! ÷ 2 = 181,440 possibilities | Combinatorics, ant colony optimization |

## Open directly

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Add `?n=300` to the address to start with 300 ants, or `?bridge=1` for the two-branch bridge. You can also preset values such as `?evap=0.25` or `?alpha=4`.

## Contents

1. ✅ Engine + 3D playground (`playground.html`)
2. ✅ 7 explanation chapters (`ch01.html` ~ `ch07.html`) — situation dialogue, assistant formulas, diagrams, experiment animations, everyday examples and limits, Python code (`python/`), prompts for generating code and an AI judgment corner, 3 check questions, 15-second Shorts
3. ✅ Practice room (`practice/`) — logistics center · robot scouting team · amusement park route control room, 9 missions
4. ✅ Videos
   - `video/ant_build.mp4` — 40-second vertical video, an ant swarm built one line of code at a time (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 15-second Shorts per chapter (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — 30-second fruit fly NG reel (`video/short.html?ng=1`): separate horizontal and vertical sampling, subtracting the same amount, swapping antennae, choosing only the stronger side
   - `video/cinematic_16x9.mp4` — 30-second horizontal cinematic, 300 ants (`video/cinematic.html`)
   - 녹화: `node build/record_video.js "<영상 페이지 주소>?capture" <출력.mp4> 720 1280` (playwright + ffmpeg)
5. ✅ Classroom materials
   - `worksheet/ch01~07.html` — printable worksheets (3 questions, experiment record sheet, AI result check sheet, teacher answers)
   - `python/notebooks/*.ipynb` — run in Colab with no installation (links in step ⑥ of each chapter page)
   - `python/check_ai.py` — runs code written by AI from a prompt and compares it with reference values: `python check_ai.py ch07 ai.py`
6. ✅ Knowledge index and bundle `data/ontology.json` (including bibliography), page build with `python3 build/build.py`

## Figure

The cover and four scene illustrations in `img/` were made with GPT image generation (CHIBI style) (request list `img/jobs/gpt_jobs_r1.jsonl`, ant bot character sheet `img/refs/ref_antbot_sheet.png`). The lab-wide content rating standard was followed.

![Lab family cover](img/cover_ant.webp)

![Scene where Moa has placed a short bridge and a long bridge, and the ant bots cross on the short one](img/scene_03_moa_bridge.webp)

## References

- Deneubourg, J.-L., Aron, S., Goss, S. & Pasteels, J. M. (1990). The self-organizing exploratory pattern of the Argentine ant. *Journal of Insect Behavior* 3, 159–168. — fork choice probabilities
- Goss, S., Aron, S., Deneubourg, J.-L. & Pasteels, J. M. (1989). Self-organized shortcuts in the Argentine ant. *Naturwissenschaften* 76, 579–581. — two-branch experiment
- Dorigo, M., Maniezzo, V. & Colorni, A. (1996). Ant System: optimization by a colony of cooperating agents. *IEEE Trans. SMC-B* 26(1), 29–41. — ant colony optimization
- Pearson, K. (1905). The Problem of the Random Walk. *Nature* 72, 294. — random walk
- three.js — https://threejs.org (MIT)

---

<a id="zh"></a>

# creature_math_06_ant · 蚂蚁数学实验室

> 由数字与韩文字母组成的蚂蚁群，没有地图也没有领队，在蚁穴与食物之间开辟道路。它们随机行走、留下气味，气味会消失，在岔路口按概率选择。这是一个实验室内容，可以通过直接改变数值，确认每一行代码里包含什么数学。

文：安相善（(株)M-Robo 代表） · Ahn Sangsun

生物数学系列 6 篇 · 第1篇 [水母](https://github.com/adminmrobo/creature_math_01_jellyfish) · 第2篇 [史莱姆](https://github.com/adminmrobo/creature_math_02_slime) · 第3篇 [变形虫](https://github.com/adminmrobo/creature_math_03_amoeba) · 第4篇 [病毒](https://github.com/adminmrobo/creature_math_04_virus)

![3D 游乐场：蚂蚁窝到两处食物之间用数字表示的气味路径](img/preview_many.webp)

## 语言

本系列提供韩语原版及 6 种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角 🌐 横幅中选择即可。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译文地址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/creature_math_06_ant/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/creature_math_06_ant/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/creature_math_06_ant/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/creature_math_06_ant/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/creature_math_06_ant/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/creature_math_06_ant/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/creature_math_06_ant/index.vi.html) |
<!-- /i18n:langtable -->

## 包含的内容

| 文件 | 主要功能 |
|---|---|
| `index.html` | 首页 — 封面、3 行简介、图片目录卡片、视频合集、参考学习链接、知识索引 |
| `playground.html` | 3D 游乐场 — 用鼠标旋转观察，调节行走、蒸发、触角和气味跟随的数值。可选 30、120、300 只，双路径桥，搬运食物，以及搬运量图表 |
| `js/ant-core.js` | 蚂蚁引擎 — 只负责计算（与绘图分离，因此解说页和视频使用相同的公式） |
| `js/ant-render.js` | 用 Three.js 为每个点绘制字符并加上光晕效果 |
| `js/vendor/three/` | Three.js r187 (MIT) — 随包提供，无需联网即可打开 |

蚂蚁由头 ㅇ、胸 ㅁ、腹 ㅎ，脚 ㅣ 组成，气味的路线用数字 0~9 表示。走近看就能看到。

![靠近观看](img/preview_zoom.webp)

## 蚂蚁中的数学（解说页的 7 章）

| 章 | 引擎中的名称 | 主要功能 | 数学 |
|---|---|---|---|
| 1 | `randomWalk`, `wander` | 侦察蚂蚁随机选择方向行走 — n 步后的平均距离 ≈ √n | 随机游走 |
| 2 | `keepFactor`, `halfLife`, `evap` | 气味每秒按剩余量的 ρ 消散 — (1 − ρ)ⁿ，半衰期 | 指数衰减 |
| 3 | `antennae`, `sensorAngle`, `sensorDist` | 比较两根触角末端 (s cos θ, ±s sin θ) 的气味强度，转向较浓的一侧 | 三角函数 |
| 4 | `chooseProbs`, `choose`, `alpha`, `k` | 在岔路口以与 (k + τ)^α 成比例的概率选择 | 概率与比例 |
| 5 | `Ant.step`, `deposit`, `fade` | 短路径能更快往返，因此气味先积累，被选择的次数也更多 | 正反馈 |
| 6 | `steadyLevel`, `levelAfter` | 积累量 Δ 与消散率 ρ 相抗衡的高度 Δ ÷ ρ — 1 + 0.9 + 0.81 + … = 10 | 等比级数 |
| 7 | `makeACO` | 用虚拟蚂蚁寻找经过多个地点的最短路径 — 10 个地点时为 9! ÷ 2 = 181,440 种 | 排列组合、蚁群优化 |

## 直接打开体验

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

在网址后加上 `?n=300` 即以 300 只开始，加上 `?bridge=1` 则以双路径桥开始。也可以预先设定数值，如 `?evap=0.25`、`?alpha=4`。

## 组成

1. ✅ 引擎 + 3D 游乐场 (`playground.html`)
2. ✅ 解说 7 章 (`ch01.html` ~ `ch07.html`) — 情境对话、助手公式、图示、实验动画、日常与局限、Python 代码 (`python/`)、生成代码的提示词与 AI 判断角、3 个确认问题、15 秒短视频
3. ✅ 实战练习场 (`practice/`) — 物流中心 · 机器人探险队 · 游乐园动线管理室，共 9 个任务
4. ✅ 视频
   - `video/ant_build.mp4` — 40 秒竖屏，每行代码完成一部分的蚂蚁群 (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 各章 15 秒短视频 (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — 果蝇的 NG 集锦 30 秒 (`video/short.html?ng=1`)：横纵分别抽取、减去相同数量、交换触角、只选浓的一侧
   - `video/cinematic_16x9.mp4` — 横屏 30 秒电影式短片，300 只蚂蚁 (`video/cinematic.html`)
   - 녹화: `node build/record_video.js "<영상 페이지 주소>?capture" <출력.mp4> 720 1280` (playwright + ffmpeg)
5. ✅ 课堂资料
   - `worksheet/ch01~07.html` — 可打印的活动单（3 个问题、实验记录表、AI 结果核对表、教师答案）
   - `python/notebooks/*.ipynb` — 可在 Colab 中无需安装直接运行（见章节页 ⑥ 的链接）
   - `python/check_ai.py` — 运行提示词生成的 AI 代码，并与基准值比对：`python check_ai.py ch07 ai.py`
6. ✅ 知识索引与资料包 `data/ontology.json`（含文献信息），页面构建 `python3 build/build.py`

## 图

`img/` 中的封面和 4 张场景图由 GPT 图像生成（CHIBI 风格）制作（请求清单 `img/jobs/gpt_jobs_r1.jsonl`，蚂蚁机器人设定表 `img/refs/ref_antbot_sheet.png`）。遵循了实验室统一的分级标准。

![研究室全员封面](img/cover_ant.webp)

![茉雅搭好的短桥与长桥之间，蚂蚁机器人走短桥过河的场景](img/scene_03_moa_bridge.webp)

## 参考文献

- Deneubourg, J.-L., Aron, S., Goss, S. & Pasteels, J. M. (1990). The self-organizing exploratory pattern of the Argentine ant. *Journal of Insect Behavior* 3, 159–168. — 岔路选择概率
- Goss, S., Aron, S., Deneubourg, J.-L. & Pasteels, J. M. (1989). Self-organized shortcuts in the Argentine ant. *Naturwissenschaften* 76, 579–581. — 双路径实验
- Dorigo, M., Maniezzo, V. & Colorni, A. (1996). Ant System: optimization by a colony of cooperating agents. *IEEE Trans. SMC-B* 26(1), 29–41. — 蚁群优化
- Pearson, K. (1905). The Problem of the Random Walk. *Nature* 72, 294. — 随机游走
- three.js — https://threejs.org (MIT)

---

<a id="ja"></a>

# creature_math_06_ant・アリ数学研究室

> 数字と韓国語の字母で作ったアリの群れが、地図も隊長もないまま、巣と餌の間に道を作ります。ランダムに歩き、においを残し、においは飛び、分かれ道では確率で選びます。コードの一行ごとにどんな数学が入っているかを、値を直接変えて確かめる研究室コンテンツです。

文・安相善（(株)M-Robo 代表）· Ahn Sangsun

生物数学シリーズ 全6編 · 1編 [クラゲ](https://github.com/adminmrobo/creature_math_01_jellyfish) · 2編 [スライム](https://github.com/adminmrobo/creature_math_02_slime) · 3編 [アメーバ](https://github.com/adminmrobo/creature_math_03_amoeba) · 4編 [ウイルス](https://github.com/adminmrobo/creature_math_04_virus)

![3D 遊び場：アリの巣から餌の2か所まで数字でできた匂いの道](img/preview_many.webp)

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_06_ant/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_06_ant/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_06_ant/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_06_ant/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_06_ant/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_06_ant/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_06_ant/index.vi.html) |
<!-- /i18n:langtable -->

## 入っているもの

| ファイル | 役割 |
|---|---|
| `index.html` | 最初の画面 — 表紙、3行の紹介、絵の目次カード、動画集、参考学習リンク、知識索引 |
| `playground.html` | 3D 遊び場 — マウスで回して見て、歩き・蒸発・触角・匂い追跡の値を変えてみる。30・120・300匹、二股の橋、餌の運搬、運んだ餌のグラフ |
| `js/ant-core.js` | アリエンジン — 計算だけを担当（描画とは分離されていて、解説ページや動画が同じ式を使う） |
| `js/ant-render.js` | Three.js で点ごとに文字を描き、光のにじみを加える |
| `js/vendor/three/` | Three.js r187（MIT）— インターネットに接続しなくても開けるよう同梱 |

アリは頭 ㅇ・胸 ㅁ・腹 ㅎ、脚 ㅣ で、においの道は数字 0〜9 でできています。近づいてみると見えてきます。

![近くで見る](img/preview_zoom.webp)

## アリの中の数学（解説ページの7つの章）

| 章 | エンジンの中の名前 | 役割 | 数学 |
|---|---|---|---|
| 1 | `randomWalk`, `wander` | 偵察アリが方向をでたらめに選んで歩く — n 歩後の平均距離 ≈ √n | ランダムウォーク |
| 2 | `keepFactor`, `halfLife`, `evap` | 匂いが1秒ごとに残りの量の ρ だけ飛んでいく — (1 − ρ)ⁿ、半減期 | 指数減衰 |
| 3 | `antennae`, `sensorAngle`, `sensorDist` | 両方の触角の先 (s cos θ, ±s sin θ) の匂いを比べ、濃い方へ曲がる | 三角関数 |
| 4 | `chooseProbs`, `choose`, `alpha`, `k` | 分かれ道で (k + τ)^α に比例する確率で選ぶ | 確率と割合 |
| 5 | `Ant.step`, `deposit`, `fade` | 短い道は早く戻ってきて匂いが先に溜まり、より多く選ばれる | 正のフィードバック |
| 6 | `steadyLevel`, `levelAfter` | 溜まり Δ と飛び去り ρ がせめぎ合う高さ Δ ÷ ρ — 1 + 0.9 + 0.81 + … = 10 | 等比級数 |
| 7 | `makeACO` | いくつもの場所を回る短い道を仮想のアリで探す — 10か所なら 9! ÷ 2 = 181,440 通り | 場合の数、アリの群れ最適化 |

## 自分で開いてみる

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

アドレスの後ろに `?n=300` を付けると300匹で、`?bridge=1` なら二股の橋で始まります。`?evap=0.25`、`?alpha=4` のように値を前もって決めることもできます。

## 構成

1. ✅ エンジン + 3D 遊び場 (`playground.html`)
2. ✅ 解説7章 (`ch01.html` ～ `ch07.html`) — 場面の会話、助手の数式、図、実験アニメーション、日常・限界、Python コード (`python/`)、コードを作らせるプロンプトと AI 判定コーナー、確認質問3つ、15秒ショート
3. ✅ 実戦演習場 (`practice/`) — 物流センター・ロボット探査隊・遊園地の動線管理室、ミッション9つ
4. ✅ 動画
   - `video/ant_build.mp4` — 40秒の縦型、コード1行ごとにできあがるアリの群れ (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 章ごとの15秒ショート (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — ショウジョウバエの NG 集30秒 (`video/short.html?ng=1`)：縦横を別々に抜く、同じ量を引く、触角を入れ替える、濃い方だけ選ぶ
   - `video/cinematic_16x9.mp4` — 横型の30秒シネマティック、アリ300匹 (`video/cinematic.html`)
   - 녹화: `node build/record_video.js "<영상 페이지 주소>?capture" <출력.mp4> 720 1280` (playwright + ffmpeg)
5. ✅ 授業資料
   - `worksheet/ch01~07.html` — 印刷用の活動シート（質問3つ、実験記録表、AI結果確認表、教師用の答え）
   - `python/notebooks/*.ipynb` — Colab でインストールなしに実行（章ページ ⑥ のリンク）
   - `python/check_ai.py` — プロンプトで AI が作ったコードを実行し基準値と照合: `python check_ai.py ch07 ai.py`
6. ✅ 知識索引・パッケージ `data/ontology.json`（書誌を含む）、ページのビルド `python3 build/build.py`

## 図

`img/` の表紙と場面の絵4枚は GPT 画像生成（CHIBI スタイル）で作りました（依頼リスト `img/jobs/gpt_jobs_r1.jsonl`、アリボットの設定シート `img/refs/ref_antbot_sheet.png`）。研究室共通の露出基準に従いました。

![研究室の仲間の表紙](img/cover_ant.webp)

![モアが置いた短い脚と長い脚の間で、アリボットたちが短い脚を渡る場面](img/scene_03_moa_bridge.webp)

## 参考

- Deneubourg, J.-L., Aron, S., Goss, S. & Pasteels, J. M. (1990). The self-organizing exploratory pattern of the Argentine ant. *Journal of Insect Behavior* 3, 159–168. — 分かれ道の選択確率
- Goss, S., Aron, S., Deneubourg, J.-L. & Pasteels, J. M. (1989). Self-organized shortcuts in the Argentine ant. *Naturwissenschaften* 76, 579–581. — 二股実験
- Dorigo, M., Maniezzo, V. & Colorni, A. (1996). Ant System: optimization by a colony of cooperating agents. *IEEE Trans. SMC-B* 26(1), 29–41. — アリの群れ最適化
- Pearson, K. (1905). The Problem of the Random Walk. *Nature* 72, 294. — ランダムウォーク
- three.js — https://threejs.org (MIT)

---

<a id="uz"></a>

# creature_math_06_ant · Chumolilar matematika laboratoriyasi

> Raqamlar va koreys harflari jamoasidan yasalgan chumolilar xarita ham, yetakchi ham yo‘q holda uy va ovqat orasida yo‘l ochadi. Tasodifan yuradi, hid qoldiradi, hid uchib ketadi, shoxlanishda ehtimol bilan tanlaydi. Har bir qatorda qanday matematika borligini qiymatlarni o‘zgartirib tekshiradigan laboratoriya materiali.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari)) · Ahn Sangsun

Biologik matematika seriyasi 6-qism · 1-qism [Meduza](https://github.com/adminmrobo/creature_math_01_jellyfish) · 2-qism [Shilliq](https://github.com/adminmrobo/creature_math_02_slime) · 3-qism [Ameba](https://github.com/adminmrobo/creature_math_03_amoeba) · 4-qism [Virus](https://github.com/adminmrobo/creature_math_04_virus)

![3D maydon: chumoli uyasidan ikki oziq-ovqat joygacha raqamli hid yoʻli](img/preview_many.webp)

## Tillar

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi variantda koʻrish mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki oʻng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys tilidagi sahifaga birinchi marta kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til variantlari fayli `nom.tilkodi.html` shaklida boʻladi.

<!-- i18n:langtable -->
| Tillar | Fayl nomi | Tezkor koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Tezkor koʻrish](https://adminmrobo.github.io/creature_math_06_ant/index.html) |
| English | `index.en.html` | [Tezkor koʻrish](https://adminmrobo.github.io/creature_math_06_ant/index.en.html) |
| 中文 | `index.zh.html` | [Tezkor koʻrish](https://adminmrobo.github.io/creature_math_06_ant/index.zh.html) |
| 日本語 | `index.ja.html` | [Tezkor koʻrish](https://adminmrobo.github.io/creature_math_06_ant/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Tezkor koʻrish](https://adminmrobo.github.io/creature_math_06_ant/index.uz.html) |
| Русский | `index.ru.html` | [Tezkor koʻrish](https://adminmrobo.github.io/creature_math_06_ant/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Tezkor koʻrish](https://adminmrobo.github.io/creature_math_06_ant/index.vi.html) |
<!-- /i18n:langtable -->

## Ichida nimalar bor

| Fayllar | Nima qiladi |
|---|---|
| `index.html` | Bosh sahifa — muqova, 3 qatorli tanishtiruv, rasmlar mundarija kartalari, videolar toʻplami, qoʻshimcha oʻquv havolalari, bilimlar indeksi |
| `playground.html` | 3D maydon — sichqoncha bilan aylantirib koʻring, yurish, bugʻlanish, moʻylov va hid kuzatish qiymatlarini oʻzgartiring. 30·120·300 chumoli, ikki tarmoqli koʻprik, oziq-ovqat tashish, tashilgan oziq-ovqat grafigi |
| `js/ant-core.js` | Chumoli dvigateli — faqat hisoblash uchun javobgar (chizishdan ajratilgan, shuning uchun izoh sahifalari va videolar bir xil formulani ishlatadi) |
| `js/ant-render.js` | Three.js bilan har bir nuqtaga harf chizilib, nur porlashi qoʻshiladi |
| `js/vendor/three/` | Three.js r187 (MIT) — internet ulanmasdan ham ochilishi uchun birga joylashtirilgan |

Chumolilar boshi ㅇ · ko‘kragi ㅁ · qorni ㅎ, oyoqlari ㅣ bilan, hid yo‘llari esa 0~9 raqamlari bilan ifodalangan. Yaqinroq borsangiz, ko‘rinadi.

![Yaqindan koʻrish](img/preview_zoom.webp)

## Chumoli ichidagi matematika (izoh sahifasidagi 7 bob)

| Bob | Dvigatel ichidagi nom | Nima qiladi | Matematika |
|---|---|---|---|
| 1 | `randomWalk`, `wander` | Razvedkachi chumoli yoʻnalishni tasodifiy tanlab yuradi — n qadamdan keyin oʻrtacha masofa ≈ √n | Tasodifiy yurish |
| 2 | `keepFactor`, `halfLife`, `evap` | Hid har soniyada qolgan miqdorning ρ qismiga uchadi — (1 − ρ)ⁿ, yarim yemirilish davri | Eksponensial kamayish |
| 3 | `antennae`, `sensorAngle`, `sensorDist` | Ikki moʻylov uchidagi (s cos θ, ±s sin θ) hidni solishtirib, kuchliroq tomonga buriladi | Trigonometriya |
| 4 | `chooseProbs`, `choose`, `alpha`, `k` | Ayrilish joyida (k + τ)^α ga mutanosib ehtimol bilan tanlaydi | Ehtimol va nisbat |
| 5 | `Ant.step`, `deposit`, `fade` | Qisqa yoʻl tez qaytadi, hid avval toʻplanadi va koʻproq tanlanadi | Musbat teskari aloqa |
| 6 | `steadyLevel`, `levelAfter` | Toʻplanish Δ va uchib ketish ρ ning muvozanat balandligi Δ ÷ ρ — 1 + 0.9 + 0.81 + … = 10 | Geometrik qator |
| 7 | `makeACO` | Bir nechta joyga kiradigan qisqa yoʻlni virtual chumoli topadi — 10 joy boʻlsa 9! ÷ 2 = 181,440 variant | Kombinatorika, chumolilar koloniyasi optimallashtirishi |

## Oʻzingiz ochib koʻring

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Manzil oxiriga `?n=300` qoʻshsangiz 300 chumoli bilan, `?bridge=1` qoʻshsangiz ikki tarmoqli koʻprik bilan boshlanadi. `?evap=0.25`, `?alpha=4` kabi qiymatlarni oldindan ham belgilash mumkin.

## Tarkibi

1. ✅ Dvigatel + 3D maydon (`playground.html`)
2. ✅ 7 ta izoh bobi (`ch01.html` ~ `ch07.html`) — vaziyat suhbati, yordamchi formulasi, diagrammalar, tajriba animatsiyalari, kundalik hayot va cheklovlar, Python kodi (`python/`), kod yozdiradigan prompt va AI hukm burchagi, 3 ta tekshiruv savoli, 15 soniyalik shorts
3. ✅ Amaliy mashq maydoni (`practice/`) — ombor markazi · robot razvedka guruhi · attraksionlar yoʻnalishi boshqarmasi, 9 ta missiya
4. ✅ Videolar
   - `video/ant_build.mp4` — 40 soniyalik vertikal, har bir kod qatorida chumoli podasi toʻlib boradi (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — boblar boʻyicha 15 soniyalik shortslar (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — meva pashshasining NG lavhalari 30 soniya (`video/short.html?ng=1`): gorizontal va vertikal alohida olish, bir xil miqdorni ayirish, moʻylovlarni almashtirish, faqat kuchlisini tanlash
   - `video/cinematic_16x9.mp4` — gorizontal 30 soniyalik kinematografik lavha, 300 chumoli (`video/cinematic.html`)
   - 녹화: `node build/record_video.js "<영상 페이지 주소>?capture" <출력.mp4> 720 1280` (playwright + ffmpeg)
5. ✅ Dars materiallari
   - `worksheet/ch01~07.html` — chop etish uchun faoliyat varaqlari (3 savol, tajriba yozuv jadvali, AI natija tekshiruv jadvali, oʻqituvchi uchun javoblar)
   - `python/notebooks/*.ipynb` — Colab da oʻrnatmasdan ishga tushadi (bob sahifasidagi ⑥ havola)
   - `python/check_ai.py` — prompt bilan AI yaratgan kodni ishga tushirib, etalon qiymatlar bilan solishtiradi: `python check_ai.py ch07 ai.py`
6. ✅ Bilimlar indeksi va toʻplam `data/ontology.json` (bibliografiya bilan), sahifalarni yigʻish `python3 build/build.py`

## Rasm

`img/` dagi muqova va 4 ta sahna rasmi GPT rasm yaratish (CHIBI uslubi) bilan tayyorlangan (soʻrovlar roʻyxati `img/jobs/gpt_jobs_r1.jsonl`, chumoli bot sozlama varagʻi `img/refs/ref_antbot_sheet.png`). Laboratoriyaning umumiy yoshga mos mezoniga rioya qilingan.

![Laboratoriya oilasi muqovasi](img/cover_ant.webp)

![Moa qoʻygan qisqa va uzun koʻprik orasida chumoli botlar qisqa koʻprikdan oʻtayotgan sahna](img/scene_03_moa_bridge.webp)

## Adabiyot

- Deneubourg, J.-L., Aron, S., Goss, S. & Pasteels, J. M. (1990). The self-organizing exploratory pattern of the Argentine ant. *Journal of Insect Behavior* 3, 159–168. — ayrilish joyidagi tanlov ehtimoli
- Goss, S., Aron, S., Deneubourg, J.-L. & Pasteels, J. M. (1989). Self-organized shortcuts in the Argentine ant. *Naturwissenschaften* 76, 579–581. — ikki tarmoqli tajriba
- Dorigo, M., Maniezzo, V. & Colorni, A. (1996). Ant System: optimization by a colony of cooperating agents. *IEEE Trans. SMC-B* 26(1), 29–41. — chumolilar koloniyasi optimallashtirishi
- Pearson, K. (1905). The Problem of the Random Walk. *Nature* 72, 294. — tasodifiy yurish
- three.js — https://threejs.org (MIT)

---

<a id="ru"></a>

# creature_math_06_ant · Лаборатория математики муравьёв

> Муравьиная колония из цифр и букв корейского алфавита прокладывает путь между муравейником и едой без карты и без вожака. Она блуждает, оставляет запах, запах улетучивается, а на развилке выбор делается по вероятности. Это лабораторный материал, где можно менять значения и проверять, какая математика спрятана в каждой строке кода.

Текст · Ан Сансун (генеральный директор M-Robo) · Ahn Sangsun

Серия «Математика живых существ», 6 частей · Часть 1 [Медуза](https://github.com/adminmrobo/creature_math_01_jellyfish) · Часть 2 [Слайм](https://github.com/adminmrobo/creature_math_02_slime) · Часть 3 [Амёба](https://github.com/adminmrobo/creature_math_03_amoeba) · Часть 4 [Вирус](https://github.com/adminmrobo/creature_math_04_virus)

![3D-площадка: тропы с запахом от муравейника к двум кормушкам, выраженные цифрами](img/preview_many.webp)

## Язык

Эту серию можно смотреть на корейском оригинале и на шести переводах.

- Как выбрать: в меню в верхней части экрана — поле выбора языка 🌐, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на версию на этом языке. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте к адресу что-то вроде `?lang=en` — и страница откроется на этом языке сразу.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/creature_math_06_ant/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/creature_math_06_ant/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/creature_math_06_ant/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/creature_math_06_ant/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/creature_math_06_ant/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/creature_math_06_ant/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/creature_math_06_ant/index.vi.html) |
<!-- /i18n:langtable -->

## Что внутри

| Файлы | Что делает |
|---|---|
| `index.html` | Главная страница — обложка, три строки введения, карточки оглавления с картинками, подборка видео, ссылки на материалы для изучения, указатель знаний |
| `playground.html` | 3D-площадка — вращайте мышью и меняйте значения ходьбы, испарения, усиков и следования за запахом. 30, 120 или 300 муравьёв, две ветви моста, перенос корма, график доставленного корма |
| `js/ant-core.js` | Движок муравьёв — только вычисления (отделён от отрисовки, поэтому страницы с объяснениями и видео используют те же формулы) |
| `js/ant-render.js` | Three.js: каждая точка выводится как символ, с ореолом свечения |
| `js/vendor/three/` | Three.js r187 (MIT) — включён в комплект, чтобы открываться без интернета |

Муравей устроен так: голова — ㅇ, грудь — ㅁ, брюшко — ㅎ, ноги — ㅣ, а следы запаха — цифры от 0 до 9. Подойдите поближе — и всё станет видно.

![Крупный план](img/preview_zoom.webp)

## Математика внутри муравья (7 глав страниц с объяснениями)

| Глава | Название в движке | Что делает | Математика |
|---|---|---|---|
| 1 | `randomWalk`, `wander` | Разведчик выбирает направление наугад — среднее расстояние после n шагов ≈ √n | Случайное блуждание |
| 2 | `keepFactor`, `halfLife`, `evap` | Запах каждую секунду улетучивается на долю ρ от остатка — (1 − ρ)ⁿ, период полураспада | Экспоненциальный спад |
| 3 | `antennae`, `sensorAngle`, `sensorDist` | Сравнивая запах на концах двух усиков (s cos θ, ±s sin θ), муравей поворачивает к более сильному | Тригонометрические функции |
| 4 | `chooseProbs`, `choose`, `alpha`, `k` | На развилке выбор с вероятностью, пропорциональной (k + τ)^α | Вероятность и доли |
| 5 | `Ant.step`, `deposit`, `fade` | Короткий путь возвращается быстрее, поэтому запаха на нём накапливается раньше и его выбирают чаще | Положительная обратная связь |
| 6 | `steadyLevel`, `levelAfter` | Высота, на которой накопление Δ уравновешивается испарением ρ, — Δ ÷ ρ; 1 + 0,9 + 0,81 + … = 10 | Геометрический ряд |
| 7 | `makeACO` | Виртуальные муравьи ищут короткий путь через несколько точек — при 10 точках 9! ÷ 2 = 181 440 вариантов | Комбинаторика, оптимизация муравьиной колонией |

## Открыть самому

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Добавьте к адресу `?n=300`, чтобы начать с 300 муравьями, или `?bridge=1` для моста с двумя ветвями. Можно задать значения заранее, например `?evap=0.25` или `?alpha=4`.

## Состав

1. ✅ Движок + 3D-площадка (`playground.html`)
2. ✅ 7 глав с объяснениями (`ch01.html` – `ch07.html`) — диалоги по ситуациям, формулы ассистента, диаграммы, анимации экспериментов, бытовые примеры и ограничения, код на Python (`python/`), уголок с промптами для создания кода и проверкой решений ИИ, 3 контрольных вопроса, шорт на 15 секунд
3. ✅ Полигон для практики (`practice/`) — три пульта: логистический центр, отряд роботов-разведчиков, пульт маршрутов парка аттракционов; 9 миссий
4. ✅ Видео
   - `video/ant_build.mp4` — 40 секунд, вертикально, колония муравьёв собирается по одной строке кода (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — шорты по 15 секунд для каждой главы (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — 30 секунд блуперов дрозофилы (`video/short.html?ng=1`): вытаскивание по горизонтали и вертикали отдельно, вычитание одинакового, перепутанные усики, выбор только более сильного запаха
   - `video/cinematic_16x9.mp4` — 30-секундный горизонтальный кинематографичный ролик, 300 муравьёв (`video/cinematic.html`)
   - 녹화: `node build/record_video.js "<영상 페이지 주소>?capture" <출력.mp4> 720 1280` (playwright + ffmpeg)
5. ✅ Материалы для занятий
   - `worksheet/ch01~07.html` — рабочие листы для печати (3 вопроса, таблица записи экспериментов, таблица проверки результатов ИИ, ответы для учителя)
   - `python/notebooks/*.ipynb` — запускаются в Colab без установки (ссылки в пункте ⑥ страниц глав)
   - `python/check_ai.py` — запускает код, написанный ИИ по промпту, и сверяет с эталонными значениями: `python check_ai.py ch07 ai.py`
6. ✅ Указатель знаний и набор данных `data/ontology.json` (с библиографией), сборка страниц `python3 build/build.py`

## Рисунок

Обложка и 4 сюжетные картинки в `img/` созданы генерацией GPT Image (стиль CHIBI) (список запросов `img/jobs/gpt_jobs_r1.jsonl`, лист с персонажем-муравьём `img/refs/ref_antbot_sheet.png`). Соблюдён общий для лаборатории порог качества.

![Обложка: семья лаборатории](img/cover_ant.webp)

![Моа укладывает короткий и длинный мост, а муравьи-боты переходят по короткому](img/scene_03_moa_bridge.webp)

## Литература

- Deneubourg, J.-L., Aron, S., Goss, S. & Pasteels, J. M. (1990). The self-organizing exploratory pattern of the Argentine ant. *Journal of Insect Behavior* 3, 159–168. — вероятность выбора на развилке
- Goss, S., Aron, S., Deneubourg, J.-L. & Pasteels, J. M. (1989). Self-organized shortcuts in the Argentine ant. *Naturwissenschaften* 76, 579–581. — эксперимент с двумя ветвями моста
- Dorigo, M., Maniezzo, V. & Colorni, A. (1996). Ant System: optimization by a colony of cooperating agents. *IEEE Trans. SMC-B* 26(1), 29–41. — оптимизация муравьиной колонией
- Pearson, K. (1905). The Problem of the Random Walk. *Nature* 72, 294. — случайное блуждание
- three.js — https://threejs.org (MIT)

---

<a id="vi"></a>

# creature_math_06_ant · Phòng thí nghiệm toán học loài kiến

> Một đàn kiến ghép từ chữ số và chữ cái Hangul dựng đường giữa tổ và mồi mà không có bản đồ hay thủ lĩnh. Chúng đi ngẫu nhiên, để lại mùi, mùi bay đi, và ở ngã rẽ chọn theo xác suất. Đây là nội dung phòng thí nghiệm, nơi bạn đổi từng giá trị để xem mỗi dòng mã chứa toán học gì.

Lời văn · Ahn Sangsun (Giám đốc điều hành M-Robo) · Ahn Sangsun

Loạt Toán sinh học 6 phần · Phần 1 [Sứa](https://github.com/adminmrobo/creature_math_01_jellyfish) · Phần 2 [Slime](https://github.com/adminmrobo/creature_math_02_slime) · Phần 3 [Amip](https://github.com/adminmrobo/creature_math_03_amoeba) · Phần 4 [Virus](https://github.com/adminmrobo/creature_math_04_virus)

![Sân chơi 3D: đường mùi có số từ tổ kiến đến hai nơi có thức ăn](img/preview_many.webp)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_06_ant/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_06_ant/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_06_ant/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_06_ant/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_06_ant/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_06_ant/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_06_ant/index.vi.html) |
<!-- /i18n:langtable -->

## Nội dung có trong bài

| Tệp | Chức năng |
|---|---|
| `index.html` | Trang đầu — bìa, giới thiệu 3 dòng, thẻ mục lục tranh, tuyển video, liên kết học tập tham khảo, chỉ mục tri thức |
| `playground.html` | Sân chơi 3D — xoay bằng chuột, thay đổi độ bốc hơi, ăng-ten, mức bám mùi. 30·120·300 con, cầu hai nhánh, chuyển thức ăn, biểu đồ lượng thức ăn đã mang về |
| `js/ant-core.js` | Động cơ kiến — chỉ phụ trách tính toán (tách khỏi phần vẽ nên trang giải thích và video dùng chung công thức) |
| `js/ant-render.js` | Vẽ bằng Three.js từng chấm chữ và thêm hiệu ứng tỏa sáng |
| `js/vendor/three/` | Three.js r187 (MIT) — đi kèm để mở được cả khi không có Internet |

Kiến được tạo từ đầu ㅇ · ngực ㅁ · bụng ㅎ, chân ㅣ, và đường mùi bằng số 0~9. Lại gần sẽ thấy rõ.

![Nhìn gần](img/preview_zoom.webp)

## Toán trong thế giới kiến (7 chương của trang giải thích)

| Chương | Tên trong động cơ | Chức năng | Toán học |
|---|---|---|---|
| 1 | `randomWalk`, `wander` | Kiến trinh sát chọn hướng ngẫu nhiên mà bước đi — khoảng cách trung bình sau n bước ≈ √n | Đi bộ ngẫu nhiên |
| 2 | `keepFactor`, `halfLife`, `evap` | Mùi bay đi một phần ρ mỗi giây — (1 − ρ)ⁿ, chu kỳ bán rã | Suy giảm mũ |
| 3 | `antennae`, `sensorAngle`, `sensorDist` | So sánh mùi ở hai đầu ăng-ten (s cos θ, ±s sin θ) rồi quay về phía đậm hơn | Hàm lượng giác |
| 4 | `chooseProbs`, `choose`, `alpha`, `k` | Ở ngã rẽ, chọn với xác suất tỉ lệ với (k + τ)^α | Xác suất và tỉ lệ |
| 5 | `Ant.step`, `deposit`, `fade` | Đường ngắn quay về sớm nên mùi tích tụ trước và được chọn nhiều hơn | Phản hồi dương |
| 6 | `steadyLevel`, `levelAfter` | Độ cao cân bằng giữa tích tụ Δ và bay đi ρ là Δ ÷ ρ — 1 + 0.9 + 0.81 + … = 10 | Chuỗi hình học |
| 7 | `makeACO` | Tìm đường ngắn ghé nhiều nơi bằng kiến ảo — với 10 nơi có 9! ÷ 2 = 181.440 khả năng | Tổ hợp, tối ưu hóa bầy kiến |

## Mở trực tiếp

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Thêm `?n=300` vào sau địa chỉ để bắt đầu với 300 con, `?bridge=1` để bắt đầu với cầu hai nhánh. Cũng có thể đặt trước giá trị như `?evap=0.25`, `?alpha=4`.

## Thành phần

1. ✅ Động cơ + sân chơi 3D (`playground.html`)
2. ✅ 7 chương giải thích (`ch01.html` ~ `ch07.html`) — hội thoại tình huống, công thức của trợ lý, sơ đồ, hoạt hình thí nghiệm, đời thường và giới hạn, mã Python (`python/`), góc prompt tạo mã và đánh giá AI, 3 câu hỏi kiểm tra, shorts 15 giây
3. ✅ Sân luyện tập (`practice/`) — phòng điều khiển trung tâm logistics · đội robot thám hiểm · quản lý tuyến đi công viên giải trí, 9 nhiệm vụ
4. ✅ Video
   - `video/ant_build.mp4` — 40 giây dọc, đàn kiến hoàn thiện từng dòng mã (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — shorts 15 giây theo từng chương (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — tổng hợp cảnh NG của ruồi giấm 30 giây (`video/short.html?ng=1`): tách ngang·dọc, trừ cùng một lượng, đảo ăng-ten, chỉ chọn phía đậm
   - `video/cinematic_16x9.mp4` — phim điện ảnh ngang 30 giây, 300 con kiến (`video/cinematic.html`)
   - 녹화: `node build/record_video.js "<영상 페이지 주소>?capture" <출력.mp4> 720 1280` (playwright + ffmpeg)
5. ✅ Tài liệu lớp học
   - `worksheet/ch01~07.html` — phiếu bài tập in ra (3 câu hỏi, bảng ghi thí nghiệm, bảng kiểm tra kết quả AI, đáp án cho giáo viên)
   - `python/notebooks/*.ipynb` — chạy trên Colab không cần cài đặt (liên kết ở ⑥ của trang chương)
   - `python/check_ai.py` — chạy mã do AI tạo theo prompt và đối chiếu với giá trị chuẩn: `python check_ai.py ch07 ai.py`
6. ✅ Chỉ mục tri thức và gói `data/ontology.json` (có thư mục tài liệu), dựng trang bằng `python3 build/build.py`

## Hình

Bìa và 4 tranh cảnh trong `img/` được tạo bằng GPT image generation (phong cách CHIBI) (danh sách yêu cầu `img/jobs/gpt_jobs_r1.jsonl`, bảng thiết lập bot kiến `img/refs/ref_antbot_sheet.png`). Đã tuân theo tiêu chuẩn mức độ chung của phòng nghiên cứu.

![Bìa thành viên phòng nghiên cứu](img/cover_ant.webp)

![Cảnh các bot kiến sang cầu bằng nhánh ngắn trong số cầu nhánh ngắn và nhánh dài do Moa đặt](img/scene_03_moa_bridge.webp)

## Tài liệu tham khảo

- Deneubourg, J.-L., Aron, S., Goss, S. & Pasteels, J. M. (1990). The self-organizing exploratory pattern of the Argentine ant. *Journal of Insect Behavior* 3, 159–168. — xác suất chọn ở ngã rẽ
- Goss, S., Aron, S., Deneubourg, J.-L. & Pasteels, J. M. (1989). Self-organized shortcuts in the Argentine ant. *Naturwissenschaften* 76, 579–581. — thí nghiệm hai nhánh
- Dorigo, M., Maniezzo, V. & Colorni, A. (1996). Ant System: optimization by a colony of cooperating agents. *IEEE Trans. SMC-B* 26(1), 29–41. — tối ưu hóa bầy kiến
- Pearson, K. (1905). The Problem of the Random Walk. *Nature* 72, 294. — đi bộ ngẫu nhiên
- three.js — https://threejs.org (MIT)
