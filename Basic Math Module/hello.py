num = int(input("Enter a number: "))


class math_expression:
    def even_func(num):
        if num % 2 == 0:
            print(f"The number is an even number, {num} / 2 = {int(num / 2)}")
        elif num % 2 != 0:
            print("The number isn't an even number")

    def post_expression(num):
        if (num % 2 == 0) or (num % 2 != 0) is True:
            if num > 0:
                print("Positive+")
            elif num < 0:
                print("Negetive-")
            else:
                print("Zero")


math_expression.even_func(num)
math_expression.post_expression(num)

print(__name__)
