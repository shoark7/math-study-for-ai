# 정규분포 평균의 최대우도추정(MLE)

## 기호

| 기호 | 읽기 | 뜻 |
|---|---|---|
| $\mathcal{N}(\mu, \sigma^2)$ | 노멀 뮤 시그마 제곱 | 평균 $\mu$, 분산 $\sigma^2$인 정규분포 |
| $\ell(\mu)$ | 엘 오브 뮤 | 로그우도 함수 |
| $\hat{\mu}$ | 뮤 햇 | $\mu$의 추정량 |
| $`x_i`$ | 엑스 아이 | $i$번째 관측값 |

## 유도

관측값 $`x_1, \dots, x_n`$이 서로 독립이고 $X_i \sim \mathcal{N}(\mu, \sigma^2)$를 따른다고 하자.

```math
\begin{aligned}
\ell(\mu) &= \sum_{i=1}^{n} \log \mathcal{N}(x_i \mid \mu, \sigma^2) \\
&= -\frac{n}{2}\log(2\pi\sigma^2) - \frac{1}{2\sigma^2}\sum_{i=1}^{n}(x_i-\mu)^2
\end{aligned}
```

$\mu$로 미분해서 0으로 놓는다.

```math
\frac{\partial \ell}{\partial \mu} = \frac{1}{\sigma^2}\sum_{i=1}^{n}(x_i-\mu) = 0
\;\Longrightarrow\;
\hat{\mu}_{\text{MLE}} = \frac{1}{n}\sum_{i=1}^{n} x_i
```

즉 MLE는 표본평균 $\bar{x}$와 같다. ∎

## 행렬·cases 테스트

```math
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1}
= \frac{1}{ad-bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix},
\qquad
\operatorname{ReLU}'(x) = \begin{cases} 1 & x > 0 \\ 0 & x \le 0 \end{cases}
```

## 특수문자 테스트

중괄호와 공백 명령이 들어간 인라인 수식은 백틱으로 감싼다: $`\{ n \in \mathbb{N} :\: n \text{ is even} \}`$

통화는 본문에서 5달러처럼 글자로 쓰고, 수식 안에서만 $`\$5 + \$3 = \$8`$처럼 이스케이프한다.
