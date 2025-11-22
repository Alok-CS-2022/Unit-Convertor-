while True: 
    Unit = input("Enter 1 for KM->Miles , 2 for Miles->KM: ")
    if Unit != "1" and Unit != "2":
        print("You wrote something other than 1 or 2. Please try again.")
        continue  # go back to the start of the loop
 
    distance = float(input("Enter the distance : "))
    
    # Conversion logic
    if Unit == "1":
        converted  = distance*0.621371
        print(f"The converted distance is {converted} Miles")
    elif Unit == "2":
        converted = distance*1.60934
        print(f"The converted distance is {converted} KM")
 
    while True:
        status = input("If you want to continue press 1 else press 0 for exit: ")
        if status == "1":
            break  # This breaks the INNER loop and goes back to the OUTER one
        elif status == "0":
            print("Program ends")
            exit() # This is okay here, but 'break' would need two breaks.
        else:
            print("Invalid number entered")
    # When the inner loop breaks, it comes here and the outer loop continues.
        
        