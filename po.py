from machine import Pin, Timer
import utime as time


motor_in1 = Pin(10, Pin.OUT)
motor_in2 = Pin(11, Pin.OUT)
motor_in3 = Pin(12, Pin.OUT)
motor_in4 = Pin(13, Pin.OUT)

seq1 = [1, 0, 0, 0]
seq2 = [0, 1, 0, 0]
seq3 = [0, 0, 1, 0]
seq4 = [0, 0, 0, 1]

all_pins = [motor_in1 ,motor_in2 ,motor_in3, motor_in4]

full_sequence = [seq1,seq2,seq3,seq4]

while True:
    for step in full_sequence:
        print("Step Value:", step)
        for item in range(len(all_pins)):
            print("Item Value:", item)
            all_pins[item].value(step[item])
            time.sleep(0.5)


if __name__ == "__main__":

    
    timer_sense = Timer()
    timer_compute = Timer()

    #timer_sense.init(period = 1000, mode = Timer.PERIODIC, callback = check_button_1)
    #timer_compute.init(period = 1000, mode = Timer.PERIODIC, callback = check_button_2)

    timer_sense.init(period = 50, mode = Timer.PERIODIC, callback = function1)
    timer_compute.init(period = 20, mode = Timer.PERIODIC, callback = function2)

   
"""        

    
    
