#1から30までの整数について、次のルールに従って出力してください。
#- 3の倍数ならFizz
#- 5の倍数ならBuzz
#- 3と5の両方の倍数ならFizzBuzz
#- それ以外は、その数をそのまま出力する

for i in range(1,31):
  if i%3 == 0 and i%5 == 0:
    print("FizzBuzz")
  elif i%3 == 0:
     print("Fizz")
  elif i%5 == 0:
     print("Buzz")
  else:
    print(i)
