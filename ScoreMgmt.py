#次の条件を満たすStudentクラスを作成してください。
#- 名前と点数のリストを受け取る。
#- average()メソッドで平均点を返す。
#- highest()メソッドで最高点を返す。
#- lowest()メソッドで最低点を返す。
#- introduce()メソッドで名前と平均点を表示する。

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