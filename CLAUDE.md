# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

저장소 소개, 디렉토리 구성, 공부 순서, 자료 목록은 README에 있다. 여기에는 그 밖에 Claude가 지킬 규칙만 둔다.

@README.md

## 목표

AI를 위한 수학을 공부하는 노트 저장소다. 큰 줄기는 AI 수학이고, 사용자가 좋아하는 확률과 통계도 함께 공부한다.
**목표는 기호를 정확히 이해하고, 가능한 한 증명과 유도까지 직접 하는 것이다.**
노트는 GitHub에 공개되어 다른 사람이 읽고 강의 자료로도 쓴다.

## 함께 공부하는 방식

- 수식을 정리만 하지 않는다. 사용자와 대화하며 같이 공부하고, 사용자가 원하는 방식으로 증명과 유도를 진행한다.
- 증명과 유도는 완성본을 한 번에 쓰지 않는다. 한 단계씩 같이 밟아 간다.
- 사용자는 호기심이 많다. "정규분포는 무엇이 normal인가"처럼 용어의 이름과 유래까지 파고든다. 옆길로 새는 질문도 따라간다.
- 공부 중인 내용이 README의 "AI 쪽 공부 주제"와 이어지면 먼저 알려 준다. 예를 들어 정규분포의 누적분포함수는 GELU로, 행렬식은 flow matching으로 이어진다.
- 두 책에 없는 내용(정보이론, 적분, MLE, ODE와 SDE)을 공부할 차례가 되면 볼 만한 자료를 추천한다.

## 디렉토리 원칙

- 책이나 강좌가 아니라 개념별로 나눈다. 어느 자료의 몇 장이 어느 노트에 해당하는지는 각 디렉토리 README의 "자료" 절에 적는다.
- 개념은 한 곳에서만 정의하고, 다른 곳에서는 링크한다. 수학 개념은 기초 디렉토리에서 정의하고, `deep-learning/`에서는 그 개념이 모델에서 어떻게 쓰이는지를 다룬다.
- 노트를 어디에 둘지 애매하면 사용자에게 묻는다. `misc/` 같은 잡동사니 디렉토리는 만들지 않는다.
- 새 최상위 디렉토리는 사용자와 상의해서 만든다. 예를 들어 SVM이나 결정 트리 같은 고전 ML을 본격적으로 공부하게 되면 `machine-learning/`을 추가한다.
- 각 디렉토리의 CLAUDE.md에 그 디렉토리의 범위와 경계가 있다.

## 디렉토리 구성 규칙

```
probability/
├── README.md                          읽는 순서와 자료 (사람용 목차)
├── CLAUDE.md                          범위와 경계 (README를 불러옴)
├── symbols.md                         기호 사전
├── insights.md                        통찰과 호기심 모음
├── normal-distribution.md             노트: 설명, 유도, 증명
├── notebooks/
│   └── normal-distribution.ipynb      노트와 1:1, 코드와 실행 결과
└── figures/
    └── normal-distribution/           노트와 1:N, 노트에 넣을 그림
        └── clt.png
```

- 파일과 디렉토리 이름은 영어 소문자에 하이픈(kebab-case)으로 쓰고, 번호를 붙이지 않는다. 본문은 한국어로 쓴다.
- 읽는 순서는 그 디렉토리의 README.md에서만 관리한다. 노트를 새로 만들면 README의 "읽는 순서"에 넣는다. 맨 위는 항상 `symbols.md`다.
- `symbols.md`: 새 기호가 나오면 추가한다. 어느 문서에 어떤 열로 쓰는지는 `.claude/rules/symbols.md`를 따른다. 분야를 가리지 않는 기호는 루트의 `symbols.md`에 있다.
- `insights.md`: 공부하며 얻은 통찰과 호기심을 모은다. 항목마다 `##` 제목을 쓰고, 관련 노트가 있을 때만 링크한다.
- 노트 `X.md`의 notebook은 `notebooks/X.ipynb`, 그림은 `figures/X/` 아래에 둔다. `notebooks/`와 `figures/`는 처음 필요할 때 만든다.

## notebook과 그림

- 단순한 수치 확인과 그래프는 notebook에만 둔다. md 노트에서는 notebook으로 링크한다.
- 유도와 증명의 결정적인 순간에는 그림을 `figures/X/`에 저장해 md 본문에 반드시 넣는다. 예를 들어 정규분포를 유도할 때는 정규분포 그림이 본문에 있어야 한다.
- 둘 중 어느 쪽인지 애매하면 사용자에게 묻는다.
- 애니메이션은 GIF로 `figures/X/`에 저장해 md에 넣는다. GitHub은 notebook의 JavaScript 출력을 그리지 않는다.
- 그림은 흰 배경으로 저장한다(`facecolor="white"`). 배경이 투명하면 GitHub 다크 모드에서 검은 글씨가 보이지 않는다.
- notebook에는 수식을 쓰지 않는다. GitHub의 notebook 수식 렌더링은 검증하지 않았다. 텍스트 셀에는 제목과 md 노트로 가는 링크만 둔다. 수식이 꼭 필요해지면 `.claude/rules/math-notation.md`의 검증 절차를 따라 `tests/`에서 먼저 확인한다.
- notebook은 실행 결과를 저장한 채로 커밋한다. 코드를 바꿨을 때만 다시 실행한다.

## 이름을 바꿀 때

- 노트 이름이 바뀌면 notebook 파일과 `figures/` 디렉토리 이름도 같이 바꾼다(`git mv`).
- 파일이나 디렉토리 이름, 또는 `##` 같은 제목이 바뀌면 저장소 전체에서 옛 경로와 앵커를 검색해 링크를 모두 고친다. README, CLAUDE.md, notebook 안의 링크, notebook 코드의 `savefig` 경로도 포함한다.
- 다 고친 뒤 링크 검사 스크립트를 돌려 깨진 링크가 없는지 확인한다.

## 규칙 파일

- 노트에 수식을 쓸 때는 반드시 `.claude/rules/math-notation.md`를 따른다.
- `symbols.md`를 쓸 때는 `.claude/rules/symbols.md`를 따른다.

하위 폴더에서 세션을 열어 이 규칙 파일들이 로드되지 않았다면 먼저 읽는다.

## 명령

Python 환경은 루트의 `pyproject.toml` 하나를 uv로 관리한다.

```bash
uv sync                      # 기본 패키지와 notebook 실행 도구 설치
uv sync --group dl           # 딥러닝 단계에서 torch까지 설치

# notebook을 실행하고 결과를 파일 안에 저장
uv run jupyter nbconvert --to notebook --execute --inplace probability/notebooks/normal-distribution.ipynb

# 저장소 안의 상대 링크와 제목 앵커 검사 (표준 라이브러리만 사용)
uv run python tests/check_links.py
```

수식 렌더링에는 자동 검사가 없다. `tests/math-rendering.md`를 GitHub과 로컬 에디터 미리보기에서 눈으로 확인한다. 에디터는 VS Code가 아니어도 된다.
