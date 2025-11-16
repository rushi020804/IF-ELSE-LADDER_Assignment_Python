#Temperature Condition

temp = int(input("Enter the temperature"))

if temp < 0 :
    print("Freezing Cold")

elif temp >= 0 and temp <= 10:
    print("Very Cold")

elif temp >= 11 and temp <= 20 :
    print("Cold")

elif temp >= 21 and temp <= 30:
    print ("Warm")

elif temp >= 31 and temp <= 40 :
    print ("Hot")

else :
    print ("Extreme Heat")

