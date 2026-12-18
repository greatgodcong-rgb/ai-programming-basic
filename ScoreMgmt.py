#次の条件を満たすStudentクラスを作成してください。
#- 名前と点数のリストを受け取る。
#- average()メソッドで平均点を返す。
#- highest()メソッドで最高点を返す。
#- lowest()メソッドで最低点を返す。
#- introduce()メソッドで名前と平均点を表示する。

class Student():
    def __init__(self,name,score):
        self.name = name
        self.score = score
    def average(self):
        ave = sum(self.score)/len(self.score)
        return ave
    def highest(self):
            return max(self.score)
    def lowest(self):
            return min(self.score)
    def introduce(self):
            print("私は",self.name,"平均点は",self.average())
li = Student("li",[100,80,90])
print("平均点:",li.average())
print("最高点:",li.highest())
print("最低点:",li.lowest())
li.introduce()