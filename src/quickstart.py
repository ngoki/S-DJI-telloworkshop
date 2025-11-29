from djitellopy import Tello

print("Import successfull!")

print(Tello)

tello = Tello()

tello.connect()


tello.takeoff()


# get height after takeoff and make var current_height
current_height = tello.get_height()

# print the current height
print (current_height)


# Bring to 2m total height (Takeoff ~80cm + 120cm = 200cm)
# tello.move_up(45)

# 2. Fly 1m forward
# tello.move_forward(100)



tello.land()