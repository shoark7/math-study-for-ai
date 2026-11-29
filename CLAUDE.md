# math-study-for-ai

AI를 위한 수학(삼각함수, 선형대수, 확률, 통계, AI 수학)을 공부하는 노트 저장소.
목표는 기호를 정확히 이해하고, 가능한 한 증명과 유도까지 직접 하는 것.
노트는 GitHub에 공개해 다른 사람이 읽거나 강의 자료로 쓸 수 있어야 한다.

## 수식 표기 규칙

노트는 세 곳에서 똑같이 렌더링되어야 한다: GitHub(최우선), VS Code 미리보기(KaTeX), Claude 앱 미리보기.
아래 규칙은 이 저장소의 rendering-test*.md로 실제 확인한 결과다.

### 구분자
- 블록 수식은 항상 ```math 코드 블록. $$ 쓰지 않는다.
- 인라인 수식은 $...$. GitHub 전용 백틱 문법 $`...`$는 쓰지 않는다 (Claude 미리보기에서 깨짐).

### 인라인 수식에서 피할 것 (GitHub이 Markdown 이스케이프로 먼저 처리해 깨짐)
- 백슬래시 + 기호 명령 금지. 글자 명령으로 바꾼다.
  - \{ \} → \lbrace \rbrace
  - \, → \thinspace / 넓은 공백은 \quad, \qquad
  - \: \; \medspace \thickspace 쓰지 않는다 (\medspace, \thickspace는 GitHub에서 미정의)
  - 표 안의 | → \lvert \rvert, ‖ → \lVert \rVert
- ]( 를 붙여 쓰지 않는다 (링크로 인식됨). $[a, b] (x)$처럼 띄운다.
- ```math 블록 안에서는 위 기호 명령(\\, \{, \, 등)을 써도 된다.

### 글꼴 명령 대신 유니코드 문자 (블록·인라인 모두)
GitHub은 수식을 브라우저 MathML로 그리는데, Chrome은 \mathbb \mathcal \mathbf \boldsymbol \mathscr \mathfrak를 무시하고 보통 글자로 보여 준다.

| 용도 | 쓸 문자 |
|---|---|
| 수 집합, 기댓값, 확률 | ℕ ℤ ℚ ℝ ℂ 𝔼 ℙ |
| 분포, 손실, 차수, 데이터셋, 공간 | 𝒩 ℒ 𝒪 𝒟 𝒳 𝒴 𝒮 |
| 벡터 (굵은 소문자) | 𝐱 𝐲 𝐳 𝐯 𝐰 𝐛 |
| 행렬 (굵은 대문자) | 𝐀 𝐁 𝐖 𝐈 𝐗 |
| 영벡터, 일벡터 | 𝟎 𝟏 |

- 표에 없는 문자가 필요하면 Unicode Mathematical Alphanumeric Symbols(U+1D400~)에서 찾고, 이 표에 추가한다.
- 굵은 그리스 문자(𝛉 등)는 KaTeX가 지원하지 않으므로 쓰지 않는다. 파라미터 벡터는 θ로 쓰고 본문에 "벡터"라고 밝힌다.

### 연산자와 기타
- \operatorname 금지 (GitHub이 차단). \mathrm{ReLU}, \arg\max, \mathop{\mathrm{arg\,max}} (블록에서만) 사용.
- \mathrm, \text, \hat, \bar, \sum, \frac, bmatrix, cases, aligned는 문제없음.
- 달러 기호는 본문과 수식 모두에서 쓰지 않는다 ("5달러").
- \newcommand 등 사용자 정의 매크로 금지.
- 새 문법을 쓰기 전에 의심스러우면 rendering-test*.md에 추가해 GitHub에서 먼저 확인한다.
