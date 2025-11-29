import time
from djitellopy import Tello

class TelloInterface:
"""
Wrapper Class based on 'Phase 1
_
Project Target.pdf'
.
Serves as an adapter between the project specification and the djitellopy API.
"""
def
__
init
__(self):
self.drone = Tello()
# --- 1. Connection and State Management [cite: 7] ---
def connect(self):
"""
Initializes the connection to the drone[cite: 10].
"""
print("Connecting to Tello...
")
self.drone.connect()
print(f"Battery: {self.drone.get
_
battery()}%")
time.sleep(1)
def is
_
flying(self):
"""
A simple way to check if the drone is currently in the air[cite: 14].
Returns: A Boolean (true if flying, false if not)[cite: 15].
"""
return self.drone.is
_
flying
def end(self):
"""
Properly closes the connection to the drone[cite: 17].
"""
self.drone.end()
# --- 2. Video Stream Control [cite: 20] ---
def streamon(self):
"""Turns the drone's camera on and begins sending video data[cite: 23].
"""
self.drone.streamon()
def streamoff(self):
"""Turns the camera feed off[cite: 26].
"""
self.drone.streamoff()
def get
_
frame
_
read(self):
"""
Provides access to the live video feed for processing[cite: 31].
Returns: A Background FrameRead object[cite: 34].
"""
return self.drone.get
_
frame
_
read()
# --- 3. Core Flight Commands [cite: 35] ---
def takeoff(self):
"""Commands the drone to automatically take off and hover[cite: 39].
"""
self.drone.takeoff()
def land(self):
"""Commands the drone to safely land at its current position[cite: 42].
"""
self.drone.land()
def emergency_
stop(self):
"""
A critical safety feature. Immediately cuts power to the motors.
"""
print("!!! EMERGENCY STOP TRIGGERED !!!")
self.drone.emergency()
# --- 4. Real-Time Movement (RC Control) ---
def send
_
rc
_
control(self, left
_
right
_
velocity, for
_
back
_
velocity, up_
down
_
velocity, yaw
_
velocity):
"""
Sends a single, immediate command to control velocity along four axes[cite: 54].
Inputs: Integers between -100 and 100[cite: 57, 58, 59, 60].
"""
self.drone.send
_
rc
_
control(left
_
right
_
velocity, for
_
back
_
velocity, up_
down
_
velocity,
yaw
_
velocity)
# --- 5. Advanced Maneuvers & Settings [cite: 62] ---
def set
_
speed
_
cm
_
s(self, speed):
"""
Sets the drone's travel speed[cite: 64].
Inputs: Integer representing speed in cm/s (10 to 100)[cite: 66].
"""
if 10 <= speed <= 100:
self.drone.set
_
speed(speed)
else:
print("Speed out of range (10-100). Setting to default 50.
")
self.drone.set
_
speed(50)
def flip(self, direction):
"""
Commands the drone to perform an aerial flip[cite: 70].
Inputs: direction String ("forward"
,
"back"
,
"left"
,
"right")[cite: 74].
"""
dir
_
map = {"left": "l"
,
"right": "r"
,
"forward": "f"
,
"back": "b"}
d = dir
_
map.get(direction, direction)
self.drone.flip(d)
# --- 6. Discrete Movement Commands [cite: 76] ---
def hover(self):
"""Sends a command to stop all movement and enter a stable hover state[cite: 80].
"""
self.drone.send
_
rc
_
control(0, 0, 0, 0)
def up(self, x):
"""Commands the drone to ascend a specific distance x (cm)[cite: 86].
"""
self.drone.move
_
up(x)
def down(self, x):
"""Commands the drone to descend a specific distance x (cm)[cite: 90].
"""
self.drone.move
_
down(x)
def left(self, x):
"""Commands the drone to move left a specific distance x (cm)[cite: 93].
"""
self.drone.move
_
left(x)
def right(self, x):
"""Commands the drone to move right a specific distance x (cm)[cite: 97].
"""
self.drone.move
_
right(x)
def forward(self, x):
"""Commands the drone to move forward a specific distance x (cm)[cite: 102].
"""
self.drone.move
_
forward(x)
def back(self, x):
"""Commands the drone to move backward a specific distance x (cm)[cite: 108].
"""
self.drone.move
_
back(x)
def rotate(self, direction, degrees):
"""
Commands the drone to rotate clockwise or counter-clockwise[cite: 111].
Inputs: direction ("cw"
,
"ccw"), degrees (1-360)[cite: 114, 115].
"""
if direction ==
"cw":
self.drone.rotate
_
clockwise(degrees)
elif direction ==
"ccw":
self.drone.rotate
_
counter
_
clockwise(degrees)