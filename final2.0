#!/usr/bin/env python3
import math 
import time 
 
try: 
    from smbus2 import SMBus   #sometimes runs into error importing smbus just a failsafe
except ImportError: 
    from smbus import SMBus 
 
from envirophat import light, motion, weather 
 
LCD_ADDRESS = 0x27 
I2C_BUS = 1      
UPDATE_SECONDS = 0.5   #how often it refreshes
 
 
class LCD: #had trouble downloading RPLCD 
 
    RS = 0x01     #bit0
    EN = 0x04       #bit2
    BACKLIGHT = 0x08   #bit3
 
    def __init__(self, address=0x27, bus=1): 
        self.address = address #saves the address to simplify rest
        self.bus = SMBus(bus) #opens bus 1
        time.sleep(0.05) 
        for _ in range(3): 
            self._write4(0x30, 0) #sends reset sequence to know in which state it is
            time.sleep(0.005) 
        self._write4(0x20, 0) #puts it in 4bit mode which means each byte needs to be sent as 2 halve
        time.sleep(0.001) 
        self.command(0x28)   # Function set
        self.command(0x0C)   # Turns on display and has cursor off
        self.command(0x06)   # Entry mode
        self.clear()  #wipes lcd
 
    def _write4(self, high_nibble, mode): #sends bytes through wire
        data = (high_nibble & 0xF0) | mode | self.BACKLIGHT #keeps backlight on
        self.bus.write_byte(self.address, data | self.EN) #raises enable pin
        time.sleep(0.0005) 
        self.bus.write_byte(self.address, data & ~self.EN) 
        time.sleep(0.0005) 
 
    def send(self, value, mode): 
        self._write4(value & 0xF0, mode)  #sends top half
        self._write4((value << 4) & 0xF0, mode) #sends bottom half
 
    def command(self, value): 
        self.send(value, 0)  #sends full byte in command mode
 
    def clear(self): 
        self.command(0x01) #clears display
        time.sleep(0.003) 
 
    def write(self, row, text): 
        self.command(0x80 | (0x40 if row else 0x00)) 
        for ch in text[:16].ljust(16):  #cuts to 16 charachters
            self.send(ord(ch), self.RS) #turns charachter into number
 
    def close(self): 
        self.clear() #clears after close
        self.bus.close() #releases bus
 
 
def accel(): 
    x, y, z = motion.accelerometer()   
    return math.sqrt(x * x + y * y + z * z) #gets accleration vector
 
 
lcd = LCD(LCD_ADDRESS, I2C_BUS) #runs wake up sequence
last_mag = accel() 
 
try: 
    while True: 
        temp = weather.temperature() #gets temp
        lumen = light.light() #gets brightness
 
        mag = accel() 
        movement = abs(mag - last_mag) 
        last_mag = mag 
 
        lcd.write(0, "T:{:4.1f}C lum:{:d}".format(temp, int(lumen)))  #displays tempature as t, Lumens as lum and movement as such had to cut the other to save space on lcd
        lcd.write(1, "movement:{:.2f}g".format(movement)) 
        time.sleep(UPDATE_SECONDS) #updates every .5 seconds
 
except KeyboardInterrupt: #closes program
    pass 
finally: 
    lcd.close() 
