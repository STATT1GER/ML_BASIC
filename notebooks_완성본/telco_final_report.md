# Telco Churn 최종 보고서

## 1. 문제 정의
- 이탈 가능성이 높은 고객군을 미리 찾고 대응 방향을 정리한다.

## 2. 데이터와 전처리
- Telco 고객 7,032명(결측 11명 제외) × 21열을 사용했다.
- TotalCharges는 공백 문자열 이슈로 pd.to_numeric(errors='coerce')로 변환했다.
- 숫자형 4개는 StandardScaler, 범주형 15개는 OneHotEncoder로 처리했다.

## 3. 모델 비교
- ROC-AUC 기준 최상위 모델은 LogisticRegression (ROC-AUC 0.8359, F1 0.608)이다.
- 정확도 하나가 아니라 F1(이탈)·ROC-AUC를 함께 보고 판단했다.

## 4. 핵심 변수
- 상위 중요 변수는 TotalCharges, tenure, MonthlyCharges이다.
- 중요도는 원인이 아니라 '관련이 큰 신호'로 읽는다.

## 5. 결론
- tenure가 짧고 MonthlyCharges가 높은 Month-to-month 고객군을 우선 관리 대상으로 본다.
- Pipeline + joblib 저장 덕분에 같은 규칙으로 신규 고객 재예측이 가능하다.

## 6. 학습 회고
- 문제 정의 → 정제 → 전처리 → EDA → 모델 비교 → 세그먼트 → 저장까지 한 흐름으로 설명할 수 있게 되었다.