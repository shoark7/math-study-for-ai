# 수식 작성 규칙 (Markdown + LaTeX)

이 저장소의 노트(.md)에 수식을 쓸 때 따르는 규칙이다.
노트는 세 곳에서 똑같이 렌더링되어야 한다.

1. GitHub: 최우선. 다른 사람이 읽고 강의 자료로 쓴다.
2. 로컬 에디터 미리보기 (KaTeX): 로컬 복습용. VS Code가 아니어도 같은 KaTeX 미리보기를 쓰는 에디터면 된다.
3. Claude 앱 미리보기

모든 규칙은 2026-11-29에 실제로 확인했다 (GitHub은 Chrome 계열 브라우저, 로컬 미리보기는 VS Code 기준). 다른 에디터로 바꾸면 회귀 테스트 파일을 그 에디터의 미리보기로 한 번 확인한다. 회귀 테스트 파일은 `tests/math-rendering.md`다.

## 1. 구분자

- 블록 수식은 항상 ```math 코드 블록으로 쓴다. `$$`는 쓰지 않는다.
- 인라인 수식은 `$...$`로 쓴다.
- GitHub 전용 백틱 문법 `` $`...`$ ``는 쓰지 않는다. Claude 미리보기에서 깨진다.

## 2. 인라인 수식에서 피할 것

GitHub은 인라인 수식을 Markdown 이스케이프로 먼저 처리하기 때문에 백슬래시 뒤에 기호가 오는 명령이 깨진다.

| 쓰지 않는 것 | 대신 쓸 것 | GitHub에서 생기는 문제 |
|---|---|---|
| `\{ \}` | `\lbrace \rbrace` | 중괄호가 사라짐 |
| `\,` `\:` `\;` | `\thinspace`, `\quad`, `\qquad` | `\:`가 `:`로 바뀜 |
| `\medspace` `\thickspace` | `\thinspace`, `\quad` | GitHub에 정의되지 않은 명령 |
| `\\|` | `\lVert \rVert` | 이스케이프로 처리됨 |
| `[a, b](x)` | `[a, b] (x)` (띄어 쓰기) | 링크로 바뀜 |
| 표 안의 `\|x\|` | `\lvert x \rvert` | 표의 칸 구분자로 인식됨 |

```math 블록 안에서는 위의 기호 명령(`\\`, `\{`, `\,` 등)을 써도 된다.

## 3. 글꼴 명령 대신 유니코드 문자

블록과 인라인 모두에 적용한다. GitHub은 수식을 브라우저 내장 MathML로 그리는데, Chrome은 `mathvariant` 속성을 무시한다. 그래서 `\mathbb` `\mathcal` `\mathbf` `\boldsymbol` `\mathscr` `\mathfrak`가 모두 보통 글자로 나온다.

| 용도 | 쓸 문자 | 쓰지 않는 것 |
|---|---|---|
| 수 집합, 기댓값, 확률 | ℕ ℤ ℚ ℝ ℂ 𝔼 ℙ | `\mathbb{N}` 등 |
| 분포, 손실, 차수, 데이터셋, 공간 | 𝒩 ℒ 𝒪 𝒟 𝒳 𝒴 𝒮 | `\mathcal{N}` 등 |
| 벡터 (굵은 소문자) | 𝐱 𝐲 𝐳 𝐯 𝐰 𝐛 | `\mathbf{x}` 등 |
| 행렬 (굵은 대문자) | 𝐀 𝐁 𝐖 𝐈 𝐗 | `\mathbf{A}` 등 |
| 영벡터, 일벡터 | 𝟎 𝟏 | `\mathbf{0}` 등 |

- 표에 없는 문자가 필요하면 Unicode Mathematical Alphanumeric Symbols(U+1D400~)에서 찾고, 이 표에 추가한다.
- 굵은 그리스 문자(𝛉 등)는 KaTeX가 지원하지 않으니 쓰지 않는다. 파라미터 벡터는 θ로 쓰고, 본문에 "벡터"라고 밝힌다.

## 4. 연산자와 기타

- `\operatorname`은 쓰지 않는다. GitHub이 막아 두었다. 대신 아래를 쓴다.
  - 함수 이름: `\mathrm{ReLU}(x)`, `\text{softmax}`
  - 최댓값을 만드는 인자: `\arg\max_{\theta}`
  - 블록에서 첨자를 아래로 내리려면: `\mathop{\mathrm{arg\,max}}_{\theta}`
- 문제없이 확인된 것: `\mathrm`, `\text`, `\hat`, `\bar`, `\sum`, `\frac`, `\log`, `bmatrix`, `cases`, `aligned`
- 달러 기호는 본문과 수식 모두에서 쓰지 않는다. "5달러"처럼 글자로 쓴다.
- `\newcommand` 같은 사용자 정의 매크로는 쓰지 않는다.

## 5. 예시

인라인:

```markdown
관측값 $x_1, \dots, x_n$이 독립이고 $X_i \sim 𝒩(\mu, \sigma^2)$를 따른다.
집합 $\lbrace n \in ℕ : n \text{ is even} \rbrace$, 벡터 $𝐀𝐱 = \lambda 𝐱$
```

블록:

````markdown
```math
\hat{\mu}_{\text{MLE}} = \frac{1}{n}\sum_{i=1}^{n} x_i,
\qquad
\mathrm{ReLU}'(x) = \begin{cases} 1 & x > 0 \\ 0 & x \le 0 \end{cases}
```
````

## 6. 새 문법을 검증하는 절차

이 규칙에 없는 명령이나 기호를 쓰려는데 확신이 없으면, 노트에 바로 쓰지 말고 아래 순서를 따른다.
테스트 파일은 저장소 루트에 만들지 않는다.

1. `tests/math-rendering.md`의 "5. 검증 대기" 섹션에 시험할 표기를 추가한다. 인라인과 블록 중 쓸 형태로 넣는다.
2. 커밋하고 push한 뒤, GitHub에서 그 파일을 열어 확인한다. 로컬 에디터 미리보기(VS Code 계열은 `Cmd+Shift+V`)에서도 확인한다.
3. 결과에 따라 처리한다.
   - 통과하면: 그 표기를 1~4 중 맞는 섹션으로 옮기고, 이 규칙 파일에 추가한다.
   - 실패하면: 대체 표기를 찾아 1번부터 다시 한다. 실패한 표기는 이 규칙의 "쓰지 않는 것"에 추가한다.
4. "검증 대기" 섹션을 다시 "(비어 있음)"으로 되돌리고, 규칙과 테스트 파일을 함께 커밋한다.

`tests/math-rendering.md`에서 "검증 대기"를 뺀 섹션이 깨져 보이면, GitHub이나 브라우저의 렌더링 방식이 바뀐 것이다. 이때는 해당 규칙을 다시 점검한다.
