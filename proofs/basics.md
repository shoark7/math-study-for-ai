# 증명 연습 기본

이 디렉토리의 다른 노트들이 전제로 하는 정의와 기본 공식을 모읍니다.
내용이 길어지거나 따로 공부할 만큼 커지면 별도 노트로 나누고 여기서 링크합니다.

기호는 [공통 기호](../symbols.md)에 있습니다.

## 명제와 논리 법칙

**명제**는 참인지 거짓인지가 분명한 문장이다. "7은 소수다"는 명제이고, "7은 예쁜 수다"는 명제가 아니다.

### P ⇒ Q는 언제 참인가

| $P$ | $Q$ | $P \Rightarrow Q$ | $\neg Q \Rightarrow \neg P$ |
|---|---|---|---|
| 참 | 참 | 참 | 참 |
| 참 | 거짓 | **거짓** | **거짓** |
| 거짓 | 참 | 참 | 참 |
| 거짓 | 거짓 | 참 | 참 |

$P \Rightarrow Q$는 "비가 오면 우산을 가져온다"는 약속과 같다. 약속이 깨지는 경우는 비가 왔는데($P$ 참) 우산을 안 가져온($Q$ 거짓) 때 하나뿐이다. 비가 오지 않은 날에는 우산을 가져오든 말든 약속을 어기지 않았으므로 참이다.

표의 마지막 두 열은 모든 줄에서 같다. 이것이 아래 "대우" 법칙의 증명이다.

### 증명에 자주 쓰는 법칙

| 이름 | 식 | 쓰는 곳 |
|---|---|---|
| 대우 | $(P \Rightarrow Q) \Leftrightarrow (\neg Q \Rightarrow \neg P)$ | $P \Rightarrow Q$ 대신 $\neg Q \Rightarrow \neg P$를 보여도 된다(대우 증명) |
| 역은 다르다 | $P \Rightarrow Q$가 참이어도 $Q \Rightarrow P$는 거짓일 수 있다 | $x = 2 \Rightarrow x^2 = 4$는 참이지만, $x^2 = 4 \Rightarrow x = 2$는 거짓($x = -2$) |
| 드모르간 | $\neg(P \land Q) \Leftrightarrow (\neg P \lor \neg Q)$ | "둘 다 참"을 부정하면 "적어도 하나는 거짓" |
| 드모르간 | $\neg(P \lor Q) \Leftrightarrow (\neg P \land \neg Q)$ | "적어도 하나는 참"을 부정하면 "둘 다 거짓" |
| 양화사의 부정 | $\neg(\forall x, P(x)) \Leftrightarrow \exists x, \neg P(x)$ | "모든 x에서 성립"이 거짓임을 보이려면 성립하지 않는 x 하나(반례)면 된다 |
| 양화사의 부정 | $\neg(\exists x, P(x)) \Leftrightarrow \forall x, \neg P(x)$ | "그런 x가 있다"를 부정하면 "모든 x가 그렇지 않다" |
| 귀류법 | $(\neg P \Rightarrow \bot) \Rightarrow P$ | $P$가 거짓이라고 가정해서 모순이 나오면 $P$는 참이다 |

## 나누어떨어짐

정수 $a \neq 0$, $b$에 대해

```math
a \mid b \quad \Leftrightarrow \quad \exists k \in ℤ,\ b = ka
```

이때 $a$를 $b$의 **약수**, $b$를 $a$의 **배수**라 한다.

**성질 1 (추이성)**: $a \mid b \land b \mid c \Rightarrow a \mid c$

| | 식 | 근거 |
|---|---|---|
| ① | $b = ka$, $c = lb$인 정수 $k$, $l$이 있다 | 나누어떨어짐의 정의 |
| ② | $c = l(ka) = (lk)a$ | ①의 $b$를 대입 |
| ③ | $a \mid c$ | $lk \in ℤ$이므로 정의에 맞는다 ∎ |

**성질 2 (차)**: $a \mid b \land a \mid c \Rightarrow a \mid (b - c)$

| | 식 | 근거 |
|---|---|---|
| ① | $b = ka$, $c = la$인 정수 $k$, $l$이 있다 | 나누어떨어짐의 정의 |
| ② | $b - c = ka - la = (k - l)a$ | ① |
| ③ | $a \mid (b - c)$ | $k - l \in ℤ$이므로 정의에 맞는다 ∎ |

**성질 3 (약수는 그 수보다 크지 않다)**: $a, b \in ℕ$이고 $a \mid b$이면 $a \le b$

| | 식 | 근거 |
|---|---|---|
| ① | $b = ka$인 정수 $k$가 있다 | 나누어떨어짐의 정의 |
| ② | $k \ge 1$ | $a > 0$, $b > 0$이므로 $k > 0$이고, $k$는 정수 |
| ③ | $b = ka \ge 1 \times a = a$ | ②의 양변에 $a > 0$을 곱함 ∎ |

## 소수

2 이상의 자연수 중에서 양의 약수가 1과 자기 자신뿐인 수를 **소수**라 한다.

```math
p \text{ is prime} \quad \Leftrightarrow \quad p \ge 2 \ \land\ \forall d \in ℕ,\ (d \mid p \Rightarrow d = 1 \lor d = p)
```

- 소수: 2, 3, 5, 7, 11, 13, …
- 2 이상이면서 소수가 아닌 수를 **합성수**라 한다. 4 = 2 × 2, 6 = 2 × 3, …
- 1은 소수가 아니다. 1을 소수로 치면 6 = 2 × 3 = 1 × 2 × 3처럼 소인수분해가 여러 가지가 되기 때문이다.

## 정렬 원리

ℕ의 부분집합이 비어 있지 않으면 그 안에 가장 작은 원소가 있다.

```math
\forall S \subseteq ℕ,\quad S \neq \emptyset \ \Rightarrow\ \exists m \in S,\ \forall s \in S,\ m \le s
```

증명하지 않고 받아들이는 자연수의 성질이다. 수학적 귀납법과 같은 힘을 가진 원리로 알려져 있다. 반면 ℤ나 ℝ에서는 성립하지 않는다. 예를 들어 음의 정수 전체의 집합에는 가장 작은 원소가 없다.

## 소인수의 존재

**보조정리**: 2 이상의 모든 자연수는 자신을 나누는 소수(**소인수**)를 적어도 하나 가진다.

```math
\forall n \in ℕ,\quad n \ge 2 \ \Rightarrow\ \exists p,\ (p \text{ is prime}) \land (p \mid n)
```

아이디어: $n$의 약수 중 1보다 큰 가장 작은 수를 고르면, 그 수는 소수일 수밖에 없다.

| | 식 | 근거 |
|---|---|---|
| ① | $S = \lbrace d \in ℕ : d \ge 2 \land d \mid n \rbrace$는 비어 있지 않다 | $n \ge 2$이고 $n \mid n$이므로 $n \in S$ |
| ② | $S$의 가장 작은 원소 $p$가 있다 | ①, 정렬 원리 |
| ③ | $p$가 소수가 아니라고 가정하자 | 귀류법 |
| ④ | $a \mid p$이고 $2 \le a < p$인 $a$가 있다 | ③, 소수의 정의($p \ge 2$이므로 1과 $p$가 아닌 약수가 있다), 성질 3 |
| ⑤ | $a \mid n$ | $a \mid p$, $p \mid n$, 성질 1 |
| ⑥ | $a \in S$인데 $a < p$이다 ⊥ | ④, ⑤. $p$가 $S$에서 가장 작다는 ②와 맞지 않는다 |
| ∴ | $p$는 소수이고 $p \mid n$이다 ∎ | ③의 가정이 거짓, $p \in S$ |
