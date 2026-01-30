#for examples
#lets print the numbers 1 to 10. We have 2 ways to do it :

                    #Using the old technique "While" it's 4 lines
num = 0 #we need to put this to define that we start contining to 10 starting from 0 donc num = 0
        #Otherwise it could of started from negative number
while num < 10:
    print(num)
    num = num + 1  #same as:  num += 1. It's the increase of the count for every step



                    #Now we will do it using "FOR" it's only 2 lines
for i in range(-10,10,2): #initial, end, step.
    # So this means that we start from -10 and we add 2 everytime until we arrive to 10. (so, -10, -8, -6 etc until +10)
    print(i)

# print multiplication table
for i in range(1,11):
    for j in range(1,11):
        print(f"{i} x {j} = {i * j}")
    print()


# print multiplication table
for i in range(1, 11):
    for j in range(i, 11):
        print(f"{i} x {j} = {i * j}")
    print()
