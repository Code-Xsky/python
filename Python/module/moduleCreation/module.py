# Write a program to create billing system at supermarket

def billingSystem():
    while True:
        num1 = int(input("Enter The Product Price: "))
        num2 = int(input("Enter The Quantity: "))
        print("Total Price: ",num1*num2)
        repeat = input("Do you want to repeat yes or no ")
        if repeat == "no" or repeat == "No":
            break;
    

