#1. 2つの数を受け取り、大きい方を返す関数max_number(a, b)を作る。
print("","Q1:","-------------",sep="\n")
def max_number(a,b):
    return max(a,b)
print(max_number(99,88))
print("-------------","Q1 Finish","",sep="\n")

#2. リストを受け取り、平均値を返す関数average(numbers)を作る。
print("","Q2:","-------------",sep="\n")
def average(numbers):
    return sum(numbers)/len(numbers)
print(average([99,88,77]))
print("-------------","Q2 Finish","",sep="\n")

#3. 長方形の縦と横を受け取り、面積を返す関数を作る。
print("","Q3:","-------------",sep="\n")
def area(l,w):
    return l*w
print(area(1,2))
print("-------------","Q3 Finish","",sep="\n")

#4. Rectangleクラスを作り、縦・横・面積を扱えるようにする。
print("","Q4:","-------------",sep="\n")
class Rectangle():
    def __init__(self,l,w):
        self.l = l
        self.w = w
    def area(self):
        return self.l * self.w
R1 = Rectangle(2,4)
print(R1.area())
print("-------------","Q4 Finish","",sep="\n")