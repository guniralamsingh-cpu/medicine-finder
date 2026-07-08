print("===================================")
print("*********Medicine finder**********")
print("  ****Medicine Availability****  ")
print("===================================")


print("    choice   ")
print("1.Shopkeeper")
print("2.Customer")
choice=int(input("enter your choice: "))

if choice==1:
    while True:
        print("===== SHOPKEEPER PANEL =====")

        print("1. Add Medicine")
        print("2. View Medicines")
        print("3. Back")

        shop_choice = int(input("Enter your choice: "))

        if shop_choice ==1:
         medicine= input("Enter the Name of medicine to Add: ")
         quantity= int(input("enter the number of medicines to add: "))
         print("Medicine added")
         print(quantity)


        elif shop_choice ==2:
            view= input("Enter name of medicine to view/search: ")
            print("**medicine found**")
            print(     view   )

        elif shop_choice ==3:
            break

        else:
            print("Invalid Choice")

elif choice==2:
    while True:

        print("====Customer Panel====")
        print("1. Search medicine")
        print("2. Buy medicine")
        print("3. Back")
        
        customer_choice= int(input("Enter your choice: "))

        if customer_choice==1:
            search=int(input("Enter the name of medicine to search: "))
            detail=int(input("Enter the quantity of medicine you want: "))
            print("searching medicines")
            print("    medicine found    ")
            print(search)
            print(detail)

        elif customer_choice==2:
            buy=int(input("Enter the quantity of medicine you want to buy: "))
            print("Are you sure to buy")
            print("1. yes")
            print("2. no")
            choice_yn= int(input("enter your decision: "))
            if choice_yn==1:
               print("buying medicines")
               print("Added to cart")
               print("Mode of Payment")
               print("1. UPI")
               print("2. Netbanking")
               print("3. Credit Card/Debit Card")

            payment= int(input("Enter mode of payment: "))
            if payment==1 :
                upi=int(input("enter your upi id: "))
                print("searching your upi")
                print("==================")
                print("   enter amout    ")
                print("==================")
                print("proccessing payment")
                print("payment successful")
                print("                    ")
                print("Thankyou for Buying")
                print("                     ")
                print("*****Visit Again*****")
                
            if payment==2:
                print("Enter Netbanking details")
                bank=int(input("enter banking details: "))
                print("searching for details")
                print("connecting with bank account")
                print("==================")
                print("   enter amout    ")
                print("==================")
                print("proccessing payment")
                print("payment successful")
                print("                    ")
                print("Thankyou for Buying")
                print("                     ")
                print("*****Visit Again*****")

            if payment==3:
                print("   enter card number   ")
                card=int(input("Enter card number: "))
                print("   enter MM/YY  ")
                expiry=int(input("  enter MM/YY of card: "))
                print("enter cvv no.")
                cvv=int(input("   enter your cvv no.: "))
                print("==================")
                print("   enter amout    ")
                print("==================")
                print("proccessing payment")
                print("payment successful")
                print("                    ")
                print("Thankyou for Buying")
                print("                     ")
                print("*****Visit Again*****")

            if choice_yn==2:
                      print("buying cancelled")
                      print("retry to buy")
          
        elif customer_choice==3:
            break

        else:
            print("invalid choice")








