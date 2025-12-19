
# algorithm 
# 1. Boot up Pi receive power from battery 
# 2. Give a few seconds for the system to be ready. 
# 3. start recording - tell camera to start capturing 
# 4. Loop / idle : the script needs to stay alive while recording 
# 5. Stop (Continue)
#!/usr/bin/env python3


import os, time, datetime, signal, subprocess
import picamera

SAVE_FOLDER = "/home/pi/Videos"
running = True

def stop_handler(signum, frame):
    global running
    running = False

def main():
    os.makedirs(SAVE_FOLDER, exist_ok=True)
    time.sleep(3)

    ts = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(SAVE_FOLDER, f"flight_{ts}.h264")

    signal.signal(signal.SIGTERM, stop_handler)  # shutdown
    signal.signal(signal.SIGINT, stop_handler)   # Ctrl+C

    with picamera.PiCamera() as camera:
        camera.resolution = (1920, 1080)
        camera.framerate = 30
        camera.led = True

        camera.start_recording(filename)
        try:
            while running:
                camera.wait_recording(1)
        finally:
            try:
                camera.stop_recording()
            except Exception:
                pass
            subprocess.run(["sync"]) 

if __name__ == "__main__":
    main()