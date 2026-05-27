# Model Card

## Model Purpose

항공사 고객 설문 데이터를 기반으로 고객 만족 여부를 이진 분류하는 모델입니다. 운영 관점에서는 불만족 고객을 조기에 식별하여 서비스 개선 우선순위를 정하는 데 활용할 수 있습니다.

## Target

- `1`: Satisfied
- `0`: Neutral or Dissatisfied

## Inputs

고객 정보, 여행 유형, 좌석 등급, 지연 시간, 기내 서비스 평가, 온라인 서비스 평가, 청결도 등 정형 설문 데이터를 입력으로 사용합니다.

## Preprocessing

- 결측치 대체
- 불필요한 식별자 제거
- 타깃 라벨 매핑
- 범주형 변수 인코딩
- 설문 점수형 변수 원-핫 인코딩
- 스케일링

## Performance Summary

최종 후보인 Full Retraining 모델은 새로운 검증 데이터에서 Accuracy 0.93, Macro F1-score 0.93을 기록했습니다.

## Limitations

- 원본 데이터와 저장된 모델/scaler 파일은 현재 레포에 포함되어 있지 않습니다.
- 노트북은 Colab과 로컬 실행을 모두 고려하지만, 재현 실행에는 `base_model.keras`, `scaler.pkl`, `new_train.csv`, `new_test.csv`가 필요합니다.
- 만족도 설문 데이터는 응답 편향과 서비스 미경험 응답이 섞여 있을 수 있어 해석 시 주의가 필요합니다.

## Recommended Next Steps

- 재현 가능한 학습 파이프라인을 위해 데이터/모델 아티팩트 관리 방식 정리
- 클래스 불균형 대응 실험을 별도 노트북 또는 스크립트로 분리
- Feature importance 또는 SHAP 기반 설명 가능성 분석 추가
