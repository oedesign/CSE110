payment = float(input("What is the payment amount? "))

while payment < 0: #As long as ..
    print("Sorry, the number cannot be nagative ")

    payment = float(input("What is the payment amount? "))

print(f"The amount is {payment:.2f}")

# payment = -1

# while payment < 0:
#    payment = int(input("What is the amount? "))

# print("Finish the loop")
