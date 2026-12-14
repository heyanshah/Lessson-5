a=int(input("Enter your age to ckeck if you are eligible to vote:"))
if a>=18 and a<=110:
    print("You can vote☺️")
elif a>110:
    print("You are to old👴🏻!!")
elif a<18 and a>0:
    print("You cannot vote😞🙁😔😠")
else:
    print("Invalid age.")