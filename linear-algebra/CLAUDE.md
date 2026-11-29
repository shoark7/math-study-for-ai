# linear-algebra

@README.md

## 범위

여기서 다룬다: 벡터, 내적과 노름과 거리, 행렬과 선형 변환, 행렬식, 랭크와 부분공간, 고윳값과 고유벡터, 대각화, 공분산 행렬의 분해, SVD, PCA, 의사 역행렬, 텐서

다른 디렉토리로 보낸다:

- 행렬 미분, 야코비 행렬, 헤세 행렬 → [calculus](../calculus/)
- 공분산의 정의와 확률적 의미 → [probability](../probability/). 공분산 행렬을 분해하는 이야기는 여기서 다룬다.
- KL 발산 → [information-theory](../information-theory/)
- 복소수 → [trigonometry](../trigonometry/)

## 딥러닝과의 연결

공부하다 아래와 이어지는 지점이 나오면 사용자에게 먼저 알려 준다.

- 내적은 attention의 유사도 점수이고, 행렬곱은 그 내적을 한꺼번에 계산한 것이다.
- one-hot 벡터와 embedding 행렬의 곱은 행렬에서 행 하나를 꺼내는 것이다.
- 행렬식은 변환이 부피를 몇 배로 바꾸는지를 말한다. flow matching과 normalizing flow의 변수 변환 공식에 나온다.
- 합성곱 층도 선형 변환이다.
