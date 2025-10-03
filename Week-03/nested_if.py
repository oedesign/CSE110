temperature = int(input("What's the weather temperature today? "))

if temperature < -15:
    print("It is cold dont go!")
elif temperature < 3:
    weather = input("What is the weather like snow, raining or sunny? ")

    weather_s = weather.lower()

    if weather_s == "snow":
        print("It snowing, take a jacket with you")
    elif weather_s == "raining" or weather_s == "rain":
        print("Its raining, take an umbrella with you")
    elif weather_s == "sunny":
        print("its sunny, you can play outside")
    else:
        print("Your response is not optional")

        

else: 
    print("Its not cold go!")
