# probability

@README.md

## 범위

여기서 다룬다: 경우의 수와 순열·조합(`basics.md`에 둔다), 표본공간과 사건, 확률의 법칙, 조건부 확률, 베이즈 정리, 결합 확률과 주변 확률, 확률변수, 이산과 연속 확률분포, 기댓값, 분산, 공분산, 정규분포, 큰 수의 법칙, 중심극한정리, 마르코프 체인, 샘플링

다른 디렉토리로 보낸다:

- 데이터로 모수를 추정하거나 가설을 검정하는 것 → [statistics](../statistics/)
- 엔트로피, 교차 엔트로피, KL 발산 → [information-theory](../information-theory/)
- 공분산 행렬의 분해(PCA) → [linear-algebra](../linear-algebra/)
- 중심극한정리의 내용과 가설 검정에서의 쓰임 → [statistics/hypothesis-testing.md](../statistics/hypothesis-testing.md). 중심극한정리의 증명(적률생성함수, 이항분포에서의 유도)은 여기서 다루고 그 노트에서 링크한다.

## 딥러닝과의 연결

공부하다 아래와 이어지는 지점이 나오면 사용자에게 먼저 알려 준다.

- GELU는 입력에 표준정규분포의 누적분포함수를 곱한 것이다.
- attention에서 √d로 나누는 이유는 내적의 분산이 차원 d에 비례하기 때문이다.
- VAE는 latent를 정규분포로 제약하고, diffusion은 정규분포 노이즈를 마르코프 체인으로 더했다가 걷어 낸다.
- 정규분포를 따르는 독립 확률변수의 합도 정규분포라는 성질이 diffusion의 수식을 단순하게 만든다.
