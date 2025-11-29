import time
from djitellopy import Tello

print("Import successfull!")

print(Tello)

tello = Tello()

tello.connect()

time.sleep(1)

print("Taking of in...")
for i in range(10,0,-1):
    print(i)
    time.sleep(1)

tello.takeoff()


# get height after takeoff and make var current_height
# current_height = tello.get_height()

# print the current height
# print (current_height)


# Bring to 2m total height (Takeoff ~80cm + 120cm = 200cm)
time.sleep(3)


# tello.move_down(20)



# 2. Fly 1m forward
tello.move_forward(260)

time.sleep(3)

tello.move_down(20)

time.sleep(3)

tello.move_forward(45)

tello.move_up(40)

time.sleep(3)

tello.rotate_clockwise (180)

time.sleep(3)

tello.move_forward(200)

time.sleep(3)

tello.move_down(50)

time.sleep(3)

tello.move_forward(105)

time.sleep(3)

#tello.move_up(40)

tello.land()