from DriveController import Direction, DriveController
from time import sleep

if __name__ == "__main__":
    dc = DriveController(26, 14)
    
    try:
        dc.drive(3, Direction.RIGHT)
        sleep(1)
        dc.drive(3, Direction.LEFT)
        sleep(1)
        
    finally:
        dc.park()