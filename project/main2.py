import random
n = random.randint(1, 100)
a = -1
guases = 1
while(a != n):
    a = int(input("Guess the number :"))
    if(a > n ):
        print("Lower number please")
        guases += 1
    elif(a<n):
        print("Higher number please")
        guases += 1    
    

print(f"you have guessed the number {n} correctly in {guases} attempts")
