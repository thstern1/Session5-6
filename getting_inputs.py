
                                    #Prompts
prompt = "What is your name?"
name = input(prompt)
#if name == "Bob":
   # print("FU Bob")
#else:
   # print("nice to meet you,", name)


prompt2 = "How old are you," + name + "? "
age = input(prompt2)
age = int(age)
print("you were born in,", 2025 - age)
