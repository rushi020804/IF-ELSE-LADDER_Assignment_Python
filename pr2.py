#Student Grade Evaluator


marks = int (input("Enter the marks :"))

if marks >= 90 and marks <= 100:
    print("Gread A+")
elif marks >= 80 and marks <= 89 :
    print("Gread A")
elif marks >= 70 and marks <= 79:
    print ("Gread B")
elif marks >=60 and marks <= 69 :
    print("Gread C")
elif marks >= 50 and marks <= 59:
    print ( "Gread D")

else :
    print ("You failed in exam try next time ")

