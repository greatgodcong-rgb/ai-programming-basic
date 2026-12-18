#1. 自分の名前、年齢、専攻を変数に保存し、print()で出力する。
print("","Q1:","-------------",sep="\n")
name = "li"
age  = "26"
sennkou = "Information Sciences"
print(f"name:{name}",f"age:{age}",f"sennkou:{sennkou}",sep="\n")
print("-------------","Q1 Finish","",sep="\n")

#2. 1から100までの整数のうち、偶数だけを出力する。
print("","Q2:","-------------",sep="\n")
for i in range(1,100):
    if i%2 ==0:
        print(i)
print("-------------","Q2 Finish",sep="\n")

#3. 点数を入力すると、80以上なら「A」、60以上なら「B」、それ以外なら「C」と表示する。
print("","Q3:","-------------",sep="\n")
score = int(input("please input score:"))
if score >= 80:
    print("A")
elif score >= 60:
    print("B")
else:
    print("C")
print("-------------","Q3 Finish",sep="\n")

#4. FizzBuzzを1から50まで実行する。
print("","Q4:","-------------",sep="\n")
for i in range(1,51):
  if i%3 == 0 and i%5 == 0:
    print("FizzBuzz")
  elif i%3 == 0:
     print("Fizz")
  elif i%5 == 0:
     print("Buzz")
  else:
    print(i)
print("-------------","Q4 Finish",sep="\n")