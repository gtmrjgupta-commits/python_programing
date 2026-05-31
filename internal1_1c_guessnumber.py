import random
secret_number=random.randint(1,100)
guess=0
while guess!=secret_number :
    guess=int(input("Guess the number between 1 to 100 :"))
    if guess > secret_number:
        print("Too high!!")
    elif guess < secret_number:
        print("Too  low !!")
    else:
        print("You got it!!")
