while True:
    num1 = int(input("Add the first number: "))
    num2 = int(input("Add the second number: "))
    print(num1+num2)

    repeat = input("If you want to stop write yes or YES or Yes: ")
    if repeat == "yes" or repeat == "YES" or repeat == "Yes":
        print("stop")
        break;