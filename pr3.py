#Electric bill calculator




units = int(input("Enter the units consumed"))

if units <= 100 and units >= 0:
    bill = units * 5

elif units <= 200 and units >= 101:
    bill = units * 7

elif units <=300 and units >= 201:
    bill = units * 10 

else :
    bill = units * 15

print ("Total bill = ",bill)
