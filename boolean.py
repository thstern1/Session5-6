

                                #Using Or and AND


#When we use OR
print("7 or 20 =", 7 or 20)
#look at the first value that will satisfy the condition True. The first one that satisfy is
#7 because it's the first value eventhough 7 and 20 are true values. Remember only 0 is False



#Another example OR
#Here we want to see which calculation is the first one that's NOT FALSE so TRUE
print((7-7) or False or 21/3 or 16)
#The first one that's not False here is (21/3) = 7.0.
#Because (7-7) = 0 which is False



#When we use AND
#We use AND to find the first FALSE that breaks the chain, if there is nothing that's False we get the last number of the Chain
print("7 or 20 =", 7 and 20) #Since nothing is False here we get last number of the chain so 20. Because 7 and 20 are True.
#Remember the only False number is : 0
print(7 and None and 22)


#To understand how to write True or False in different ways
#Not just returns True or False
print(not 7) #So not 7=True so it's False
print(not True) #Contrary of true is False
print(not 0) #0= False so contrary it's True




