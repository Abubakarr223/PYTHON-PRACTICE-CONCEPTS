a = 43

def func():
    global a # ‘global’ keyword is used to modify the
        # variable outside of the current scope.
    a = 32
    print(a)

func()
print(a)
