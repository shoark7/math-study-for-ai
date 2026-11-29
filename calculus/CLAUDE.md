# calculus

@README.md

## 범위

여기서 다룬다: 수열과 급수, 극한과 연속, 지수함수와 로그함수, 자연상수 e, 도함수, 편미분, 연쇄법칙, 그래디언트, 극값, 행렬 미분, 야코비 행렬, 헤세 행렬, 테일러 전개, 적분, 상미분방정식(ODE), 볼록함수와 라그랑주 승수 같은 최적화 조건

다른 디렉토리로 보낸다:

- 역전파와 경사하강법 → [deep-learning/training](../deep-learning/training/). 연쇄법칙 자체는 여기서 정의한다.
- 확률밀도의 적분과 기댓값 → [probability](../probability/). 적분 기법은 여기서 다룬다.
- 삼각함수의 정의와 성질 → [trigonometry](../trigonometry/). 삼각함수, 지수함수, 로그함수의 미분과 적분은 여기서 다룬다.

## 여러 분야에서 쓰이는 개념

- 자연상수 e는 여기서 정의한다. 오일러 공식([trigonometry](../trigonometry/)), 정규분포와 포아송 분포([probability](../probability/)), 자연로그와 정보량 단위 nat([information-theory](../information-theory/)), softmax와 sigmoid([deep-learning](../deep-learning/))에서는 여기로 링크한다.
- 지수와 로그의 기본 성질은 `basics.md`에 둔다. 확률의 로그우도나 정보이론의 엔트로피에서 log를 쓸 때는 여기로 링크한다.

## 나중에 나눌 수 있는 것

- 볼록함수, 라그랑주 승수 같은 최적화 노트가 많이 쌓이면 `optimization/`으로 나눌지 사용자에게 제안한다.

## 딥러닝과의 연결

공부하다 아래와 이어지는 지점이 나오면 사용자에게 먼저 알려 준다.

- 역전파는 연쇄법칙을 계산 그래프 위에서 반복해서 적용한 것이다.
- residual connection은 야코비 행렬에 항등 행렬을 더해 기울기가 사라지지 않게 한다.
- 활성화 함수의 도함수 모양이 기울기 소실을 좌우한다.
- softmax와 sigmoid는 eˣ로 만든다. eˣ는 미분해도 eˣ라서 도함수가 깔끔하게 나온다.
- flow matching은 ODE로 분포를 옮기고, diffusion의 score는 로그 밀도의 그래디언트다.
