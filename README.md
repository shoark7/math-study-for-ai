# [math-study-for-ai](https://github.com/shoark7/math-study-for-ai)

AI를 위한 수학(선형대수, 미적분, 확률, 통계, 정보이론, 삼각함수) 공부 노트입니다.
기호를 정리하고, 가능한 한 증명과 유도까지 직접 해 봅니다.

## 구성

| 디렉토리 | 내용 |
|---|---|
| [linear-algebra](linear-algebra/) | 벡터, 내적, 행렬과 선형 변환, 고윳값, SVD, PCA |
| [calculus](calculus/) | 수열과 극한, 자연상수 e, 미분, 편미분, 행렬 미분, 적분, 미분방정식 |
| [probability](probability/) | 확률의 법칙, 확률분포, 베이즈 정리, 중심극한정리 |
| [statistics](statistics/) | 요약 통계량, 추정(MLE, MAP), 가설 검정, 회귀 |
| [information-theory](information-theory/) | 엔트로피, 교차 엔트로피, KL 발산, JS 발산 |
| [trigonometry](trigonometry/) | 삼각함수, 오일러 공식, 복소수, 푸리에 변환 |
| [deep-learning](deep-learning/) | 위의 수학이 딥러닝 모델에서 쓰이는 곳 |
| [proofs](proofs/) | 증명 기법 연습: 귀류법, 수학적 귀납법 등 |

각 디렉토리의 README에 읽는 순서가 있고, 읽기는 항상 기호 정리(`symbols.md`)에서 시작합니다.
논리, 증명, 집합 기호와 그리스 문자처럼 분야를 가리지 않는 기호는 [공통 기호](symbols.md)에 모았습니다.
수학 개념은 기초 디렉토리에서 정의하고, `deep-learning`에서는 링크로 가져와 모델에서 어떻게 쓰이는지를 봅니다.

## 공부 순서

공부 흐름은 유동적이라 아래는 큰 방향만 잡은 것입니다.

1. **기초**: 『[AI 시대 수학 펀더멘털](https://product.kyobobook.co.kr/detail/S000221698012)』을 순서대로 읽고, 같은 주제를 『[딥러닝을 위한 수학](https://product.kyobobook.co.kr/detail/S000061532888)』에서 함께 봅니다.
   - 확률과 통계: 펀더멘털 1장, 딥러닝을 위한 수학 2~4장
   - 선형대수: 펀더멘털 2~4장, 딥러닝을 위한 수학 5~6장
   - 복소수와 푸리에 변환: 펀더멘털 5~6장
   - 미분: 딥러닝을 위한 수학 7~8장
2. **신경망의 기본**: 역전파, 경사하강법, 활성화 함수, residual connection, 교차 엔트로피 (딥러닝을 위한 수학 9~11장)
3. **Attention과 CNN**: 내적, softmax, 합성곱, 위치 인코딩
4. **생성 모델**: VAE → GAN → flow matching → diffusion

증명 연습([proofs](proofs/))은 순서와 상관없이 틈틈이 합니다.

## 자료

- 『[AI 시대 수학 펀더멘털](https://product.kyobobook.co.kr/detail/S000221698012)』 (민재식, 인사이트, 2026): 주 교재
- 『[딥러닝을 위한 수학](https://product.kyobobook.co.kr/detail/S000061532888)』 (로널드 크노이젤, 류광 옮김, 제이펍, 2022): 함께 보는 교재
- [서울대 '인공지능'](https://etl.snu.ac.kr/courses/69814d5e1e2cfa58d412f1b2) (장병탁): AI 전반을 훑는 강의라 교양으로 봅니다. 확률을 다루는 10~14강과 18강은 따로 챙겨 봅니다.
- [CS230 Deep Learning](https://cs230.stanford.edu/) (Andrew Ng): 신경망의 기본을 공부할 때 필요한 강의만 골라 봅니다.
- [Connected Papers](https://www.connectedpapers.com): 논문의 인용 관계를 그래프로 보여 줍니다. 생성 모델 논문을 따라갈 때 씁니다.

### AI 쪽 공부 주제

NLP 연구실 박사님께 추천받은 주제입니다. 기초 수학을 공부하며 여기로 이어지는 지점을 찾아 갑니다.

- CNN이 feature map을 뽑아내는 방식
- VAE의 구조, latent embedding의 분포 제약(Gaussian), 손실 함수
- GAN으로 어떻게 응용되는지
- flow matching 모델의 손실 함수와 목적
- diffusion 모델의 손실 함수
- residual connection의 역할
- attention module의 기능과 역할
- 비선형 활성화 함수의 흐름(sigmoid → tanh → ReLU → GELU → SiLU)과 역할

## 저장소 규칙

- 수식 작성 규칙: [.claude/rules/math-notation.md](.claude/rules/math-notation.md)
- 기호 문서 작성 규칙: [.claude/rules/symbols.md](.claude/rules/symbols.md)
- 증명과 유도 작성 규칙: [.claude/rules/proof-writing.md](.claude/rules/proof-writing.md)
- 수식 렌더링 테스트: [tests/math-rendering.md](tests/math-rendering.md)
- 노트와 notebook, 그림을 두는 규칙: [CLAUDE.md](CLAUDE.md)

## 로컬에서 실행하기

notebook을 실행하려면 [uv](https://docs.astral.sh/uv/)가 필요합니다.

```bash
uv sync
```

Jupyter notebook을 실행할 수 있는 에디터라면 무엇이든 됩니다(VS Code 등). `.ipynb`를 열고 커널로 저장소의 `.venv`를 고르면 실행할 수 있습니다.


# 만든 이유

전에 일하며 'PM이 개발자 출신이면 개발자와 소통하기 더 쉽다'는 이야기를 들은 적이 있습니다.  
또, MLOps 엔지니어로 일하며 AI 모델 엔지니어들과 소통 시 '내가 더 알았더라면 협업이 더 쉬웠을텐데'라고 느끼기도 했습니다.  

개발자가 되기 전에 전 데이터사이언스를 공부했습니다. 막 '빅데이터'라는 단어가 태동하던 때였죠. (이제는 그 누구도 그런 단어를 쓰지 않습니다만)  
지금도 수학을 좋아하고 특히 확률, 통계를 참 좋아했는데 어느 순간 멈췄습니다.


직장에서 NLP 연구 대학원과 산학 연계 국가 사업 프로젝트 준비하며 NLP 박사 분과 대화를 정말 많이 할 수 있었습니다.  
그분들 통해 많이 개념을 배웠고 재미있었습니다. 프로젝트가 끝났지만 몸이 근질근질하더군요. 열정이 다시 올랐습니다.

AI 관련된 수학을 큰 줄기로 하되 확률, 통계 등도 같이 공부합니다. 단순 수식 정리를 넘어 유도, 증명해 체득하고 '정규 분포는 대체 무엇이 normal'한지 이해합니다. 공부는 관련해 구매한 서적이 있고, 박사님께 추천받은 영상 강의 등이 있습니다. 어디를 어떻게 해야 할지는 모르겠는데 흠...


본업은 개발자이지만, 적어도 AI의 Base 수학을 공부하면 반드시 도움이 되리라 믿습니다.  

