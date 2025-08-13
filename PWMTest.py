from gpiozero import PWMOutputDevice
from time import sleep

MOTOR_PIN = 13
PWM_FREQ = 150
CYCLE_TIME_US = 1000000 / PWM_FREQ

esc = PWMOutputDevice(MOTOR_PIN, frequency=PWM_FREQ)

if __name__ == "__main__":
    esc.value = 1500 / CYCLE_TIME_US
    
    try:
        while True:
            pulse_us_str = input("Enter pulse width > ").strip().lower()
            
            if pulse_us_str in ["exit", "quit"]:
                break
            try:
                pulse_us = int(pulse_us_str)
                duty_cycle = pulse_us / CYCLE_TIME_US
                
                if duty_cycle < 0: duty_cycle = 0
                if duty_cycle > 1: duty_cycle = 1
                
                print(f"Setting pulse to {pulse_us} (Duty Cycle: {duty_cycle:.3f})")
                esc.value = duty_cycle
            
            except ValueError:
                print("Error: Invalid input. Please enter a whole number.")

    finally:
        esc.off()
        esc.close()