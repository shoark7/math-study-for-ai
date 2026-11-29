# 인라인 수식: 백틱 없이 비교 테스트

각 줄의 A는 백틱 없는 `$...$`, B는 GitHub 전용 `` $`...`$ ``입니다. A가 B와 똑같이 나오면 백틱이 필요 없습니다.

1. 밑줄 여러 개
   - A: 관측값 $x_1, \dots, x_n$이 독립이다.
   - B: 관측값 $`x_1, \dots, x_n`$이 독립이다.
2. 밑줄과 별표
   - A: $x_i * y_j + a_k * b_l$
   - B: $`x_i * y_j + a_k * b_l`$
3. 중괄호와 공백 명령
   - A: $\{ n \in ℕ :\: n \text{ is even} \}$
   - B: $`\{ n \in ℕ :\: n \text{ is even} \}`$
4. 대괄호와 괄호 (링크 문법과 충돌 가능)
   - A: 구간 $[a, b](x)$
   - B: 구간 $`[a, b](x)`$
5. 수식 안 달러
   - A: $\$5 + \$3 = \$8$
   - B: $`\$5 + \$3 = \$8`$

| 표 안 | 결과 |
|---|---|
| A | $x_i$, $\hat{\mu}_{\text{MLE}}$ |
| B | $`x_i`$, $`\hat{\mu}_{\text{MLE}}`$ |

## C: 기호 이스케이프 대신 글자 명령 (백틱 없음)

3. 중괄호 → `\lbrace \rbrace`
   - C: $\lbrace n \in ℕ : n \text{ is even} \rbrace$
4. 공백 → `\thinspace \medspace \thickspace`
   - C: $a \thinspace b \medspace c \thickspace d$
5. 대괄호 뒤 괄호 → 사이에 공백
   - C: 구간 $[a, b] (x)$

| 표 안 절댓값 | 결과 |
|---|---|
| C | $\lvert x \rvert + \lVert \mathbf{v} \rVert_2$ |
