import pygame
import threading
import time
from tello
_
interface import TelloInterface
import flight
_
mission
# Pygame Setup for Keyboard Input
pygame.init()
win = pygame.display.set
_
mode((400, 400))
pygame.display.set
_
caption("Tello Mission Control")
def main():
tello = TelloInterface()
tello.connect()
mission
_
thread = None
stop_
mission
_
event = threading.Event()
manual
_
mode = False
running = True
print("\n--- CONTROLS ---
")
print("[SPACE]: Start Auto-Mission")
print("[M]: Toggle Manual Mode")
print("[ESC]: EMERGENCY STOP (Cut Motors)")
print("Manual: Arrow Keys (WSAD logic) + U/J for Up/Down, K/L for Rotate")
while running:
# Reset RC Inputs
lr, fb, ud, yaw = 0, 0, 0, 0
# Event Handling
for event in pygame.event.get():
if event.type == pygame.QUIT:
running = False
if event.type == pygame.KEYDOWN:
# --- EMERGENCY STOP ---
if event.key == pygame.K
_
ESCAPE:
print("!!! EMERGENCY STOP KEY PRESSED !!!")
stop_
mission
_
event.set() # Logically stops the thread
tello.emergency_
stop() # Sends immediate kill command
running = False # End program
# --- AUTO MISSION START ---
elif event.key == pygame.K
_
SPACE:
if not manual
_
mode and (mission
_
thread is None or not mission
_
thread.is
_
alive()):
print("Starting Auto-Mission...
")
stop_
mission
_
event.clear()
mission
_
thread = threading.Thread(target=flight
_
mission.run
_
mission,
args=(tello, stop_
mission
_
event))
mission
_
thread.start()
# --- TOGGLE MANUAL MODE ---
elif event.key == pygame.K
_
m:
manual
_
mode = not manual
_
mode
if manual
_
mode:
print("Switched to MANUAL MODE")
# Abort mission if running
stop_
mission
_
event.set()
else:
print("Switched to AUTO READY MODE")
# --- MANUAL CONTROL LOOP ---
if manual
_
mode:
keys = pygame.key.get
_pressed()
if keys[pygame.K
_
LEFT]: lr = -50
if keys[pygame.K
_
RIGHT]: lr = 50
if keys[pygame.K
_
UP]: fb = 50
if keys[pygame.K
_
DOWN]: fb = -50
if keys[pygame.K
_
w]: ud = 50
if keys[pygame.K
_
s]: ud = -50
if keys[pygame.K
_
a]: yaw = -50
if keys[pygame.K
_
d]: yaw = 50
tello.send
_
rc
_
control(lr, fb, ud, yaw)
# Video Stream (optional, if needed)
# frame = tello.get
_
frame
_
read().frame
# cv2.imshow("Tello"
, frame)
# cv2.waitKey(1)
pygame.display.update()
time.sleep(0.05) # Loop tick
tello.end()
pygame.quit()
if
__
name
__
==
"
__
main
__
":
main()