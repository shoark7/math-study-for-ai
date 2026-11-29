# 삼각함수 기본

이 디렉토리의 다른 노트들이 전제로 하는 정의와 기본 공식을 모읍니다.
내용이 길어지거나 따로 공부할 만큼 커지면 별도 노트로 나누고 여기서 링크합니다.

그림을 그린 코드는 [notebooks/basics.ipynb](notebooks/basics.ipynb)에 있습니다.

## 왜 삼각함수인가

원 위를 도는 점의 위치를 각 하나로 나타내는 함수다. 그래서 회전과 반복이 있는 곳이면 어디에나 나온다. 파동, 푸리에 변환, Transformer의 위치 인코딩이 모두 여기서 출발한다.

## 각을 호의 길이로 재기: 라디안

반지름이 1인 원을 **단위원**이라 한다. 각의 크기를 도(°) 대신, 그 각이 단위원에서 잘라 내는 **호의 길이**로 잰다. 이 단위가 **라디안**(rad)이다.

단위원의 둘레는 $2\pi \times 1 = 2\pi$이므로 한 바퀴 360°는 $2\pi$ rad이다.

| 도 | 0° | 30° | 45° | 60° | 90° | 180° | 360° |
|---|---|---|---|---|---|---|---|
| 라디안 | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\pi$ | $2\pi$ |

이 디렉토리에서 각은 따로 말하지 않으면 라디안이다. 라디안으로 재야 미적분에서 sin의 도함수가 정확히 cos이 된다.

## 단위원으로 정의하기

![단위원 위의 점 P(θ)의 x좌표가 cos θ, y좌표가 sin θ이고, 점 (1, 0)에서 P(θ)까지의 호의 길이가 θ다](figures/basics/unit-circle.svg)

점 $(1, 0)$에서 출발해 단위원을 따라 시계 반대 방향으로 호의 길이 $\theta$만큼 간 점을 $P(\theta)$라 하자. $\theta < 0$이면 시계 방향으로 간다.

```math
P(\theta) = (\cos\theta,\ \sin\theta), \qquad \tan\theta = \frac{\sin\theta}{\cos\theta} \quad (\cos\theta \neq 0)
```

- $\cos\theta$: $P(\theta)$의 x좌표
- $\sin\theta$: $P(\theta)$의 y좌표

직각삼각형으로 배운 정의(sin = 높이 / 빗변)와는 $0 < \theta < \frac{\pi}{2}$에서 같다. 빗변이 반지름 1이므로 높이가 곧 y좌표다. 단위원 정의는 같은 방식으로 둔각, 음수인 각, 한 바퀴를 넘는 각까지 정의한다.

## 정의에서 바로 나오는 성질

### 피타고라스 항등식

```math
\sin^2\theta + \cos^2\theta = 1
```

$\sin^2\theta$는 $(\sin\theta)^2$를 줄여 쓴 것이다.

| | 식 | 근거 |
|---|---|---|
| ① | $x^2 + y^2 = 1$ | 단위원 위의 점 $(x, y)$는 원점과의 거리가 1 (피타고라스 정리) |
| ② | $\cos^2\theta + \sin^2\theta = 1$ | ①에 $(x, y) = P(\theta) = (\cos\theta, \sin\theta)$를 대입 ∎ |

이 항등식에서 다시 두 가지가 따라 나온다.

**sin과 cos의 범위**: $-1 \le \sin\theta \le 1$, $-1 \le \cos\theta \le 1$

| | 식 | 근거 |
|---|---|---|
| ① | $\cos^2\theta \ge 0$ | 실수의 제곱은 0 이상 |
| ② | $\sin^2\theta = 1 - \cos^2\theta \le 1$ | 피타고라스 항등식, ① |
| ③ | $\lvert \sin\theta \rvert \le 1$ | ②의 양변에 제곱근 |
| ④ | $-1 \le \sin\theta \le 1$ | ③을 풀어 씀. cos도 같은 방법 ∎ |

**tan과의 관계**: $1 + \tan^2\theta = \frac{1}{\cos^2\theta}$

| | 식 | 근거 |
|---|---|---|
| ① | $\frac{\sin^2\theta}{\cos^2\theta} + 1 = \frac{1}{\cos^2\theta}$ | 피타고라스 항등식의 양변을 $\cos^2\theta$로 나눔 ($\cos\theta \neq 0$) |
| ② | $\tan^2\theta + 1 = \frac{1}{\cos^2\theta}$ | $\tan\theta = \frac{\sin\theta}{\cos\theta}$ ∎ |

### 주기: 한 바퀴 돌면 제자리

$\theta$와 $\theta + 2\pi$는 단위원 위의 같은 점이다. 몇 바퀴를 더 돌아도 마찬가지이므로

```math
\forall n \in ℤ, \quad \sin(\theta + 2n\pi) = \sin\theta, \quad \cos(\theta + 2n\pi) = \cos\theta
```

모든 $x$에서 $f(x + T) = f(x)$가 되는 가장 작은 양수 $T$를 $f$의 **주기**라 한다. sin과 cos의 주기는 $2\pi$다.

### 대칭: 점을 뒤집으면

![P(θ)를 x축에 대해 뒤집으면 P(−θ), 직선 y = x에 대해 뒤집으면 P(π/2 − θ)가 된다](figures/basics/symmetry.svg)

| 뒤집기 | 좌표의 변화 | 뒤집은 점 | 결과 |
|---|---|---|---|
| x축에 대해 | $(x, y) \to (x, -y)$ | $P(-\theta)$ | $\cos(-\theta) = \cos\theta$, $\sin(-\theta) = -\sin\theta$ |
| 직선 $y = x$에 대해 | $(x, y) \to (y, x)$ | $P(\frac{\pi}{2} - \theta)$ | $\sin(\frac{\pi}{2} - \theta) = \cos\theta$, $\cos(\frac{\pi}{2} - \theta) = \sin\theta$ |

뒤집은 점이 왜 그 각의 점인지는 그림에서 각을 보면 된다.

- x축에 대해 뒤집으면 x축 위로 $\theta$만큼 돈 점이 x축 아래로 $\theta$만큼 돈 점, 곧 $-\theta$의 점이 된다.
- 직선 $y = x$에 대해 뒤집으면 x축과 이루던 각 $\theta$가 y축과 이루는 각이 된다. 그 점과 x축 사이의 각은 $\frac{\pi}{2} - \theta$다.

$\cos(-\theta) = \cos\theta$처럼 입력의 부호를 바꿔도 값이 같은 함수를 **짝함수**, $\sin(-\theta) = -\sin\theta$처럼 값의 부호도 따라 바뀌는 함수를 **홀함수**라 한다.

cosine이라는 이름도 여기서 나왔다. 더해서 $\frac{\pi}{2}$가 되는 두 각을 서로의 **여각**(complement)이라 하는데, cosine은 "여각의 sine"(complement's sine)이다.

### 특수각의 값

![단위원 안에서 O, A(1, 0), P(π/3)가 정삼각형을 이루고, P에서 내린 수선의 발 H가 OA를 반으로 나눈다](figures/basics/special-angle-pi-3.svg)

$\theta = 0$과 $\theta = \frac{\pi}{2}$는 정의에서 바로 나온다: $P(0) = (1, 0)$, $P(\frac{\pi}{2}) = (0, 1)$.

**$\theta = \frac{\pi}{3}$**: 원점 O, $A = (1, 0)$, $P = P(\frac{\pi}{3})$를 꼭짓점으로 하는 삼각형을 본다.

| | 식 | 근거 |
|---|---|---|
| ① | 삼각형 OAP는 정삼각형 | OA = OP = 1(반지름)인 이등변삼각형이고 꼭지각이 $\frac{\pi}{3}$이므로 두 밑각도 $\frac{1}{2}(\pi - \frac{\pi}{3}) = \frac{\pi}{3}$ |
| ② | $\cos\frac{\pi}{3} = \frac{1}{2}$ | 정삼각형에서 P의 수선의 발 H는 OA의 중점 |
| ③ | $\sin\frac{\pi}{3} = \sqrt{1 - \frac{1}{4}} = \frac{\sqrt{3}}{2}$ | 피타고라스 항등식, P가 x축 위쪽이므로 $\sin\frac{\pi}{3} > 0$ |

**$\theta = \frac{\pi}{6}$**: 대칭으로 $\frac{\pi}{3}$의 값을 바로 쓴다.

| | 식 | 근거 |
|---|---|---|
| ① | $\sin\frac{\pi}{6} = \cos(\frac{\pi}{2} - \frac{\pi}{6}) = \cos\frac{\pi}{3} = \frac{1}{2}$ | 대칭 $\sin\theta = \cos(\frac{\pi}{2} - \theta)$ |
| ② | $\cos\frac{\pi}{6} = \sin\frac{\pi}{3} = \frac{\sqrt{3}}{2}$ | 대칭 $\cos\theta = \sin(\frac{\pi}{2} - \theta)$ |

**$\theta = \frac{\pi}{4}$**: 대칭과 피타고라스 항등식을 같이 쓴다.

| | 식 | 근거 |
|---|---|---|
| ① | $\sin\frac{\pi}{4} = \cos\frac{\pi}{4}$ | 대칭 $\sin\theta = \cos(\frac{\pi}{2} - \theta)$에서 $\frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4}$ |
| ② | $2\cos^2\frac{\pi}{4} = 1$ | 피타고라스 항등식에 ① 대입 |
| ③ | $\cos\frac{\pi}{4} = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$ | P가 제1사분면에 있으므로 양수인 근 ∎ |

| $\theta$ | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ |
|---|---|---|---|---|---|
| $\sin\theta$ | $0$ | $\frac{1}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{3}}{2}$ | $1$ |
| $\cos\theta$ | $1$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{1}{2}$ | $0$ |
| $\tan\theta$ | $0$ | $\frac{1}{\sqrt{3}}$ | $1$ | $\sqrt{3}$ | 정의되지 않음 |

sin 행은 $\frac{\sqrt{0}}{2}, \frac{\sqrt{1}}{2}, \frac{\sqrt{2}}{2}, \frac{\sqrt{3}}{2}, \frac{\sqrt{4}}{2}$로 읽으면 외우기 쉽고, cos 행은 그 순서를 뒤집은 것이다.

### 그래프: 원운동의 그림자

![단위원 위의 점의 높이를 θ에 따라 옆으로 펼치면 sin 그래프가 되고, cos 그래프는 sin 그래프를 왼쪽으로 π/2 옮긴 모양이다](figures/basics/circle-to-wave.svg)

$\theta$를 가로축으로 펼치고 $P(\theta)$의 높이 $\sin\theta$를 찍으면 sin 그래프가 된다. 원을 한 바퀴($2\pi$) 돌 때마다 같은 모양이 반복된다.

cos 그래프는 sin 그래프를 왼쪽으로 $\frac{\pi}{2}$만큼 옮긴 것이다. 앞에서 구한 두 성질만으로 보일 수 있다.

| | 식 | 근거 |
|---|---|---|
| ① | $\cos\theta = \cos(-\theta)$ | cos은 짝함수 |
| ② | $\cos(-\theta) = \sin(\frac{\pi}{2} - (-\theta))$ | 대칭 $\cos\alpha = \sin(\frac{\pi}{2} - \alpha)$에 $\alpha = -\theta$를 넣음 |
| ③ | $\cos\theta = \sin(\theta + \frac{\pi}{2})$ | ①, ② ∎ |
