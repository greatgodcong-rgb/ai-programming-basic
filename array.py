import numpy as np
#次の行列を定義し、各問いに答えてください。
A = np.array([
    [1, 2],
    [3, 4]
])
B = np.array([
    [2, 0],
    [1, 3]
])
#1. A + Bを計算する。
#2. A - Bを計算する。
#3. A @ Bを計算する。
#4. A.Tを計算する。
#5. Aの各行の平均を計算する。

print(A + B,"\n")
print(A - B,"\n")
print(A @ B,"\n")
print(A.T,"\n")
print(A.mean(axis = 1))