import random
import time

opreator = ["+", "-", "*"]
operand1 = 2
operand2 = 15
total_problems = 10


def problem():
    left = random.randint(operand1, operand2)
    right = random.randint(operand1, operand2)
    OPREATOR = random.choice(opreator)
    expr = str(left) + " " + OPREATOR + " " + str(right)

    answer = eval(expr)
    return expr, answer


input("Press ENTER to start!")
print("----------------")


start_time = time.time()
for i in range(total_problems):
    expr, answer = problem()
    while True:
        ans = input("Problem " + str(i + 1)+": " + expr + " = ")
        if ans == str(answer):
            print("Correct")
            break
        else:
            print("Wrong!")


end_time = time.time()

total_time = round(end_time - start_time)

print("Nice Work! You completed it in " + str(total_time) + " seconds!")

print("----------------")
