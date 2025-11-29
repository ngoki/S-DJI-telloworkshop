Here is a comprehensive draft for the README.md file. It is designed to be clear for users while fulfilling the technical documentation requirements of the project.
🚁 Tello Drone Automation & Control
Interface
Project Overview
This project implements a high-level Drone Control Interface for the DJI Tello, designed to
abstract complex SDK commands into a clean, reusable wrapper.

The application allows for:

1.Automated Mission Execution: A pre-programmed flight path including takeoff, specific maneuvers, and landing.

2.Manual RC Control: Real-time piloting using keyboard inputs via Pygame.

3. Safety First: Immediate emergency stop functionality and threaded mission execution.

This project was built following the "Drone Control Interface" specifications

📋 Features
● Wrapper Pattern: Implements the TelloInterface class to simplify commands (e.g.,
connect, takeoff, flip)2222222222222222

● Threaded Automation: Runs automated flight missions in a separate thread, ensuring
the main control loop (and emergency stop) remains responsive at all times.

● Hybrid Control: Seamless switching between "Auto Mode" and "Manual Mode"3

●Telemetry: Displays battery status and connection feedback on startup4

🛠️ Requirements
Hardware
● Drone: DJI Tello (Ryze Tech).
● Computer: Laptop with WiFi capability (MacOS/Windows/Linux).
● Space: A clear area of at least 3m x 6m with good lighting and textured ground (for the optical flow sensor).

Software
● Python 3.x
● Dependencies:
○ djitellopy==2.5.0
○ pygame
○ opencv-python

🚀 Installation & Setup
1. Clone the Repository
Bash
git clone <repository-url>
cd Tello
_
Project
_
Phase1
2. Set up Virtual Environment (Recommended)
Bash
# MacOS/Linux
python3 -m venv venv
source venv/bin/activate
# Windows
python -m venv venv
.\venv\Scripts\activate
3. Install Dependencies
Bash
pip install -r requirements.txt

🎮 Usage Guide

1. Connecting

1.Turn on the Tello drone (wait for the LED to blink yellow).

2. Connect your computer's WiFi to the Tello network (e.g., TELLO-XXXXXX).

3.Run the controller:
Bash
python src/main.py


2. Controls (Pygame Window)

Ensure the Pygame window is active/focused to send commands.
Key Function Description
SPACE Start Mission Initiates the automated
12-step flight plan.
ESC EMERGENCY STOP Immediate motor cutoff.
Use only in emergencies55
.
M Toggle Mode Switch between
Auto-Mission ready and
Manual Pilot.

3. Manual Flight (When 'M' Mode is Active)

Movement Key
Forward / Backward Arrow UP / Arrow DOWN
Left / Right Arrow LEFT / Arrow RIGHT
Up / Down W / S
Rotate (Yaw) A / D
📂 Project Structure
Plaintext
Tello
_


Project


_
S-DJI-telloworkshop/
├── src/
│ ├── main.py # Main controller, Event Loop & Threading
│ ├── tello
_
interface.py # The "Wrapper" class adhering to PDF specs
│ └── flight
_
mission.py # The logic for the automated route
├── requirements.txt # Python dependencies
└── README.md # Project documentation
The Interface (tello
_
interface.py)
This file adheres strictly to the project target PDF. It exposes functions like up(x), forward(x),
and rotate(direction, degrees) using strict units (cm) and return types666666666
.
⚠️ Troubleshooting & Safety
●
⚠️ EMERGENCY STOP: Pressing ESC kills power instantly. The drone will fall. Use land()
(via script completion) for normal stops7777
.
●
Drift: The Tello is light. Drafts or low light will cause it to drift. Ensure the 3x6m area is
fully clear.
●
Video Stream: If video lag occurs, ensure no other heavy network tasks are running.
●
Docker Users (Mac/Windows): Due to network virtualization issues with UDP
broadcasts, it is highly recommended to run this script natively in a local venv rather
than inside a Docker container.

📝 License
This project is for educational purposes as part of the Drone Programming Workshop.