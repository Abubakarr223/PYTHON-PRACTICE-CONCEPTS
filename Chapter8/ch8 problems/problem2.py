
def temp_f_to_c(f):
    return 5*(f-32)/9

f = int(input("Enter tempreture in fheranite: "))
c = temp_f_to_c(f)
print(f"{round(c, 2)}°C")