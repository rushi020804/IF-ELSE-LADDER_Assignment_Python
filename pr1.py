#Blood Donation Eligibility


age = int(input("Enter your age"))
weight = float(input("Enter your weight"))
hb = float(input("Enter your HB"))

if age >= 18 and age <= 65:
    if weight > 50:
        if hb > 12:
            print ("You are elegible for blood donation")
        else:
            print("Not elegible HB is low")
    else:
        print("Not Eligible weight is very low")
else:
    print("Not eligible age must be in 18 to 65")
    
