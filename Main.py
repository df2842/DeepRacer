from DriveController import DriveController
from time import sleep

if __name__ == "__main__":
    dc = DriveController(26, 14)
    
    try:
        dc.drive(50, 30)
        sleep(1)
        dc.drive(20, -30)
        sleep(1)
        
    finally:
        dc.park()