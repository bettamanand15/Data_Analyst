command = ""
started = False
""" stopped = False """

while True:
    command = input("> ").lower()
    if command == "start":
        if started:
            print("Car is already Started!")
        else:
            started = True
            print("Car is Started...")
    elif command == "stop":
        if not started:
            print("Car is already Stopped!")
        else:
            started = False
            print("Car stopped!")
    elif command == "help":
        print("""
start - to star the car
stop - to stop the car
quit - to exit the car
""")
    elif command == "quit":
        break
    else:
        print("Don't understand enter the correct input.....! ")
