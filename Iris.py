import matplotlib.pyplot as plt
import numpy as np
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
# 1. 新建一张干净的画布，避免和第 3 题的散点图叠在一起
plt.figure()
# 2. 用原始数据 df 按品种分组，分别画出 3 组花瓣长度的直方图
for name, group in df.groupby("species"):
    plt.hist(group["petal length (cm)"], bins=15, alpha=0.5, label=name)
# 3. 正确设置横纵坐标名称（字符串）和图例
plt.xlabel("petal length (cm)")
plt.ylabel("Count")
plt.title("Petal Length Histogram by Species")
plt.legend()
plt.savefig("Histogram.png")
plt.show()
#5. 品種を区別するうえで、どの特徴量が有用かを考察する。