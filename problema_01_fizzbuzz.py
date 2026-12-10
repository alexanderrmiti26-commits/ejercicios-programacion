# Problema 1: FizzBuzz
# Del 1 al n: multiplos de 3 -> Fizz, de 5 -> Buzz, de ambos -> FizzBuzz.
n = 15
for i in range(1, n + 1):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
