import machine
import utime

# Define GPIO pins
emitter_pin = machine.Pin(16, machine.Pin.OUT)  # GPIO2 for emitter
collector_pin = machine.Pin(17, machine.Pin.IN)  # GPIO3 for collector

def read_sensor():
    # Turn on the emitter for a short duration
    emitter_pin.on()
    utime.sleep_ms(2)  # Adjust the sleep duration based on your sensor requirements
    
    # Measure the collector pin value
    sensor_value = collector_pin.value()
    
    # Turn off the emitter
    emitter_pin.off()
    
    return sensor_value

# Main loop
while True:
    value = read_sensor()
    print("Sensor Value:", value)
    utime.sleep_ms(100)  # Adjust the sleep duration based on your application
