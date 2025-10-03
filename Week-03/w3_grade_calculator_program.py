grade = int(input("Enter your grade to check if you pass or fail the course: "))

if grade >= 90:
    print("Hooray! You paased the course with grade A! ")
elif grade >= 80:
    print("Hooray! You paased the course with grade B! ")
elif grade >= 70:
    print("Hooray! You paased the course with grade C! ")
else:
   print("Your grade is below 70, so you failed the course ")