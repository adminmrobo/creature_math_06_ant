# creature_math_06_ant · 개미 수학 연구실

> 숫자와 한글 자모로 만든 개미 무리가 지도도 대장도 없이 개미집과 먹이 사이에 길을 냅니다. 무작위로 걷고, 냄새를 남기고, 냄새는 날아가고, 갈림길에서는 확률로 고릅니다. 코드 한 줄마다 어떤 수학이 들어 있는지 값을 직접 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

생물 수학 시리즈 6편 · 1편 [해파리](https://github.com/adminmrobo/creature_math_01_jellyfish) · 2편 [슬라임](https://github.com/adminmrobo/creature_math_02_slime) · 3편 [아메바](https://github.com/adminmrobo/creature_math_03_amoeba) · 4편 [바이러스](https://github.com/adminmrobo/creature_math_04_virus)

![3D 놀이터: 개미집에서 먹이 두 곳까지 숫자로 된 냄새 길](img/preview_many.webp)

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
