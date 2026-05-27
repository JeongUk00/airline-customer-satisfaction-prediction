# Airline Customer Satisfaction Prediction

항공사 고객 만족도 설문 데이터를 기반으로 만족/불만족을 예측하고, 불만족 고객을 놓치지 않기 위한 모델 개선 전략을 정리한 딥러닝 미니 프로젝트입니다.

## Project Overview

이 프로젝트는 고객 만족도가 단일 서비스 요소만으로 결정되지 않고, 탑승 전 경험, 기내 연결성, 여행 맥락이 함께 작용한다는 문제의식에서 출발했습니다. 특히 항공사 입장에서는 단순 정확도보다 실제 불만족 고객을 얼마나 잘 찾아내는지가 중요하므로, 클래스 불균형 상황에서 `불만족(0)` 클래스의 재현율과 F1-score 개선에 집중했습니다.

## Repository Structure

```text
.
├── notebooks/
│   └── airline_customer_satisfaction_modeling.ipynb
├── presentation/
│   └── airline_customer_satisfaction_presentation.pptx
├── docs/
│   ├── project-summary.md
│   ├── model-card.md
│   └── fonts.txt
├── src/
│   └── preprocessing.py
├── requirements.txt
└── README.md
```

## Key Tasks

- 설문형 서비스 평가 데이터를 모델 입력 형태로 전처리
- 결측치 처리, 타깃 라벨링, 범주형 변수 인코딩, 원-핫 인코딩, 스케일링 파이프라인 구성
- 기존 Base Model을 새로운 평가 데이터로 검증
- Full Retraining, 추가 학습, Fine-Tuning 방식의 성능 비교
- 항공 서비스 개선 관점의 비즈니스 인사이트 도출

## Modeling Approach

전처리 단계에서는 수치형 결측치를 중앙값으로, 범주형 결측치를 최빈값으로 대체했습니다. 설문 점수형 변수는 `0~5` 범주로 고정한 뒤 원-핫 인코딩했고, 고객 속성 및 여행 유형 변수는 라벨 인코딩과 원-핫 인코딩을 함께 적용했습니다.

모델링 단계에서는 기존 모델의 성능을 기준점으로 삼고, 새로운 학습 데이터에 대해 세 가지 개선 방식을 비교했습니다.

| Approach | Accuracy | Macro F1-score | Notes |
| --- | ---: | ---: | --- |
| Base Model | 0.89 | 0.89 | 만족 클래스 예측에 강하지만 불만족 탐지 개선 여지 존재 |
| Full Retraining | 0.93 | 0.93 | 가장 균형 잡힌 성능, 최종 선택 후보 |
| Continued Training | 0.92 | 0.92 | 낮은 learning rate로 안정적인 추가 학습 |
| Fine-Tuning | 0.91 | 0.91 | 일부 레이어 freeze 후 출력층 재구성 |

## Results

가장 좋은 결과는 모델을 새 데이터로 다시 학습한 Full Retraining 방식에서 나타났습니다. Base Model 대비 정확도는 `0.89`에서 `0.93`으로 상승했고, Macro F1-score 역시 `0.89`에서 `0.93`으로 개선되었습니다. 특히 불만족 고객을 더 안정적으로 탐지할 수 있는 방향으로 모델의 균형이 좋아졌습니다.

## Business Insights

- 불만족 고객 탐지는 항공사의 서비스 개선 우선순위를 정하는 데 직접적으로 연결됩니다.
- 다수의 `0점` 응답은 단순 불만족이 아니라 서비스 미경험 가능성도 있으므로, 서비스 안내와 접근성 개선이 필요합니다.
- 35세 이하와 35세 초과 고객군에서 만족도에 영향을 주는 요인이 다르게 나타나므로, 연령대별 맞춤 서비스 전략이 효과적일 수 있습니다.
- 온라인 예약, 온라인 보딩, 기내 와이파이 등 디지털 접점의 품질 보장이 고객 만족도 향상에 중요합니다.

## Tech Stack

- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- scikit-learn
- TensorFlow Keras
- Joblib

## Files

- [Notebook](notebooks/airline_customer_satisfaction_modeling.ipynb): 전처리, 모델 평가, 추가 학습 실험 전체 흐름
- [Presentation](presentation/airline_customer_satisfaction_presentation.pptx): 팀 발표 자료
- [Project Summary](docs/project-summary.md): 분석 흐름과 결과 요약
- [Model Card](docs/model-card.md): 모델 목적, 입력 데이터, 성능, 한계 정리
