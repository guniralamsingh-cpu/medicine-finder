while True:

    print("\n===================================")
    print("********* Medicine Finder **********")
    print("**** Medicine Availability ****")
    print("===================================")

    print("1. Shopkeeper")
    print("2. Customer")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    # ---------------- SHOPKEEPER ----------------

    if choice == 1:

        while True:

            print("\n===== SHOPKEEPER PANEL =====")
            print("1. Add Medicine")
            print("2. View Medicines")
            print("3. Back")

            shop_choice = int(input("Enter your choice: "))

            if shop_choice == 1:
                print("Add Medicine")

            elif shop_choice == 2:
                print("View Medicines")

            elif shop_choice == 3:
                print("Returning to Main Menu...")
                break

            else:
                print("Invalid Choice!")

    # ---------------- CUSTOMER ----------------

    elif choice == 2:

        while True:

            print("\n===== CUSTOMER PANEL =====")
            print("1. Search Medicine")
            print("2. Buy Medicine")
            print("3. Back")

            customer_choice = int(input("Enter your choice: "))

            if customer_choice == 1:
                print("Searching Medicines...")

            elif customer_choice == 2:
                print("Buying Medicines...")

            elif customer_choice == 3:
                print("Returning to Main Menu...")
                break

            else:
                print("Invalid Choice!")

    # ---------------- EXIT ----------------

    elif choice == 3:
        print("\nThank you for using Medicine Finder!")
        break

    else:
        print("Invalid Choice!")