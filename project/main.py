import random

'''
1 - snake 
-1 - water
0 - gun
'''

computer = random.choice([1, -1, 0]);

user = input("Enter your choice : ")
youDic = {'snake': 1, 'water': -1, 'gun': 0}
reserveDic = {1: 'snake', -1: 'water', 0: 'gun'}
younum  = youDic[user];     

print(f"youy choose {reserveDic[younum]} \ncomputer choose {reserveDic[computer]}")

if(computer == younum):
    print("Tie");

else:
    if (computer == -1 and younum == 1):
        print("You Win");
    elif (computer == -1 and younum == 0):
        print("You Lose");
    elif(computer ==1 and younum == -1):
        print("You Lose");
    elif(computer ==1 and younum == 0):
        print("You Win");   
    elif(computer ==0 and younum == -1):
        print("You Win");
    elif(computer ==0 and younum == 1):
        print("You Lose");

    else:
        print("something went wrong")


