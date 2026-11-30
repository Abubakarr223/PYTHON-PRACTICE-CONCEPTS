# #  Operators

# # Sum +
# # Subtract -
# # multiply *
# # divide / # with decimal
# # floor division // # without decimal
# # exponentiation **
# # modulus %
# # = storing in variables
# # == showing equility
# # != not equal
# # < greater
# # > smaller
# # <= greater than equal to
# # >= smaller than equal to
# # divmod(quotent, remainder)

# #   Loops

# count = 0
# num = 1
# while num <= 101:
#     print("Hamza")
#     num += 1
#     print(count)
#     count += 1

#     #   Dictionaris & Modules

# dict_1 = {"Name ": "Abubakar", "age": 19}
# dict_1["city"] = "Pune"

# dict_1["age"] = 23

# updated = {"city": "Pune", "age": 12}
# dict_1.update(updated)

# dict_1.update(age=16, city="Pune")

# dict_1.setdefault("city", "Pune")

# print(dict_1)

# #   Sets & Modules

# my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
# converted_list = set(my_list)
# my_set = {1, 2, 3, 4, 5, 6, 7, 8, 9, 0}
# print(converted_list)
# print(type(my_set))

# #    Functions


# #  Registering our function
# def greet():
#     print("Hello World")


# # Calling/Invoking/Executing
# greet()
# greet()
# greet()


# def operateNumber():
#     result = 2 + 2
#     print(result)


# operateNumber()
# operateNumber()
# operateNumber()
# operateNumber()

# # Parameters


# def add_numbers(x, y):
#     result = x + y
#     print(result)


# add_numbers(1, 5)
# add_numbers(1, 5)
# add_numbers(1, 5)


# def greet_user(username):
#     print(f"Hello {username}, how are you doing?")


# name = input("What's your name?: ")
# greet_user(name)
# greet_user("Hamza")
# greet_user("Bhai")
# greet_user("Developer")


# def greet_person(name, greeting="Hello"):
#     print(f"OH! {greeting} {name}, nice to meet you ~")


# name = input("What's your name? \n")
# # greet_person(name)
# greet_person("Hamza", "Welcome")


# def print_message(message, num_of_excla_mark=4):
#     print(message + " FAA" + "A" * num_of_excla_mark + "!")


# num = int(input("Number: "))
# print_message("Hello", num)
# print_message("Hi there", 10)


# def display_name(name, age, city):
#     print("Name: ", name)
#     print("Age: ", age)
#     print("City: ", city)


# name = input("Enter name: ")
# age = input("Enter age: ")
# city = input("Enter city: ")
# display_name(name, age, city)


# def add_numbers(x, y):
#     result = x + y
#     return result


# x = int(input("Enter the first number: "))
# y = int(input("Enter the second number: "))
# sum_result = add_numbers(x, y)

# print("Sum: ", sum_result)


# def square_and_cube(x):
#     square = x * x
#     cube = x * x * x
#     return 4 * square + 3 * cube


# x = int(input("Enter the number: "))
# product = square_and_cube(x)

# print(product)

# # Default arguments, keyword & keyword arguments

# # Default Arguments


# def greet(name="Abubakar"):
#     return "Hello " + name


# # greetings = greet()  # Takes default argument here
# greetings = greet("Hamza")  # Takes given argument here
# print(greetings)

# # Keyword


# def bio_data(name, age):
#     return f"Name: {name}\nAge: {age}"


# data = bio_data(name="Abubakar", age=20)
# print(data)

# # Keyword Arguments


# def sums(*numbers):
#     total = 0
#     for n in numbers:
#         total += n
#     return total


# print(sums(31, 54, 75, 23))
# print(sums(31, 54, 75, 23))
# print(sums(31, 54, 75, 23))
# print(sums(31, 54, 75, 23))

# #   Nested Functions


# def outer_func(y):
#     # Carries an inner function
#     def inner_func(x):
#         # Carried by the outer function, it is a nested function

#         return x + y

#     x = int(input("Enter the first number: "))
#     result = inner_func(x)
#     return result


# y = int(input("Enter the second number: "))
# result_value = outer_func(y)
# print(f"Result: {result_value}")

# #   Lambda Function

# # Lambda expression
# add = lambda x, y: x + y
# result = add(4, 6)
# print(result)

# #  Function that takes another function is an argument


# def apply_opperation(x, y, operation):
#     return operation(x, y)


# result_addition = apply_opperation(5, 3, lambda a, b: a + b)
# print("Result of addition:", result_addition)
# result_multiplication = apply_opperation(5, 3, lambda a, b: a * b)
# print("Result of multiplication:", result_multiplication)

# #   Scopes

# # Golbal scope

# global_variable = 123  # This is a global variable, it is given on top of a function and it can by accessible outside and inside of a function


# def print_global_variable():
#     print(global_variable)


# print_global_variable()

# # Local scope


# def print_local_variable():
#     local_variable = 423  # this is a local variable of a function which can only be accessible inside of a function
#     return local_variable


# var = print_local_variable()
# print(var)

# boo = "😛"


# def func():
#     # meh = "😨"
#     return boo


# var = func()
# print(var)

# #   Modules

# # Complete module
# # import module_name # Just an example

# # Import as Alias
# # import module_name as alias_name

# # Specific item
# # from module_name import sprcific_item

# # Import specific item as alias
# # from module_name import sprcific_item as alias_name

# # All items
# # from module_name import *

#   Conditonals Statements

num = 9

if num == 10:
    print(f"The number is {num}")
else:
    print("Wrong🙄")
