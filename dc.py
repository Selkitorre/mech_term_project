from machine import Timer, Pin, PWM
import utime

time = 0
input_item = 0

led1 = Pin(19, Pin.OUT)
led2 = Pin(20, Pin.OUT)

enable_1 = PWM(Pin(18))

enable_1.freq(1000)
enable_1.duty_u16(0)

def dc_sense():
    return True

def dc_motor2():
    global time, input_item 
    led2.value(1)
    led1.value(0)
    timer = utime.time()

    enable_1.duty_u16(0)
    print("2")
    while utime.time() - timer < time: 
        enable_1.duty_u16(input_item)

    enable_1.duty_u16(0)

def dc_motor1(input):
    global time,input_item 
    led1.value(1)
    led2.value(0)
    time = 3
    #time = float((1/float(input))*10000)
    timer = utime.time()
    if dc_sense():
        print("1")
        input_item = int(655.35* float(input))
        while utime.time() - timer < time: 
            enable_1.duty_u16(input_item)  
        dc_motor2()

def initialize_motors():
    global led1, led2, enable_1
    
    enable_1.duty_u16(0)
    led1.value(0)
    led2.value(0)
        

if __name__ == "__main__":

    initialize_motors()
    timer_dc = Timer()
 
    #timer_sense.init(period = 1000, mode = Timer.PERIODIC, callback = dc_motor1)
  
    while True:
        print(utime.time())
        utime.sleep(1)
        dc_motor1(100)
        