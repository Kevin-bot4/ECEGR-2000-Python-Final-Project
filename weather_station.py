from envirophat import light, weather, motion, analog
from RPLCD.i2c import CharLCD
from time import sleep

# Initialize LCD
lcd = CharLCD(
    'PCF8574',
    0x27,
    port=1,
    cols=16,
    rows=2,
    charmap='A02',
    auto_linebreaks=False
)

try:
    while True:
        # Read Enviro pHAT sensors
        temperature = weather.temperature()
        pressure = weather.pressure()
        brightness = light.light()

        # Display readings on LCD
        lcd.clear()
        lcd.write_string(f"Temp: {temperature:.1f} C")

        lcd.cursor_pos = (1, 0)
        lcd.write_string(f"Light: {brightness:.1f} lx")

        # Also print readings in terminal
        print(f"Temperature: {temperature:.1f} C")
        print(f"Pressure: {pressure:.1f} hPa")
        print(f"Light: {brightness:.1f} lux")
        print("-----------------------")

        sleep(2)

except KeyboardInterrupt:
    lcd.clear()
    print("Weather station stopped.")

