print(f"Rate these questions from 1 - 10: ")

loan_size = int(input("How large is the loan? "))
credits_score = int(input("How good is your credit score? "))
income = int(input("How high is your income? "))
down_payment = int(input("How high is your down payment? "))

if loan_size >= 5:
    if credits_score >=7 or income >=7:
        print("Yes, you are eligible for a loan!")
    elif down_payment >=5:
        print("Yes, you are eligible for a loan!")
    else:
        print("Sorry, you can't apply for a loan right now")
if loan_size <= 4:
        print("The loan amount is too small")


