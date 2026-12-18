import numpy as np
#1. 0から99までの整数を含む1次元配列を作る。
print("","Q1:","-------------",sep="\n")
i = np.arange(100)
print(i)
print("-------------","Q1 Finish","",sep="\n")

#2. その配列を10行10列の2次元配列に変換する。
print("","Q2:","-------------",sep="\n")
w = i.reshape(10,10)
print(w)
print("-------------","Q2 Finish","",sep="\n")

#3. 各行の平均、各列の平均を求める。
print("","Q3:","-------------",sep="\n")
print("各行の平均:",w.mean(axis = 1))
print("各列の平均:",w.mean(axis = 0))
print("-------------","Q3 Finish","",sep="\n")

#4. 全体の最大値、最小値、標準偏差を求める。
print("","Q4:","-------------",sep="\n")
print("最大値:",w.max())
print("最小値:",w.min())
print("標準偏差:",w.std())
print("-------------","Q4 Finish","",sep="\n")

#5. 2つの3行3列の行列を作り、行列積を計算する。
print("","Q5:","-------------",sep="\n")
A = np.arange(2,20,2).reshape(3,3)
B = np.arange(3,30,3).reshape(3,3)
print(A,"\n")
print(B,"\n")
print(A@B)
print("-------------","Q5 Finish","",sep="\n")