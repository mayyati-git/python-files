import time

timer = int(input("Insert timer in seconds: "))
for i in range(timer, 0, -1): #countdown

    #clock style display
    seconds = i % 60 # % gives remainder and ensures sec doesn't exceed 60
    minutes = int(i / 60) % 60  # same logic. i/60 is to convert to min
    hours = int(i / 3600)  # add % 24 if we're counting days, hours, mins etc
    print(f"{hours:02}:{minutes:02}:{seconds:02}")  # 2 for num of digits and 0 for padding in front


    #print(i)  #og code for only seconds
    time.sleep(1)

print("Time's UP!")