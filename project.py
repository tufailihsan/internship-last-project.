import random
exit =False
user_points=0
computer_points=0
 
while exit==False:
    options=["rock","paper","scissors"]
    user_input=input("choose rock, paper, scissors or exit:")
    computer_input=random.choice(options)

    if user_input=="exit":
        print("game over")
        print("your total score "+str(user_points) +" and the computer total score "+str(computer_points))
        if user_points>computer_points:
            print("you win")
        elif user_points<computer_points:
            print("computer win")
        else:
            print("game tie")
        exit=True

    if user_input=="rock":
        if computer_input=="rock":
            print("your input is rock ")
            print("coputer input is rock ")
            print("it is a tie")

        elif computer_input=="paper":
            print("your input is rock ")
            print("computer input is paper")
            print("computer win")
            computer_points+=1

        elif computer_input=="scissor":
            print("your input is rock ")
            print("computer input is scissor")     
            print("you win")
            user_points+=1

    elif user_input=="paper":
        if computer_input=="rock":
            print("your input is paper ")
            print("computer input is rock ")
            print("you win")
            user_points+=1

        elif computer_input=="paper":
            print("your input is paper ")
            print("computer input is paper")
            print("it is tie")
            

        elif computer_input=="scissor":
            print("your input is papaer ")
            print("computer input is scissor")     
            print("computer win")
            computer_points+=1

    elif user_input=="scissor":
        if computer_input=="rock":
            print("your input is scissor ")
            print("coputer input is rock ")
            print("computer win")
            computer_points+=1

        elif computer_input=="paper":
            print("your input is scissor")
            print("computer input is paper")
            print("you win")
            user_points+=1

        elif computer_input=="scissor":
            print("your input is scissor ")
            print("computer input is scissor")     
            print("it is tie")
            
    elif user_input !="rock" or user_input !="paper" or user_input !="scissor" or user_input !="exit":
        print("invalid input")






