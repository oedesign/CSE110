question = input("You are walking through a dark forest and find two items: a MATCH and a FLASHLIGHT. Which one do you want to pick up? ")

option1 = "match"
option2 = "flashlight"

option1s = "run"
option2s = "hide"

# must_be_a_mactch = option1.lower() == "match"

question_s = question.lower() 


if question_s =="match":
    print("You pick up the match and strike it, and for an instant, the forest around you is illuminated. You see a large grizzly bear, and then the match burns out. ")
    input("Do you want to RUN, or HIDE behind a" \
    " tree? ")
    if option1s.lower() == "run":
        print("You ran away ..... ")
elif question_s == "flashlight":
    print("You pick up the flashlight and turn it on. You see the pathway lit up in front of you, but you thought you also heard something off to the side. Do you want to FOLLOW the path or LOOK in the trees for the thing that made the noise?")
    input("Do you want to RUN, or HIDE behind a tree? ")
    if option2s.lower() == "hide":
        print("You hid in a tree ..... ")
else:
    print("Your response isn't optional")