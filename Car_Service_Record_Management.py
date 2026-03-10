while True:
    car = input("Enter Car Number: ")
    service = input("Service Status (Done/Pending): ")
    
    
    print("Car Number:", car)
    print("Service Status:", service)

    choice = input("Add another record? (yes/no): ")
    
    if choice == "no":
        break