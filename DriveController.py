from gpiozero import PWMOutputDevice

class DriveController:  
    def __init__(self, driveMotorGPIO, steeringServoGPIO):
        assert isinstance(driveMotorGPIO, int)
        assert isinstance(steeringServoGPIO, int)

        self.driveMotor = PWMOutputDevice(driveMotorGPIO, frequency=150)
        self.steeringServo = PWMOutputDevice(steeringServoGPIO, frequency=150)
        
        self.drive(0, 0)

    def drive(self, power, direction):
        assert isinstance(power, int)
        assert isinstance(direction, int)
        
        driveValue = 0.225 + (power * 0.001)
        if driveValue < 0: driveValue = 0
        if driveValue > 1: driveValue = 1

        steeringValue = 0.225 + (direction * 0.001)
        if steeringValue < 0: steeringValue = 0
        if steeringValue > 1: steeringValue = 1

        self.driveMotor.value = driveValue
        self.steeringServo.value = steeringValue
    
    def park(self):
        self.driveMotor.off()
        self.steeringServo.off()

        self.driveMotor.close()
        self.steeringServo.close()