import Grid_Simulation, I2C, OLED_SPI, RPI_Window, math

    #{##############################}#
  #{//////////////////////////////////}#
#{#           MAIN PROGRAM             #}#
  #{\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\}#
    #{##############################}#




       #|Global Variables|#
'''quick note: im just making some vars we might use. feel free to add or delete them'''
global numSensors; numSensors = 15 # Total number of sensors
global totalPower # Total power in grid
global sensors; #sensors = I2C.sensor[15] # Array of sensors
global lines; #Grid_Simulation.TransmissionLine.line[15] # Array of lines '''this is trying to access a transmission line as an object (not created yet)'''

while True:
    try:
        print("Hello World")

    # Rudimentary framework - code here

    except:
        exit(1)
