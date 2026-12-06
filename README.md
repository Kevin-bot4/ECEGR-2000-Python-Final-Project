# Raspberry Pi Weather Station Using Enviro pHAT

**Course:** ECEGR-2000 – Physical Computing with Python
**Platform:** Raspberry Pi 5  
**Programming Language:** Python

# Project Overview 

## 1. Project Overview

This project uses a Raspberry Pi 5 and a Pimoroni Enviro pHAT to create a basic environmental monitoring station. The system collects environmental measurements using the Enviro pHAT sensors and displays selected readings on a 16×2 LCD.

## 2. Hardware Components

The project uses the following hardware:

-   **Raspberry Pi 5:** Main computer responsible for running the Python program and processing sensor readings.
    
-   **Enviro pHAT:** Sensor board used to collect temperature, atmospheric pressure, light, motion, and analog sensor measurements.
    
-   **16×2 LCD:** Displays temperature and light intensity readings.
    
-   **Jumper wires:** Connect the Enviro pHAT and LCD to the Raspberry Pi.
    
-   **Breadboard:** Provides a platform for connecting the hardware components.
    

The Enviro pHAT and LCD communicate with the Raspberry Pi through the I2C interface.

## 3. Software Installation

### Step 1: Enable I2C

I2C must be enabled on the Raspberry Pi before running the program.

Open the Raspberry Pi configuration utility:

```bash
sudo raspi-config
```

Navigate to:

`Interface Options → I2C → Enable`

Restart the Raspberry Pi if prompted.

### Step 2: Install system dependencies

Update the Raspberry Pi package lists:

```bash
sudo apt update
```

Install the required system packages:

```bash
sudo apt install python3-venv python3-dev i2c-tools python3-rpi-lgpio
```

### Step 3: Create a Python virtual environment

Create the virtual environment:

```bash
python3 -m venv --system-site-packages ~/enviro-env
```

Activate it:

```bash
source ~/enviro-env/bin/activate
```

### Step 4: Install Python libraries

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the Enviro pHAT and LCD libraries:

```bash
python -m pip install envirophat==1.0.1 RPLCD
```

## 4. References

1.  Pimoroni. _Enviro pHAT Documentation._  [http://docs.pimoroni.com/envirophat/](http://docs.pimoroni.com/envirophat/)
    
2.  Pinout.xyz. _Enviro pHAT Pinout._  [https://pinout.xyz/pinout/enviro_phat](https://pinout.xyz/pinout/enviro_phat)
    
3.  Raspberry Pi. _Raspberry Pi Documentation._  [https://www.raspberrypi.com/documentation/](https://www.raspberrypi.com/documentation/)
    
4.  RPLCD. _Python Library for Character LCDs._  [https://rplcd.readthedocs.io/](https://rplcd.readthedocs.io/)
    
5.  Python Software Foundation. _Python Documentation._  [https://docs.python.org/3/](https://docs.python.org/3/)
