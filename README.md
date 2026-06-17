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

