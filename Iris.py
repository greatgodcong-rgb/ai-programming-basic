import matplotlib.pyplot as plt
import numpy as np
from sklearn.tree import DecisionTreeClassifier
#Irisデータセットは、アヤメの花の特徴量と品種を記録した有名なデータセットです。本課題では、データの確認、集計、可視化、簡単な考察を行います。
#使用データ
#Colabでは、次のコードでIrisデータセットを読み込めます。
import pandas as pd
from sklearn.datasets import load_iris
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = iris.target
df["species"] = df["species"].map({
    0: "setosa",
    1: "versicolor",
    2: "virginica"
})
print(df.head(),"\n")
#課題内容
#1. データの行数、列数、欠損値の数を確認する。
print("データ行数、列数確認",df.shape)
print("データ欠損値確認",df.isnull().sum(),sep="\n")
#2. 各品種ごとの平均値を求める。
avr = df.groupby("species", as_index=False).mean()
print("品種ごとの平均値",avr,sep="\n")
#3. がくの長さ（sepal length (cm)）と花びらの長さ（petal length (cm)）の散布図を作る。
plt.scatter(df["sepal length (cm)"],df["petal length (cm)"])
plt.xlabel("sepal length (cm)")
plt.ylabel("petal length (cm)")
plt.title("Scatter Plot")
plt.savefig("Scatter.png")
plt.show()
#4. 品種ごとに花びらの長さのヒストグラムを作る。
plt.figure()
for name, group in df.groupby("species"):
    plt.hist(group["petal length (cm)"], bins=15, alpha=0.5, label=name)
plt.xlabel("petal length (cm)")
plt.ylabel("Count")
plt.title("Petal Length Histogram by Species")
plt.legend()
plt.savefig("Histogram.png")
plt.show()
#5. 品種を区別するうえで、どの特徴量が有用かを考察する。
X = df[iris.feature_names]
y = df["species"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
for name, score in zip(iris.feature_names, model.feature_importances_):
    print(f"{name:20s}: {score:.4f}")
#学習済みモデルのテスト
new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
print("预测品种:",prediction) 
#