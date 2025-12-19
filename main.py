
balance= 10000
atm_active=True
daily_withdrawal= 20000
amt_spent=0
while atm_active:
    choice = input("1. Balance, 2. Deposit, 3. Withdraw, 4. Exit: ")
    
    if choice=="1":
        print("The current balance is = {}" .format(balance))
    
    elif choice=="2":
        deposit_money= input("\n Enter amount to be deposited: ")
        if(deposit_money.isdigit()):
            deposit_amt= int(deposit_money)
            balance+= deposit_amt
            print("{} has been successfully deposited and the new balance is {}".format(deposit_amt,balance))
        else:
            print("Invalid input enter positive whole number values ") 
            
    elif choice=="3":
        withdrawing_amt= input("\n Enter amount to withdraw: ")
        if(withdrawing_amt.isdigit()):
            withdrawing_money= int(withdrawing_amt)
            
            if withdrawing_money==0:
                print("Withdrawal money must be greater than zero ")
            elif (amt_spent+ withdrawing_money) > daily_withdrawal:
                remaining_amt= daily_withdrawal-amt_spent
                print("Limit exceeded , remaining balance is {}".format(remaining_amt))
            elif(withdrawing_money>balance):
                print("Insufficient funds")
            else:
                balance -= withdrawing_money
                amt_spent+= withdrawing_money
                print("{} successfully withdrawn and remaining balance is {}".format(withdrawing_amt,balance))
        else:
            print("Invalid input enter positive whole number")
            
    elif choice=="4":
        print("Thank You for banking with us!")
        atm_active=False
    
    else:
        print("Invalid choice")
            
            
            
        
        
