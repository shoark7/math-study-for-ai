# deep-learning

@README.md

## 범위

수학이 모델 안에서 하는 역할을 다룬다. 노트는 하위 디렉토리에 두고, `symbols.md`와 `insights.md`는 deep-learning 전체에서 하나씩 쓴다.
`notebooks/`와 `figures/`는 노트가 있는 하위 디렉토리 안에 둔다.

## 규칙

- 수학 개념의 정의와 유도는 기초 디렉토리에 두고 여기서는 링크한다. 예를 들어 KL 발산의 정의는 [information-theory](../information-theory/)에 있고, VAE 노트는 그 KL 발산이 손실에서 하는 역할을 다룬다.
- 필요한 개념이 기초 디렉토리에 아직 없으면 여기서 정의하지 않는다. 기초 디렉토리에 노트를 먼저 만들지 사용자에게 묻는다.
- 생성 모델은 VAE → GAN → flow matching → diffusion 순서로, 앞 모델과 무엇이 같고 다른지 비교하며 공부한다.
- torch가 필요한 notebook이 생기면 `uv sync --group dl`로 설치한다.
