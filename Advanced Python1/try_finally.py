def main():
    try:
        a = int(input("Enter a number: "))
        print(a)
        return

    except Exception as e: 
        print("Heyyy")
        print(e)
        return
# Code 
    finally:
        print("I am in finally")

main()

# Main goal of finally is to run it self even after return syntax at any cost