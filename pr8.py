#Number Catagory Analyzer




num = int(input("Enter the number "))

if num == 0 :
    print ("Number is Zero")

elif num > 0 :
    if num % 2 == 0 :
        print("Number is Positive Even Number ")

    else :
        print("Number is Positive Odd Number ")

else :
    if num % 2 == 0 :
        print("Number is Negative Even Number ")

    else:
        print("Nuber is Negative odd number ")
