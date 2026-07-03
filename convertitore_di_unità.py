print("Welcome to your first converter. Here you cam convert unit of measurement, like lenght ones Km → Miles, or value ones EUR → USD")
hello_message='''
Right away you can select the converter that you want to use:

-To convert Km a miles, select 1;
-To convert EUR → USD, select 2;
-To convert Kg → Lb, select 3;
-To convert mass → weight force, select 4;
-To convert mt → ft, select 5;
-To convert liters → gallons, select 6;
-To go out the converter, select ESC
'''
while True:
    print (hello_message)
    action= input("Insert the number corrispondent to the unit that you want to convert: ")
    if action == "1":
        print("You choice to convert km to miles")
        km=float(input("Insert the km to convert: "))
        miglia= km * 0.621371
        print(f"{km} km equals to {miglia} miles")
    
    elif action == "2":
        print("You choice to convert euros to dollars")
        tasso= 1.08
        EUR=float(input("Insert the euros to convert: "))
        USD= EUR * tasso
        print(f"{EUR} euros equals to {USD} dollars")

    elif action == "3":
        print("You choice to convert kg to lb")
        Kg= float(input("Insert the kg's to convert: "))
        Lb= Kg * 2.20462
        print(f"{Kg} kg equals to {Lb:.2f} lbs")

    elif action == "4":
        print("You choice to convert mass to weight force")
        massa=float(input("Insert the mass in kg to convert: "))
        Forza_peso= massa * 9.81
        print(f"{massa} kg equals to {Forza_peso:.2f}N")
    
    elif action == "5":
        print("You choice to convert liters to gallons")
        metri=float(input("Insert the liters to convert: "))
        piedi= metri * 3.28084
        print(f"{metri} meters equals to {piedi:2f} feets")

    elif action == "6":
        print("You choice to convert liters to gallons")
        litri=float(input("Insert the liters to convert: "))
        galloni= litri * 0.264172
        print(f"{litri} liters equals to {galloni:.2f} gallons")
    
    elif action == "ESC":
        print("The converter will close!")
        break