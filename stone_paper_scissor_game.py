"""
Stone = 0
paper = 1
scissor = -1 

"""
import random

computer = random.choice([0,1,-1])
user = input("your choice :")
dic1 = {"s":0,"p":1,"sc":-1}
reverse_dict = {0:"Stone",1:"Paper",-1:"Scissor"}
dic2 = dic1[user]


print(f"\nyou chose {reverse_dict[dic2]}\ncomputer chose {reverse_dict[computer]}")

if(computer == dic2):
    print("draw!!")
else:
    if(computer==0 and dic2 == 1):
        print("you win!!")
    elif(computer==0 and dic2 == -1):
        print("you lose!!")
    elif(computer == 1 and dic2 == 0):
        print("you lose!!")
    elif(computer == 1 and dic2 == -1):
        print("you win!!")
    elif(computer == -1 and dic2 == 0):
        print("you win!!")
    elif(computer == -1 and dic2 == 1):
        print("you lose!!")
    else:
        print("something wrong!!")




