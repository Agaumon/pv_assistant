import os, time, random

# Section 1: Project Type and Site Basics

# Asks user property type
def propertyAsk():
    while True:
        property_type = input("Home or business? ").lower()
        if property_type == "home" or property_type == "business":
            break
        else:
            print(f'Please enter "Home" or "Business. ')
            time.sleep(.75)
            os.system('clear')
            continue
    return property_type
propertyAsk()

#Asks user for monthly kWh usage and/or calculates it based on user input
def powerUsage():
    power_usage = input("Do you know your monthly kWh usage? ").lower()
    if power_usage == "yes":
        kwh_usage = float(input("What is your monthly kWh usage? "))
    if power_usage == "no":
        print("Find electrical devices you use daily (microwave, refridgerator, etc.)")
        print("Find the manual or label on these devices to find their wattage.")
        print()
        devices = []

        total_wattage = 0
        total_hours = 0
        
        while True:
            if devices:
                print("Devices:", ",".join(devices))
            
            device_name = input("What device would you like to add? ").capitalize()
            devices.append(device_name)

            device_wattage = int(input("What is the wattage of the device? "))
            total_wattage += device_wattage

            device_usage = int(input("How many hours on average do you use this device? "))
            total_hours += device_usage

            multiple_devices = input("Do you have any other devices to add? ").lower()
            if multiple_devices == "yes":
                os.system('clear')
                continue
            elif multiple_devices == "no":
                break
            else:
                print('Please enter "Yes" or "No"')
                continue
        
        watt_hours = total_wattage * total_hours
        kwh_convert = watt_hours / 1000
        kwh_usage = kwh_convert * 30
        time.sleep(.75)
        os.system('clear')
        return kwh_usage
powerUsage()

install_space = input("Is this a roof or ground installation? ")

location = input("Where are you located? (City, town, rural area, etc.) ")

budget = input("What is your budget? ")

system_type = input("Grid-tied or off-grid? ")
