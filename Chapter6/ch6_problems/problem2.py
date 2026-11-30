marks1 = float(input("Enter marks English: "))
marks2 = float(input("Enter marks Maths: "))
marks3 = float(input("Enter marks Science: "))

# Check for total percentage

total_percentage = (100)*(marks1+marks2+marks3)/300

if(total_percentage>=35 and marks1>=33 and marks2>=33 and marks3>=33):
    print("You are pass", total_percentage)

else:
    print("You are fail", total_percentage)