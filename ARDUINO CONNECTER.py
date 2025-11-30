import serial
import time

# Define the serial port and baud rate.
# Ensure the 'COM#' corresponds to what was seen in the Windows Device Manager
ser = serial.Serial('COM3', 9600)

def led_on_off(user_input):
    if user_input =="on":
        ser.write(b'H')

    elif user_input =="off":
        ser.write(b'L')

    else:
        print("Invalid input. Type on / off / quit.")


time.sleep(2)
led_on_off('on')