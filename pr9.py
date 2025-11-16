#Shopping Discount Syatem 



amount = int(input("Enter the purchase amount :"))


if amount <  1000 :
    print ("No discount ")

elif amount >= 1000 and amount <= 4999:
    discount = amount * 0.05

elif amount >= 5000 and amount <= 9999:
    discount = amount * 0.1

elif amount >= 10000 and amount <= 19999:
    discount = amount * 0.2

else :
    discount = amount * 0.3


print ("Congrulation You Got The Discount of :",float(discount))

