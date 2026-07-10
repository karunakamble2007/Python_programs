while True:
    print("\n===== Even or Odd Checker =====")
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        print(num, "is an Even Number")
    else:
        print(num, "is an Odd Number")

    again = input("Do you want to check again? y/n: ")
    if again.lower() != 'y':
        print("Thank you!")
        break
