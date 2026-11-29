# 수식 렌더링 회귀 테스트

[수식 작성 규칙](../.claude/rules/math-notation.md)이 실제로 통하는지 확인하는 파일입니다.
"검증 대기"를 뺀 모든 섹션은 GitHub, VS Code, Claude 미리보기에서 깨진 곳 없이 나와야 합니다.
깨진 곳이 생기면 렌더링 환경이 바뀐 것이니 규칙을 다시 점검합니다.

## 1. 블록 수식

```math
\begin{aligned}
\ell(\mu) &= \sum_{i=1}^{n} \log 𝒩(x_i \mid \mu, \sigma^2) \\
&= -\frac{n}{2}\log(2\pi\sigma^2) - \frac{1}{2\sigma^2}\sum_{i=1}^{n}(x_i-\mu)^2
\end{aligned}
```

```math
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1}
= \frac{1}{ad-bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix},
\qquad
\mathrm{ReLU}'(x) = \begin{cases} 1 & x > 0 \\ 0 & x \le 0 \end{cases}
```

## 2. 인라인 수식

1. 밑줄 여러 개: 관측값 $x_1, \dots, x_n$이 독립이다.
2. 밑줄과 별표: $x_i * y_j + a_k * b_l$
3. 중괄호: $\lbrace n \in ℕ : n \text{ is even} \rbrace$
4. 공백: $a \thinspace b \quad c \qquad d$
5. 대괄호 뒤 괄호: 구간 $[a, b] (x)$
6. 절댓값과 노름: $|x| + \lVert 𝐯 \rVert_2$
7. 굵은 벡터와 행렬: $𝐀𝐱 = \lambda 𝐱$, $𝐖 \in ℝ^{m \times n}$

| 표 안 | 결과 |
|---|---|
| 아래첨자와 모자 | $x_i$, $\hat{\mu}_{\text{MLE}}$ |
| 절댓값 | $\lvert x \rvert + \lVert 𝐯 \rVert_2$ |

## 3. 유니코드 글꼴 문자

| 용도 | 결과 |
|---|---|
| 수 집합, 기댓값, 확률 | $ℕ \quad ℤ \quad ℚ \quad ℝ \quad ℂ \quad 𝔼 \quad ℙ$ |
| 분포, 손실, 차수, 데이터셋, 공간 | $𝒩 \quad ℒ \quad 𝒪 \quad 𝒟 \quad 𝒳 \quad 𝒴 \quad 𝒮$ |
| 벡터 | $𝐱 \quad 𝐲 \quad 𝐳 \quad 𝐯 \quad 𝐰 \quad 𝐛$ |
| 행렬 | $𝐀 \quad 𝐁 \quad 𝐖 \quad 𝐈 \quad 𝐗$ |
| 영벡터, 일벡터 | $𝟎 \quad 𝟏$ |

## 4. 연산자

인라인: $\mathrm{ReLU}(x)$, $\text{softmax}(𝐳)$, $\arg\max_{\theta} ℒ(\theta)$

```math
𝔼[X] = \sum_{x} x \, ℙ(X = x), \qquad
\hat{\theta} = \mathop{\mathrm{arg\,max}}_{\theta}\, \ell(\theta)
```

## 5. 검증 대기

새 문법은 여기에 추가해 push하고 확인한다. 확인이 끝나면 이 섹션은 비운다.

(비어 있음)
