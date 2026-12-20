import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# 0. データの読み込みと分割（ここが抜けていました）
url = "https://download.mlcc.google.com/mledu-datasets/california_housing_train.csv"
df = pd.read_csv(url)

x = df.drop(columns=["median_house_value"])
y = df["median_house_value"]

x_temp, x_test, y_temp, y_test = train_test_split(
    x, y, test_size=0.15, random_state=42
)
x_train, x_val, y_train, y_val = train_test_split(
    x_temp, y_temp, test_size=0.1765, random_state=42
)

# 1. median_income だけを最小値〜最大値まで細かく動かした仮想データを作る
income_range = np.linspace(
    x_train["median_income"].min(), x_train["median_income"].max(), 200
)

# 他の特徴量はすべて平均値で固定する
X_sim = pd.DataFrame(
    np.tile(x_train.mean().values, (200, 1)), columns=x_train.columns
)
X_sim["median_income"] = income_range

# 2. 2つのモデルで予測値を計算する
lr = LinearRegression().fit(x_train, y_train)
rf = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1).fit(
    x_train, y_train
)

pred_lr = lr.predict(X_sim)
pred_rf = rf.predict(X_sim)

# 3. グラフに描画して線の形を比較する
plt.figure(figsize=(10, 6))

plt.scatter(
    x_val["median_income"],
    y_val,
    alpha=0.15,
    color="gray",
    label="Actual Data (Validation)",
)
plt.plot(
    income_range,
    pred_lr,
    color="blue",
    linewidth=3,
    label="LinearRegression (Linear)",
)
plt.plot(
    income_range,
    pred_rf,
    color="red",
    linewidth=3,
    label="RandomForest (Non-linear)",
)

plt.xlabel("median_income")
plt.ylabel("Predicted House Value")
plt.title("Linear vs Non-linear Prediction Curve")
plt.legend()
plt.grid(True)

# 画像として保存（Codespaces等の画面で開いて確認できます）
plt.savefig("linear_vs_nonlinear.png")
plt.show()