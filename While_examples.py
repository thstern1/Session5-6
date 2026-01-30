
                                        #Iteration  #Examples using WHILE

num = 0
while num < 10:
    print(num)
    num = num + 1  #same as:  num += 1

#Little Game
#We start wil 1M and we spend betwee 1 and 10'000$. We will use a Random that chooses randomly how much we spend



from random import randint #We use this to be able to randomize
money = 1000000
it = 0
while money > 0:
    spend = randint(1, 10000) #you only type randint(1, 100000) it will write automatically the a and b
    it = it + 1
    print(f"Iteration {it}: I am spending {spend}")
    money = money - spend


#Infinite Loop with escape clause
money = 100
it = 0
while True:
    # escape from while
    if money < 0:
        break #get out of the while
    it = it + 1
    spend = randint(-1, 1)
    print(f"Iteration {it}: I am spending {spend}")
    money = money - spend


