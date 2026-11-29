# 글꼴·연산자 표기 비교 테스트

각 행에서 어떤 표기가 의도한 모양으로 나오는지 확인합니다.

## 칠판체 (자연수 집합)

| 표기 | 원문 | 결과 |
|---|---|---|
| mathbb | `\mathbb{N}` | $`\mathbb{N}`$ |
| Bbb | `\Bbb{N}` | $`\Bbb{N}`$ |
| 유니코드 | `ℕ` | $`ℕ`$ |

## 필기체 (정규분포)

| 표기 | 원문 | 결과 |
|---|---|---|
| mathcal | `\mathcal{N}` | $`\mathcal{N}(\mu, \sigma^2)`$ |
| mathscr | `\mathscr{N}` | $`\mathscr{N}(\mu, \sigma^2)`$ |
| 유니코드 | `𝒩` | $`𝒩(\mu, \sigma^2)`$ |

## 연산자 이름

| 표기 | 원문 | 결과 |
|---|---|---|
| mathrm | `\mathrm{ReLU}(x)` | $`\mathrm{ReLU}(x)`$ |
| text | `\text{ReLU}(x)` | $`\text{ReLU}(x)`$ |
| arg max 내장 | `\arg\max_{\theta}` | $`\arg\max_{\theta} L(\theta)`$ |
| mathop | `\mathop{\mathrm{arg\,max}}_{\theta}` | $`\mathop{\mathrm{arg\,max}}_{\theta} L(\theta)`$ |

## 블록에서 다시 확인

```math
\mathbb{N},\ \Bbb{N},\ ℕ \qquad \mathcal{N},\ \mathscr{N},\ 𝒩 \qquad
\hat{\theta} = \mathop{\mathrm{arg\,max}}_{\theta}\, \ell(\theta),\quad
\mathrm{ReLU}'(x) = \begin{cases} 1 & x > 0 \\ 0 & x \le 0 \end{cases}
```
