# AI_EX_03_PredCherryTree
  벗꽃 개화 시기 예측
  기상청(KMA) 종관기상관측(ASOS) 자료와 산림청 홍릉숲 생물계절모니터링 자료를 활용하여, 
  기상 요인에 따른 왕벚나무의 개화 시기(Day of Year, DOY)를 예측하는 머신러닝 프로젝트입니다.

# 주요 기능
  - 데이터 전처리: 기상 데이터(기온, 강수량, 습도, 일사량 등)와 연도별 개화일 데이터의 병합 및 결측치 처리.
  - 머신러닝 모델 학습: scikit-learn을 활용한 다양한 선형 회귀 모델(Linear Regression, SGD, Lasso, Ridge) 비교 및 평가.
  - 결과 시각화: 연도별 평균 기온 변화와 실제 개화일(DOY)의 추이를 matplotlib을 통해 시각적으로 확인.
  - 미래 예측 (확장 가능): 새로운 기상 데이터를 입력하여 향후 개화일을 예측하는 기능 포함 (현재 주석 처리됨).

# 상용 데이터
  본 프로젝트를 실행하기 위해서는 아래의 공공 데이터 CSV 파일이 스크립트와 동일한 디렉토리에 위치해야 합니다.
  1.산림청 국립산림과학원_홍릉숲생물계절모니터링.csv
    출처: [공공데이터포털](https://www.data.go.kr/data/15125270/fileData.do)
    사용 항목: 수종명('왕벚나무'), 연도별 개화일
  2.OBS_ASOS_DD.csv
    출처: 기상청 기상자료개방포털 - 종관기상관측(ASOS) https://data.kma.go.kr/data/grnd/selectAsosRltmList.do?pgmNo=36
    사용 항목: 일시, 평균기온(°C), 일강수량(mm), 평균 상대습도(%), 합계 일사량(MJ/m2)
    
# 학습 모델 (Models Evaluated)   
  데이터는 StandardScaler를 통해 스케일링 된 후 아래의 모델들로 학습 및 평가(MSE, R2 Score)됩니다.
  - LinearRegression: 다중 선형 회귀 모델
  - SGDRegressor: 확률적 경사 하강법을 사용한 회귀
  - Lasso (L1 규제, alpha=1.0 / 2.0)
  - Ridge (L2 규제, alpha=1.0)

# 성능 평가
<img width="702" height="717" alt="image" src="https://github.com/user-attachments/assets/07611d81-4747-4c96-8496-0f2cd0bb9f66" />

  ○ MES 분석
    . Lasso 모델의 경우 제곱 오차가 √(𝟏𝟏.𝟗) 로 평균적으로 개화일의 
      오차가 3.45일 발생 한다는 의미 이다. 

  ○ R2 분석 ( 0~1 )
    . Lasso 모델의 경우 40%로 모델의 변동성을 표현 합니다.

  ○ Lasso 변수 선택 및 계수 분석
    . Alpha=1.0 : “일사량” 제거됨.
    . Alpha=2.0 : “일사량”, “강수량“ 제거됨.
    ☞  일사량은 개화시기 예측에 있어 노이즈로 작용
<img width="1187" height="535" alt="image" src="https://github.com/user-attachments/assets/5fe17dc8-cc05-41fd-a3af-8ea21db739d5" />


# 결론
<img width="695" height="649" alt="image" src="https://github.com/user-attachments/assets/0c5e3c78-5beb-4459-8140-420ca751bec5" />

  ○ Lasso 모델 적용 
   - “일사량” 변수가 개화 예측에 노이즈로 작용함을 L1 규제를 통해 발견함. 
    이를 제거했을 때 모델 설명력이 2배 이상 상승함.
   - 단순회귀 모델 보다는 MES가 약 30% 상승 개선
 
  ○ 기온의 지배적 영향
   - 기온 계수가 가장 큰 음의 값(-2.39)을 가져, 온난화가 개화 시기를 앞
     당기는 주원인임을 통계적으로 확인.

  ○ 문제점 및 개선 방향
   - 20여 년간의 데이터(n=24)는 표본이 너무 수가 적음. 
   - 개화는 일조시간,토양,수분등 기상외 요인도 함께 고려 해야 한다.
<img width="1255" height="576" alt="image" src="https://github.com/user-attachments/assets/8c997cb1-0769-4886-9a81-0bca44cdc00f" />



