#1.California Housingデータを読み込み、行数・列数・欠損値の数・基本統計量を確認する。
import pandas as pd
print("","Q1:","-------------",sep="\n")
url = "https://download.mlcc.google.com/mledu-datasets/california_housing_train.csv"
df = pd.read_csv(url)
print("行数・列数:",df.shape)
print("データ型や非欠損数:",df.info())
print("\n欠損値の数:\n",df.isnull().sum())
print("\n基本統計量:\n", df.describe())
print("-------------","Q1 Finish",sep="\n")

#2.データをTrain 70%、Validation 15%、Test 15%に分割し、それぞれの件数を表示する。
from sklearn.model_selection import train_test_split
import numpy as np
print("","Q2:","-------------",sep="\n")
x = df.drop(columns=["median_house_value"])
y = df["median_house_value"]
x_temp,x_test,y_temp,y_test = train_test_split(x,y,test_size=0.15,random_state=42)
x_train,x_val,y_train,y_val = train_test_split(x_temp,y_temp,test_size=.1765,random_state=42)
print("Train件数:", len(x_train))
print("Validation件数:", len(x_val))
print("Test件数:", len(x_test))
print("-------------","Q2 Finish",sep="\n")

#3.線形回帰モデルを学習し、ValidationデータでMAE、RMSE、R2を計算する。
print("","Q3:","-------------",sep="\n")
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(x_train,y_train)
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
pred = model.predict(x_val)
mae = mean_absolute_error(y_val,pred)
rmse = np.sqrt(mean_squared_error(y_val,pred))
r2 = r2_score(y_val,pred)
print("MAE:",mae)
print("RMSE:",rmse)
print("R2:",r2)

#4.特徴量ごとの回帰係数を表にまとめ、価格に影響が大きそうな特徴量を考察する。
print("","Q4:","-------------",sep="\n")
coef_df = pd.DataFrame({
    "Feature": x.columns,
    "Coefficient": model.coef_
})
coef_df["abs"] = coef_df["Coefficient"].abs()
coef_df = coef_df.sort_values(by="abs", ascending=False).drop(columns=["abs"])

print(coef_df)
print("bias:", model.intercept_)
# 考察:回帰係数の絶対値が大きい上位3つの特徴量は「longitude（経度）」
# 「latitude（緯度）」「median_income（世帯収入の中央値）」でした。
print("-------------","Q4 Finish",sep="\n")

#5.学習曲線を作成し、過学習または学習不足が起きていないかを説明する。
print("","Q5:","-------------",sep="\n")
sizes = [0.1, 0.3, 0.5, 0.7, 1.0]
train_err, val_err = [], []
for s in sizes:
    n = int(len(x_train) * s)
    m = LinearRegression().fit(x_train[:n], y_train[:n])
    train_err.append(np.sqrt(mean_squared_error(y_train[:n], m.predict(x_train[:n]))))
    val_err.append(np.sqrt(mean_squared_error(y_val, m.predict(x_val))))
import matplotlib.pyplot as plt
plt.plot(sizes, train_err, label="Train")
plt.plot(sizes, val_err, label="Validation")
plt.xlabel("Train size ratio")
plt.ylabel("RMSE")
plt.legend()
plt.savefig("LinearRegression2.png")
plt.show()
# 考察：
# 作成した学習曲線を確認すると、Train（訓練誤差）とValidation（検証誤差）の両方が高いです。
# また、2つの線の差は約2,000〜3,000程度（全体の3〜4%）、小さいです。「過学習（10%以上）」は起きていません。
# しかしながら、R2はただの0.61なので「学習不足」が起きました。
# それを改善するため、ほかのモデル（ランダムフォーレスなど）へ変更する必要があります。

print("-------------","Q5 Finish",sep="\n")

#6.最終モデルのTestデータでの評価結果を1回だけ記録し、ValidationとTestの結果を比較する。
print("","Q6:","-------------",sep="\n")
test_pred = model.predict(x_test)
test_mae = mean_absolute_error(y_test, test_pred)
test_rmse = np.sqrt(mean_squared_error(y_test, test_pred))
test_r2 = r2_score(y_test, test_pred)
compare_df = pd.DataFrame({
    "Metric": ["MAE", "RMSE", "R2"],
    "Validation": [mae, rmse, r2],
    "Test": [test_mae, test_rmse, test_r2]
})
print(compare_df)
# 考察：
# Validation（検証データ）と Test（テストデータ）の評価結果を比較すると、
# MAE（約51,952 → 約50,392）、RMSE（約71,984 → 約69,172）
# R2（約0.613 → 約0.653）となり、大きい変化が起きませんでした。
# このことから、モデルは未知のデータに対しても安定し、過学習は起きていないことが確認できました。
print("-------------","Q6 Finish",sep="\n")
