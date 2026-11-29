# 딥러닝 (deep-learning)

기초 디렉토리에서 공부한 수학이 딥러닝 모델에서 어떻게 쓰이는지 봅니다.
수학 개념은 기초 디렉토리로 링크하고, 여기서는 모델 안에서 그 개념이 하는 역할을 다룹니다.

## 읽는 순서

1. [기호](symbols.md)
2. [기본](basics.md)

## 하위 디렉토리

각 하위 디렉토리의 README에 그 안의 읽는 순서가 있습니다.

- [building-blocks](building-blocks/): 모델의 부품. 활성화 함수(sigmoid → tanh → ReLU → GELU → SiLU), residual connection, attention, 합성곱과 feature map, embedding, softmax, 정규화를 다룹니다.
- [training](training/): 학습. 손실 함수, 역전파, 경사하강법, 운동량, Adam 같은 최적화 기법을 다룹니다.
- [generative-models](generative-models/): 생성 모델. VAE → GAN → flow matching → diffusion 순서로, 앞 모델과 무엇이 같고 다른지 비교하며 공부합니다.

## 그 밖

- [통찰 모음](insights.md)

## 자료

- 『딥러닝을 위한 수학』 9장(신경망의 데이터 흐름), 10장(역전파), 11장(경사하강법)
- 서울대 '인공지능' 15~16강 (인공 신경망, 심층 신경망)
- [CS230 Deep Learning](https://cs230.stanford.edu/): 필요한 강의만 골라 봅니다.
- [Connected Papers](https://www.connectedpapers.com): 생성 모델 논문을 따라갈 때 씁니다.
