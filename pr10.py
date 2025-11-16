#Triangle Type Checker 






ang1 = int ( input ( "Enter the first angle of triangle "))
ang2 = int ( input ( "Enter the second angle of triange "))
ang3 = int ( input ( "Enter the Third angle of triangle "))

if ang1 + ang2 + ang3 != 180:
    print ("Invalid Triangle ")

else :
    if ang1 <90 and ang2 < 90 and ang3 < 90 :
        print ("Acute angled triangle ")
    elif ang1 > 90 or ang2 > 90 or ang3 > 90 :
        print ( "Obtused angled triangle ")
    else :
        print ("Right angled triangle ")


    
