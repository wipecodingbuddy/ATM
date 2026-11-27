print("welcome to abc bank ")
balnce = 10000
pin = 1234
while True:
    attempts = 0
    while(attempts<3):
        userpin = int(input("enter the pin : "))
        if(userpin == pin):
            print("CORRECT PIN ")
            break
        else:
            attempts = attempts + 1
            print("wrong pin , attempts left = ",3 - attempts)
    
    if(userpin!= pin and attempts==3):
        print("your ac has been blocked ")
        break
        
        
    print("press 1 to know your account balance")
    print("press 2 to add money to your balance")
    print("press 3 to withdraw money from your balance")
    print("press 4 to change your pin")
    
    press = int(input("enter what you want to do : "))
    
    if(press == 1):
        print("balance = ",balnce)
        
    elif(press==2):
        money = int(input("enter the amount you want to add : "))
        balnce = balnce + money
        print("balnce after adding money is : ",balnce)
        
    elif (press == 3):
        withdraw = int(input("entyer the amount to withdraw ; "))
        if(withdraw<(balnce-1000)):
            balnce = balnce-withdraw
            print("balance after withdrawl is : ",balnce)
            
        else:
            print("min 1000")
            
    elif(press == 4):
        chances = 0 
        
        while(chances<3):
            oldpin = int(input("enter the old pin : "))
            
            if(oldpin == pin):
                 newpin = int(input("enter the new pin : "))
                 pin = newpin
                 print("your pin has been changed")
                 break
                  
            else:
                chances = chances + 1
                print("you have entered a wrong pin, chances left = ",3-chances)
                    
                    
    
        if(oldpin!=pin and chances==3):
            print("you cant change the pin")
                
    else:
        print("invaliod operation")
        
    choice = input("do you want to continue : (yes or no)")
    if(choice.lower()=="no"):
        print("thanks for banking with us ")
        break