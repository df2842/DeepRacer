from enum import Enum
from gpiozero import Servo
from time import sleep
import threading

class Direction(Enum):
    STRAIGHT = 0
    LEFT = 0.3
    RIGHT = -0.3

class DriveController:  
    def __init__(self, driveMotorGPIO, steeringServoGPIO):
        assert isinstance(driveMotorGPIO, int)
        assert isinstance(steeringServoGPIO, int)

        self.driveMotor = Servo(driveMotorGPIO)
        self.steeringServo = Servo(steeringServoGPIO)
        
        self.power = 0
        self.driving = True
        
        self.motorThread = threading.Thread(target=self.motorLoop)
        self.motorThread.daemon = True
        self.motorThread.start()
        
        self.drive(0, Direction.STRAIGHT)

    def motorLoop(self):
        while self.driving:
            if (self.power > 0):
                self.driveMotor.value = -0.3
            elif (self.power < 0):
                self.driveMotor.value = 0.3
            else:
                self.driveMotor.value = 0
                
            sleep(0.001 * abs(self.power))
            
            self.driveMotor.value = 0
            sleep(0.001)

    def drive(self, power, direction):
        assert isinstance(power, int)
        assert isinstance(direction, Direction)
        
        self.power = power
        self.steeringServo.value = direction.value
    
    def park(self):
        self.drive(0, Direction.STRAIGHT)
        
        self.driving = False
        self.motorThread.join()
        
        self.driveMotor.detach()
        self.steeringServo.detach()