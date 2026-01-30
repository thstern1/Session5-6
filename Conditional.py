
                                               #Conditional

# 1) First type : Simple If. To check if a number is ODD
# 2) Second type : IF and ELSE
#if it's not an ODD number than it's and Even Number
try:
    num = input("Give me a number please : ")
    num = int(num)
    #Check if number is odd
    if num % 2 == 1:
        print("odd number:", num)
    else:
        print("even number:", num)
except ValueError:
    print("that is not a number")



# 3) Third Option, COMPLEX IF
#elif = else if,
a = 10
b = 20
if a > b :
    print(a, "is greater than b")
elif a == b: #means else if
    print(a, "is equal to b")
else:
    print(a, "is less than", b)


money = 2*10**6 #2 millions
if money > 1000000000:
    print("billionaire")
elif money > 1000000:
    print("multi millionaire")
elif money > 800000:
    print("almost but not quite millionaire")
elif money > 100000:
    print("Six figure club")
elif money > 10000:
    print("technically not poor")
else:
    print("sorry, but you are poor")
