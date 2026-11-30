with (
    open("file1.txt", "w") as f1, 
    open("file2.txt", "w") as f2 
    ):

    n : str = "Hello"
    f : str = "Hi"
    f1.write(n)
    f2.write(f)

