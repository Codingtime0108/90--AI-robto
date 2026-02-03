name = input("What is your name?")

while True:
    mood = input("Hello, I am an AI BOT, how are you today?").lower()

    if mood == 'good':
        print("Thats great!")
    else:
        print("Aww, hope you feel better soon")
    
    weather = int(input("What is the minimum temperature today?"))

    if weather > 20:
         print("Thats good and sunny!")
    else:
        print("Oh, better wear a jacket while going out")
    
    further = input("Do you want to continue chatting")

    if further == 'yes!':
         print("Sure, what is your favourite color?")
    else:
        print("It was nice talking to you", name, "goodbye")
        break