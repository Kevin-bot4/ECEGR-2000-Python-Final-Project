#!/usr/bin/env python3
import math 
import time 
 
try: 
    from smbus2 import SMBus 
except ImportError: 
    from smbus import SMBus 
 
from envirophat import light, motion, weather 
 
LCD_ADDRESS = 0x27 
I2C_BUS = 1 
UPDATE_SECONDS = 0.5 
 
 
class LCD: 
    """Minimal 4-bit HD44780 driver for the common PCF8574 backpack. 
 
    Backpack pin map: P0=RS, P1=RW, P2=EN, P3=backlight, P4..P7=D4..D7. 
    """ 
 
    RS = 0x01 
    EN = 0x04 
    BACKLIGHT = 0x08 
 
    def __init__(self, address=0x27, bus=1): 
        self.address = address 
        self.bus = SMBus(bus) 
        time.sleep(0.05) 
        # Wake-up sequence: force 8-bit mode three times, then switch to 4-bit 
        for _ in range(3): 
            self._write4(0x30, 0) 
            time.sleep(0.005) 
        self._write4(0x20, 0) 
        time.sleep(0.001) 
        self.command(0x28)   # 4-bit, 2 lines, 5x8 font 
        self.command(0x0C)   # display on, cursor off 
        self.command(0x06)   # increment cursor, no shift 
        self.clear() 
 
    def _write4(self, high_nibble, mode): 
        data = (high_nibble & 0xF0) | mode | self.BACKLIGHT 
        self.bus.write_byte(self.address, data | self.EN) 
        time.sleep(0.0005) 
        self.bus.write_byte(self.address, data & ~self.EN) 
        time.sleep(0.0005) 
 
    def _send(self, value, mode): 
        self._write4(value & 0xF0, mode) 
        self._write4((value << 4) & 0xF0, mode) 
 
    def command(self, value): 
        self._send(value, 0) 
 
    def clear(self): 
        self.command(0x01) 
        time.sleep(0.003) 
 
    def write_line(self, row, text): 
        self.command(0x80 | (0x40 if row else 0x00)) 
        for ch in text[:16].ljust(16): 
            self._send(ord(ch), self.RS) 
 
    def close(self): 
        self.clear() 
        self.bus.close() 
 
 
def accel_magnitude(): 
    x, y, z = motion.accelerometer() 
    return math.sqrt(x * x + y * y + z * z) 
 
 
lcd = LCD(LCD_ADDRESS, I2C_BUS) 
last_mag = accel_magnitude() 
 
try: 
    while True: 
        temp_c = weather.temperature() 
        brightness = light.light() 
 
        mag = accel_magnitude() 
        movement = abs(mag - last_mag) 
        last_mag = mag 
 
        lcd.write_line(0, "T:{:4.1f}C lum:{:d}".format(temp_c, int(brightness))) 
        lcd.write_line(1, "movement:{:.2f}g".format(movement)) 
        time.sleep(UPDATE_SECONDS) 
 
except KeyboardInterrupt: 
    pass 
finally: 
    lcd.close() 
