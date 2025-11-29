from djitellopy import Tello
import time
def run
_
mission(tello, stop_
event):
"""
Executes the programmed route.
:param tello: Instance of TelloInterface
:param stop_
event: Threading Event to abort the mission on emergency
"""
def wait
_
check(seconds):
"""Helper function for pauses that checks if an abort is triggered.
"""
for
_
in range(seconds * 10): # Check every 0.1 seconds
if stop_
event.is
_
set():
raise InterruptedError("Mission Aborted")
time.sleep(0.1)
try:
# Configuration
tello.set
_
speed
_
cm
_
s(50) # 0.5 m/s
# 1. Start: Ascend to 2m height
# Tello takes off to approx 80-100cm by default. We need to ascend another 100-120cm.
print("LIFT OFF! WE HAVE LIFT OFF!")
tello.takeoff()
wait
_
check(3)
# Bring to 2m total height (Takeoff ~80cm + 120cm = 200cm)
tello.up(120)
wait
_
check(3)
# 2. Fly 2m forward
tello.forward(200)
wait
_
check(3)
# 3. Rotate around Z axis 360°
, Duration 5 sec
# Note: Using the strict interface command 'rotate'
.
tello.rotate("cw"
, 360)
wait
_
check(3)
# 4. Fly 1m forward
tello.forward(100)
wait
_
check(3)
# 5. Rotate -90° (left = ccw)
tello.rotate("ccw"
, 90)
wait
_
check(3)
# 6. Fly 1m forward
tello.forward(100)
wait
_
check(3)
# 7. Rotate -90° left
tello.rotate("ccw"
, 90)
wait
_
check(3)
# 8. Fly 3m forward (Area was 3x6m, 3m fits)
tello.forward(300)
wait
_
check(3)
# 9. Rotate -90° left
tello.rotate("ccw"
, 90)
wait
_
check(3)
# 10. Fly 1m forward
tello.forward(100)
wait
_
check(3)
# 11. Landing
print("Initiating Landing Sequence...
")
tello.land()
# 12. End of Program
print("THE EAGLE HAS LANDED!")
except InterruptedError:
print("Mission thread stopped immediately.
")
except Exception as e:
print(f"Error in mission: {e}")