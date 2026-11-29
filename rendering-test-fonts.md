# 글꼴·연산자 검증표

GitHub은 수식을 브라우저 MathML로 그리고, Chrome은 \mathbb \mathcal \mathbf 같은 글꼴 명령을 무시합니다. 그래서 유니코드 문자를 직접 씁니다.

| 용도 | 결과 |
|---|---|
| 수 집합, 기댓값, 확률 | $ℕ \quad ℤ \quad ℚ \quad ℝ \quad ℂ \quad 𝔼 \quad ℙ$ |
| 분포, 손실, 차수, 데이터셋, 공간 | $𝒩 \quad ℒ \quad 𝒪 \quad 𝒟 \quad 𝒳 \quad 𝒴 \quad 𝒮$ |
| 벡터 | $𝐱 \quad 𝐲 \quad 𝐳 \quad 𝐯 \quad 𝐰 \quad 𝐛$ |
| 행렬 | $𝐀 \quad 𝐁 \quad 𝐖 \quad 𝐈 \quad 𝐗$ |
| 영벡터, 일벡터 | $𝟎 \quad 𝟏$ |

## 연산자 이름

| 표기 | 결과 |
|---|---|
| `\mathrm{ReLU}(x)` | $\mathrm{ReLU}(x)$ |
| `\text{ReLU}(x)` | $\text{ReLU}(x)$ |
| `\arg\max_{\theta}` | $\arg\max_{\theta} ℒ(\theta)$ |

## 블록에서 확인

```math
𝔼[X] = \sum_{x} x \, ℙ(X = x), \qquad
X \sim 𝒩(\mu, \sigma^2), \qquad
\hat{\theta} = \mathop{\mathrm{arg\,max}}_{\theta}\, \ell(\theta), \qquad
𝐀𝐱 = \lambda 𝐱
```

## 쓰지 않는 표기

```text
\mathbb{N} \mathcal{N} \mathbf{x} \boldsymbol{x} \mathscr{N}  → Chrome에서 보통 글자로 나옴
\operatorname{ReLU}                                        → GitHub이 차단
굵은 그리스 문자 (𝛉 등)                                     → KaTeX 미지원
```
