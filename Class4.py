import pandas as pd
import matplotlib.pyplot as plt
#1. CSVファイルを読み込み、先頭5行と基本統計量を表示する。
print("","Q1:","-------------",sep="\n")
df = pd.read_csv("data.csv")
print(df.head)
print("-------------","Q1 Finish","",sep="\n")

#2. 欠損値の数を確認し、適切な方法で処理する。
print("","Q2:","-------------",sep="\n")
print(df.isnull().sum())
df["age"] = df["age"].fillna(df["age"].mean())
print(df["age"])
print("-------------","Q2 Finish","",sep="\n")

#3. カテゴリごとの平均値を集計する。
print("","Q3:","-------------",sep="\n")
Sscore = df.groupby("gender")["score"].mean()
print(Sscore)
print("-------------","Q3 Finish","",sep="\n")

#4. 散布図、ヒストグラム、折れ線グラフをそれぞれ1つ作成する。
print("","Q4:","-------------",sep="\n")
f,[a1,a2,a3] = plt.subplots(1, 3, figsize=(14, 4))

ageTrend = df.groupby("age")["score"].mean()
a1.plot(ageTrend.index, ageTrend.values, marker="o", linewidth=2)
a1.set_xlabel("age")
a1.set_ylabel("score")
a1.set_title("Line Graph")

colors = {"F": "#ee0000", "M": "#0000ee"}
for gender, group in df.groupby("gender"):
    a2.scatter(
        group["age"],
        group["score"],
        label=gender,
        color=colors.get(gender, "gray"),
        s=60,
        alpha=0.75,
        edgecolors="black"
    )
a2.set_xlabel("age")
a2.set_ylabel("score")
a2.set_title("scatter")
a2.set_ylim(65, 100)
a2.legend(title="Gender")
a2.grid(True, linestyle="--", alpha=0.5)

groups = []
labels = []
for name, group in df.groupby("gender"):
    groups.append(group["score"]) 
    labels.append(name)           
a3.hist(
    groups,
    bins=[70, 75, 80, 85, 90, 95, 100],
    color=["#ee0000", "#0000ee"],
    edgecolor="black",
    label=labels
)
a3.set_xlabel("score")
a3.set_ylabel("frequency")
a3.set_title("Histogram")
a3.legend()
a3.grid(True, axis="y", linestyle="--", alpha=0.5)
plt.savefig("Sum Graph.png")
plt.show()
print("-------------","Q4 Finish","",sep="\n")

#5. Irisデータ分析の結果をレポートにまとめる。
print("","Q5:","-------------",sep="\n")
#実装の詳細は Iris.py に記載しています。
print("-------------","Q5 Finish","",sep="\n")