import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, Lasso, Ridge, SGDRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler


#==========================
# 1. 데이터 로드
#==========================
current_dir = os.path.dirname(os.path.abspath(__file__))


# 산림청 국립산림과학원_홍릉숲생물계절모니터링
# https://www.data.go.kr/data/15125270/fileData.do
file_path = os.path.join(current_dir, "산림청 국립산림과학원_홍릉숲생물계절모니터링.csv")

df = pd.read_csv(file_path)



cols = [c for c in df.columns if "년개화일" in c]
flower_data = df.melt(
    id_vars=["수종명"],
    value_vars=cols,
    var_name="year",
    value_name="bloom_date"
)
flower_data["year"] = flower_data["year"].str.extract(r"(\d{4})").astype(int)
flower_data["bloom_date"] = pd.to_datetime(flower_data["bloom_date"], errors="coerce")
flower_data["bloom_date"] = flower_data.groupby("수종명")["bloom_date"].ffill() # NaN을 앞의값으로 채움
flower_data["doy"] = flower_data["bloom_date"].dt.dayofyear
flower_data = flower_data[flower_data["수종명"] == "왕벚나무"]
flower_data = flower_data[["year", "bloom_date", "doy"]]
flower_data = flower_data.sort_values(by="year")



print("--- flower_data")
print(flower_data)

# 종관기상관측(ASOS) - 자료
# https://data.kma.go.kr/data/grnd/selectAsosRltmList.do?pgmNo=36
file_path = os.path.join(current_dir, "OBS_ASOS_DD.csv")
weather_data = pd.read_csv(file_path)

#print("--- weather_data org")
#print(weather_data.head)

weather_data["일강수량(mm)"] = weather_data["일강수량(mm)"].fillna(0)
weather_data["일시"] = pd.to_datetime(weather_data["일시"])
weather_data["year"] = weather_data["일시"].dt.year
weather_data["month"] = weather_data["일시"].dt.month
weather_data.set_index("일시", inplace=True)


print("--- weather_data")
print(weather_data)


#==========================
# 2. Feature 생성
#==========================

# 2022->개화시기 데이터가 2022년 까지다.
weather_filtered = weather_data[(weather_data["month"] <= 12) & (weather_data["year"] <= 2022)] 
yearly_features = weather_filtered.groupby("year").agg({
    "평균기온(°C)": "mean",
    "일강수량(mm)": "sum",
    "평균 상대습도(%)": "mean",
    "합계 일사량(MJ/m2)": "sum"
}).reset_index()

yearly_features.columns = [
    "year",
    "temp_mean",
    "rain_sum",
    "humidity_mean",
    "solar_sum"
]
'''
#==========================
# 2-1. GDD (Growing Degree Days) 추가
#==========================
T_base = 5
weather_data["gdd"] = weather_data["평균기온(°C)"] - T_base
weather_data["gdd"] = weather_data["gdd"].apply(lambda x: max(0, x))
weather_data["gdd_cum"] = weather_data.groupby("year")["gdd"].cumsum()
gdd_feature = weather_data[
    (weather_data["month"] <= 12) & (weather_data["year"] <= 2022)
].groupby("year")["gdd"].sum().reset_index()

gdd_feature.columns = ["year", "gdd_sum"]
yearly_features = pd.merge(yearly_features, gdd_feature, on="year")
'''

print("--- yearly_features")
print(yearly_features)

#==========================
# 3. 데이터 병합
#==========================
data = pd.merge(flower_data, yearly_features, on="year")


X = data[["temp_mean", "rain_sum", "humidity_mean", "solar_sum"]]
#X = data[["temp_mean", "rain_sum", "humidity_mean", "solar_sum", "gdd_sum"]]
#X = data[["temp_mean", "solar_sum", "gdd_sum"]]
y = data["doy"]


print("--- data")
print(data)


#==========================
# 4. 학습 / 테스트 분리
#==========================
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print("--- X_scaled")
print(X_scaled)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)



#==========================
# 5. 모델 정의
#==========================
models = {
    "Linear": LinearRegression(),
    "SGD" : SGDRegressor(max_iter=100, tol=1e-3, eta0=0.1, random_state=42),
    "Lasso1.0": Lasso(alpha=1.0),
    "Lasso2.0": Lasso(alpha=2.0),
    "Ridge": Ridge(alpha=1.0)
}


#==========================
# 6. 학습 및 평가
#==========================
results = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    mse = mean_squared_error(y_test, pred)
    r2 = r2_score(y_test, pred)

    results[name] = pred

    print(f"\n[{name}]")
    print("MSE:", mse)
    print("R2:", r2)
    print("계수:", model.coef_)    



'''
#==========================
# 7. 미래 예측
#==========================
# (예: 2026년 기상 데이터 입력)
sample = pd.DataFrame({
    "temp_mean": [5.5],
    "rain_sum": [120],
    "humidity_mean": [65],
    "solar_sum": [350]
})

pred_day = models["Linear"].predict(sample)[0]

print("\n예측 개화일 (Day of Year):", int(pred_day))

# 날짜로 변환
pred_date = pd.to_datetime("2023-01-01") + pd.to_timedelta(int(pred_day) - 1, unit='D')
print("예측 개화 날짜:", pred_date.date())    

'''



# =========================
# 8. 시각화
# =========================
# 한글 폰트 설정 (깨짐 방지)
plt.rcParams['font.family'] = 'Malgun Gothic' # Windows 기준
plt.rcParams['axes.unicode_minus'] = False
plt.figure(figsize=(10,5))


plt.subplot(2, 2, 1)

plt.plot(yearly_features['year'], yearly_features["temp_mean"], label="연 평균기온(°C)",marker="o" )
plt.xlabel("Time")
plt.ylabel("°C")
plt.title("날씨 정보")
plt.legend()

plt.subplot(2, 2, 3)
plt.plot(flower_data['year'], flower_data["doy"], label="개화일", marker="o", color="red")
plt.xlabel("Time")
plt.ylabel("Day of Year")
plt.title("개화 정보")


plt.legend()
plt.tight_layout()
plt.show()