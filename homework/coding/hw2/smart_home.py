class SmartDevice:
    def __init__(self, name:str, status = False):
        '''Initializes the device with a given name and sets the status to False (off)
by default.'''
        self.name = name
        self.status = status

    def turn_on(self):
        '''Turns the device on by setting the status attribute to True.'''
        self.status = True

    def turn_off(self):
        '''Turns the device off by setting the status attribute to False.'''
        self.status = False

    def get_status(self):
        return self.status

    def __str__(self):
        '''Returns a string representation of the device, showing the name and its
current on/off status.'''
        if self.status: #determines string based on status
            return f"{self.name}: ON"
        else:
            return f"{self.name}: OFF"
        


class Light(SmartDevice):
    def __init__(self, name, brightness = 100):
        '''Initializes the device with a given name and sets the status to False (off)
by default and sets brightness to 100 by default'''
        super().__init__(self, name)
        self.brightness = brightness

    def adjust_brightness(self,level: int):
        ''' Adjusts the brightness of the light. The brightness is only changed if the
level is between 1 and 100 (inclusive). If the level is outside this range, the brightness
remains unchanged.'''
        if level >= 1 and level <= 100:
            self.brightness = level
    
    def __str__(self):
        '''Returns a string representation of the light, showing the name, its current
on/off status, and its brightness level.'''
        if self.status: #determines string based on status
            return f"{self.name}: ON, Brightness: {self.brightness}"
        else:
            return f"{self.name}: OFF, Brightness: {self.brightness}"



class Thermostat(SmartDevice):
    def __init__(self, name, temperature = 65):
        '''Initializes the device with a given name and sets the status to False (off)
by default and sets temperature to 65 by default'''
        super().__init__(self,name)
        self.temperature = temperature

    def adjust_temperature(self, temp: float): 
        '''Adjusts the temperature of the thermostat. It uses the private helper method check temperature limits to ensure the temperature is within a reasonable range (e.g., 55°F to 80°F). If the temperature is within this range, it updates the
temperature attribute. If not, it leaves the temperature unchanged.'''
        if Thermostat._check_temperature_limits(self, temp):
            self.temperature = temp

    def __str__(self):
        ''' Returns a string representation of the thermostat, showing the name, its
current on/off status, and the current temperature'''
        if self.status: #determines string based on status
            return f"{self.name}: ON, Temperature: {self.temperature}"
        else:
            return f"{self.name}: OFF, Temperature: {self.temperature}"
        
    def _check_temperature_limits(self, temp):
        ''' Checks if the given temperature is within the acceptable range. This is a
private method used internally to validate temperature adjustments.'''
        if temp in range(55,81):
            return True
        else:
            return False
        


class Speaker(SmartDevice):
    def __init__(self, name, volume = 3):
        '''Initializes the device with a given name and sets the status to False (off)
by default and sets volume to 3 by default'''
        super().__init__(self, name)
        self.volume = volume

    def increase_volume(self):
        ''' Increases the volume by 1, with a maximum volume of 10.'''
        if self.volume <10:
            self.volume +=1

    def decrease_volume(self):
        ''' Decreases the volume by 1, with a minimum volume of 1.'''
        if self.volume >1:
            self.volume -=1
    
    def __str__(self):
        '''Returns a string representation of the speaker, showing the name, its current on/off status, and its volume setting.'''
        if self.status: #determines string based on status
            return f"{self.name}: ON, Volume: {self.volume}"
        else:
            return f"{self.name}: OFF, Volume: {self.volume}"
        


class SmartHome:
    def __init__(self):
        '''Composition class'''
        self.devices = []

    def __add__(self, other): 
        ''' Overloads the + operator to allow devices to be added to the SmartHome
instance. This method appends the device to the devices list in the SmartHome.'''
        self.devices.append(other)
        return self #why did this fix the issue with test #12 (its like string = string + blah, it needs to start with itself)

    def turn_off_all(self):
        '''Turns off all devices listed for the smart home instance.'''
        for device in self.devices:
            device.turn_off()

    def __str__(self):
        '''Returns a string listing the name and status of each device in the SmartHome
instance.'''
        all_status = ""
        for device in self.devices:
            if device.get_status(): #determines string based on status (more efficient way to do this with less repitiion bc DRY?)
                all_status = all_status + f"{device.name}: ON, "
            else:
                all_status = all_status + f"{device.name}: OFF, "
        return all_status


