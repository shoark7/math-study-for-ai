# 확률 기호

이 디렉토리에서 처음 공부한 기호를 모읍니다. 새 기호가 나오면 추가합니다.
다른 디렉토리에서 이미 정리한 기호는 다시 쓰지 않고, 그 디렉토리의 기호 문서로 링크합니다.
논리, 증명, 집합 기호와 그리스 문자처럼 분야를 가리지 않는 기호는 [공통 기호](../symbols.md)에 있습니다.

| 기호 | 읽는 법 | 뜻 | 예 | 참고 | 처음 나온 노트 |
|---|---|---|---|---|---|
| X, x | 대문자 엑스, 소문자 엑스, random variable X, value x | 대문자는 확률변수, 소문자는 그 확률변수가 가지는 값 | P(X = 3) = 1/6: 주사위의 눈 X가 3일 확률은 1/6이다 | 확률변수는 이름과 달리 결과마다 수를 붙이는 함수 X : Ω → ℝ다 | [기댓값과 분산](expectation-and-variance.md) |
| P(X = x) | 피 엑스 이퀄 엑스, probability that X equals x | 확률변수 X의 값이 x일 확률 | P(X = 3) = 1/6 | P(ω)는 결과 ω 하나가 나올 확률이다 | [기댓값과 분산](expectation-and-variance.md) |
| P(X = x, Y = y) | 피 엑스 이퀄 엑스 콤마 와이 이퀄 와이, joint probability | X가 x이고 동시에 Y가 y일 확률 | 독립이면 P(X = x, Y = y) = P(X = x) P(Y = y) | 쉼표는 '그리고'로 읽는다 | [기댓값과 분산](expectation-and-variance.md) |
| 𝔼[X] | 이 엑스, 기댓값, expected value of X | X의 값을 확률로 가중평균한 것. 𝔼[X] = Σₓ x · P(X = x) | 주사위의 눈 X의 𝔼[X] = 3.5 | E(X), EX, μ로도 쓴다. 데이터의 평균은 확률이 모두 1/n인 기댓값이다 | [기댓값과 분산](expectation-and-variance.md) |
| Var(X) | 배리언스 엑스, 분산, variance of X | X가 평균에서 벗어난 정도의 제곱의 기댓값. Var(X) = 𝔼[(X − μ)²] | 주사위의 눈 X의 Var(X) = 35/12 | V(X), σ²로도 쓴다. 계산은 𝔼[X²] − (𝔼[X])²가 편하다 | [기댓값과 분산](expectation-and-variance.md) |
| X̄ | 엑스 바, sample mean as a random variable | 확률변수 X₁, …, Xₙ의 평균. 어떤 값이 뽑히느냐에 따라 달라지는 확률변수다 | X₁, …, Xₙ이 i.i.d.이면 Var(X̄) = σ²/n | 관측한 값의 평균은 소문자 x̄로 쓴다 | [기댓값과 분산](expectation-and-variance.md) |
| i.i.d. | 아이아이디, independent and identically distributed | 서로 독립이고 분포가 같은 확률변수들 | X₁, …, Xₙ i.i.d.: 주사위를 n번 따로 던진 눈 | 표본을 모집단에서 무작위로 뽑는다는 가정을 이렇게 쓴다. 분포가 같다는 것은 모양뿐 아니라 평균, 분산까지 모두 같다는 뜻이다. 𝒩(0, 1)과 𝒩(5, 1)은 둘 다 정규분포지만 평균이 달라 분포가 다르므로, 하나씩 뽑아 모으면 i.i.d.가 아니다. 공정한 주사위와 6이 잘 나오는 주사위를 번갈아 던진 눈도 독립이지만 분포가 같지 않다 | [기댓값과 분산](expectation-and-variance.md) |
| 𝒩(μ, σ²) | 엔 뮤 시그마 제곱, normal distribution with mean μ and variance σ² | 평균이 μ, 분산이 σ²인 정규분포 | 𝒩(0, 1): 표준정규분포 | 두 번째 자리는 표준편차가 아니라 분산이다. 𝒩(0.82, 0.02²)은 표준편차가 0.02다 | [중심극한정리와 가설 검정](../statistics/hypothesis-testing.md) |
| X ∼ 𝒩(μ, σ²) | 엑스는 정규분포를 따른다, X follows | 확률변수 X가 오른쪽의 분포를 따른다 | X̄ ∼ 𝒩(μ, σ²/n): 표본평균은 평균 μ, 분산 σ²/n인 정규분포를 따른다 | 근사적으로 따르면 ≈를 쓰기도 한다. 물결표 ~로 쓰는 책이 많다 | [중심극한정리와 가설 검정](../statistics/hypothesis-testing.md) |
