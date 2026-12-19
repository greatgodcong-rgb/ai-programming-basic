# import pandas as pd
# from sklearn.datasets import fetch_california_housing
# housing = fetch_california_housing(as_frame=True)
# df = housing.frame
# print(df.shape)
# df.head()

#データ取得（クラウドサーバーがブロックされたので、ウェブサイトで直接にデータを取得しする）
import pandas as pd
url = "https://download.mlcc.google.com/mledu-datasets/california_housing_train.csv"
df = pd.read_csv(url)
print(df.shape)
print(df.head())

#1.df.info()とdf.describe()でデータを確認する。
df.info()
print(df.describe())

#2.欠損値の数を確認する。
print(df.isnull().sum())

#3.特徴量xと目的変数yに分ける。
from sklearn.model_selection import train_test_split
import numpy as np
x = df.drop(columns=["median_house_value"])
y = df["median_house_value"]

#4.Train 70%、Validation 15%、Test 15%に分割する。
x_temp,x_test,y_temp,y_test = train_test_split(x,y,test_size=0.15,random_state=42)
x_train,x_val,y_train,y_val = train_test_split(x_temp,y_temp,test_size=.1765,random_state=42)

#5.LinearRegressionでTrainデータを学習する。
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(x_train,y_train)

#6.ValidationデータでMAE、RMSE、R2を計算する。
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
pred = model.predict(x_val)
print("MAE:",mean_absolute_error(y_val,pred))
print("RMSE:",np.sqrt(mean_squared_error(y_val,pred)))
print("R2:",r2_score(y_val,pred))

#7.特徴量ごとの係数を確認し、どの特徴量が価格に強く影響しているかを考察する。
coef_df = pd.DataFrame({
    "Feature": x.columns,
    "Coefficient": model.coef_
})
# 絶対値が大きい順
coef_df["abs"] = coef_df["Coefficient"].abs()
coef_df = coef_df.sort_values(by="abs", ascending=False).drop(columns=["abs"])

print(coef_df)
print("bias:", model.intercept_)

#学習曲線の作成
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
plt.savefig("LinearRegression1.png")
plt.show()