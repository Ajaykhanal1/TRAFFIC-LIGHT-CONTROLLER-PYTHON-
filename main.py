state = "RED"

while True:
    print("\n--- Traffic Light Controller ---")
    print("1. RED")
    print("2. GREEN")
    print("3. YELLOW")
    print("4. AUTO MODE")
    print("5. EXIT")

    choice = input("Select option: ")

    if choice == '1':
        state = "RED"
        print("RED Light - STOP")

    elif choice == '2':
        state = "GREEN"
        print("GREEN Light - GO")

    elif choice == '3':
        state = "YELLOW"
        print("YELLOW Light - READY")

    elif choice == '4':
        print("AUTO MODE STARTED")
        for _ in range(1):  # one full cycle
            print("RED Light")
            for i in range(5, 0, -1):
                print(i)

            print("GREEN Light")
            for i in range(5, 0, -1):
                print(i)

            print("YELLOW Light")
            for i in range(3, 0, -1):
                print(i)

    elif choice == '5':
        print("System stopped.")
        break

    else:
        print("Invalid choice!")
