# PARAMETERS:
# @parameter bus - represents the I2C bus that the sensor is connected to
# @parameter address - represents the address of the sensor on the I2C bus

# FUNCTIONALITY:
# Object that represents a sensor connected to the I2C bus

# FUNCTIONS:
# @function __init__ - initializes the sensor object with the bus and address parameters
# @function read - reads the data from the sensor and returns it as an integer

class sensor:
    def __init__(self, bus, address=0x48):
        self.bus = bus
        self.address = address

    def read(self):
        read = self.bus.read_i2c_block_data(self.address, 0x00, 2)
        return (read[0] << 8) | read[1]