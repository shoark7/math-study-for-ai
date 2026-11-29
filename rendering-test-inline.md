# 인라인 수식 검증표

모든 줄이 GitHub, VS Code, Claude 미리보기에서 똑같이 렌더링되어야 합니다. 규칙은 [CLAUDE.md](CLAUDE.md)를 따릅니다.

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
| 절댓값 (표 안에서는 \lvert \rvert) | $\lvert x \rvert + \lVert 𝐯 \rVert_2$ |

## 인라인에서 쓰지 않는 표기 (GitHub에서 깨짐)

```text
\{ \}              → \lbrace \rbrace
\, \: \;           → \thinspace, \quad, \qquad
\medspace \thickspace → GitHub 미정의
\| \$              → \lVert \rVert / 달러 기호 쓰지 않음
[a, b](x)          → [a, b] (x)
$`...`$            → Claude 미리보기에서 깨짐
```
