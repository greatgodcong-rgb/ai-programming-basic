class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)

    def highest(self):
        if not self.scores:
            return None
        return max(self.scores)

    def lowest(self):
        if not self.scores:
            return None
        return min(self.scores)

    def introduce(self):
        avg = self.average()
        print(f"名前: {self.name}、平均点: {avg:.1f}点")


# --- 実行例 ---
student1 = Student("田中太郎", [80, 92, 75, 88])

print("平均点:", student1.average())  # 83.75
print("最高点:", student1.highest())  # 92
print("最低点:", student1.lowest())  # 75
student1.introduce()  # 名前: 田中太郎、平均点: 83.8点

#1. 2つの数を受け取り、大きい方を返す関数max_number(a, b)を作る。
print("","Q1:","-------------",sep="\n")


print("-------------","Q1 Finish","",sep="\n")

#2. リストを受け取り、平均値を返す関数average(numbers)を作る。
print("","Q2:","-------------",sep="\n")


print("-------------","Q2 Finish","",sep="\n")

#3. 長方形の縦と横を受け取り、面積を返す関数を作る。
print("","Q3:","-------------",sep="\n")


print("-------------","Q3 Finish","",sep="\n")

#4. Rectangleクラスを作り、縦・横・面積を扱えるようにする。
print("","Q4:","-------------",sep="\n")


print("-------------","Q4 Finish","",sep="\n")