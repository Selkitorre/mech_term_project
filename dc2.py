from machine import Timer, Pin, PWM
import utime

#DECLARATIONS

#Defining led pins 

led1 = Pin(10, Pin.OUT)
led2 = Pin(11, Pin.OUT)
led3 = Pin(4, Pin.OUT)
led4 = Pin(5, Pin.OUT)


enable_1 = PWM(Pin(12))
enable_2 = PWM(Pin(3))

enable_1.freq(1000)
enable_2.freq(1000)

enable_1.duty_u16(0)
enable_2.duty_u16(0)

button_1 = Pin(14, Pin.IN, Pin.PULL_DOWN)
button_2 = Pin(15, Pin.IN, Pin.PULL_DOWN)
button_3 = Pin(0, Pin.IN, Pin.PULL_DOWN)
button_4 = Pin(1, Pin.IN, Pin.PULL_DOWN)


#values for button1
button_1_state = 0
button_pressed_released_1 = 0
last_time_1 = 0
but_1_counter = 0

#values for button2
button_2_state = 0 
button_pressed_released_2 = 0
last_time_2 = 0
but_2_counter = 0

#values for butto3
button_3_state = 0 
button_pressed_released_3 = 0
last_time_3 = 0
but_3_counter = 0

#values for button4
button_4_state = 0 
button_pressed_released_4 = 0
last_time_4 = 0
but_4_counter = 0

#values for FSM
FSM_state1 = 0
FSM_state2 = 0

debounce_time = 20

def FSM1():
    global FSM_state1, button_pressed_released_2, button_pressed_released_1, but_1_counter, but_2_counter,\
    enable_1
    if FSM_state1 == 0:
        if button_pressed_released_1:
            button_pressed_released_1 = False
            FSM_state1 = 1
            
        elif button_pressed_released_2:
            button_pressed_released_2 = False
            FSM_state1 = 2
            

    elif FSM_state1 == 1:
        if button_pressed_released_1:
            FSM_state1 = 0
            initialize_motors()
            button_pressed_released_1 = False
        else:
            if but_1_counter % 2 == 0:
                enable_1.duty_u16(0)
            elif but_1_counter % 2 == 1:              
                enable_1.duty_u16(65535)
            FSM_state1 = 0
            
    elif FSM_state1 == 2:
        if button_pressed_released_2:
            FSM_state1 = 0
            initialize_motors()
            button_pressed_released_2 = False
        else:
            if but_2_counter % 2 == 0 :
               if enable_1.duty_u16() > 1:
                  enable_1.duty_u16(0)
                  led2.value(0)
                  led1.value(1)
                  enable_1.duty_u16(65535)
               led2.value(0)
               led1.value(1)
            elif but_2_counter % 2 == 1 :
               if enable_1.duty_u16() > 1:
                  enable_1.duty_u16(0)
                  led2.value(0)
                  led1.value(1)
                  enable_1.duty_u16(65535)
               led2.value(1)
               led1.value(0)
            FSM_state1 = 0

def FSM2():
    global FSM_state2, button_pressed_released_4, button_pressed_released_3, but_3_counter, but_4_counter,\
    enable_2
    
    if FSM_state2 == 0:
        if button_pressed_released_3:
            button_pressed_released_3 = False
            FSM_state2 = 1
            
        elif button_pressed_released_4:
            button_pressed_released_4 = False
            FSM_state2 = 2
            

    elif FSM_state2 == 1:
        if button_pressed_released_3:
            FSM_state2 = 0
            initialize_motors()
            button_pressed_released_3 = False
        else:
            if but_3_counter % 2 == 0:
                enable_2.duty_u16(0)
            elif but_3_counter % 2 == 1:              
                enable_2.duty_u16(65535)
            FSM_state2 = 0
            
    elif FSM_state2 == 2:
        if button_pressed_released_4:
            FSM_state2 = 0
            initialize_motors()
            button_pressed_released_4 = False
        else:
            if but_4_counter % 2 == 0 :
               if enable_2.duty_u16() > 1:
                  enable_2.duty_u16(0)
                  led4.value(0)
                  led3.value(1)
                  enable_2.duty_u16(65535)
               led4.value(0)
               led3.value(1)
            elif but_4_counter % 2 == 1 :
               if enable_2.duty_u16() > 1:
                  enable_2.duty_u16(0)
                  led4.value(0)
                  led3.value(1)
                  enable_2.duty_u16(65535)
               led4.value(1)
               led3.value(0)
            FSM_state2 = 0
 
def check_button_1():
    global button_1_state, button_pressed_released_1, last_time_1, but_1_counter, led1, led2 \
           
    if button_1_state == 0:
        if button_1.value() == 1:
            new_time_1 = utime.ticks_ms()
            if utime.ticks_diff(new_time_1, last_time_1) > debounce_time:
                last_time_1 = new_time_1
                button_1_state = 1
    elif button_1_state == 1:
        if button_1.value() == 0:
            new_time_1 = utime.ticks_ms()
            if utime.ticks_diff(new_time_1, last_time_1) > debounce_time:
                last_time_1 = new_time_1
                button_1_state = 0
                button_pressed_released_1 = True
                but_1_counter += 1
    #print(enable.value(), led1.value(), led2.value())            
    #print(but_1_counter, enable.value())
  
                
# check the 2 button (to pico) with debounce
def check_button_2():
    global button_2_state, button_pressed_released_2, last_time_2, but_2_counter
    
    if button_2_state == 0:
        if button_2.value() == 1:
            new_time_2 = utime.ticks_ms()
            if utime.ticks_diff(new_time_2, last_time_2) > debounce_time:
                last_time_2 = new_time_2
                button_2_state = 1
    elif button_2_state == 1:
        if button_2.value() == 0:
            new_time_2 = utime.ticks_ms()
            if utime.ticks_diff(new_time_2, last_time_2) > debounce_time:
                last_time_2 = new_time_2
                button_2_state = 0
                button_pressed_released_2 = True
                but_2_counter += 1
    #print(enable.value(), led1.value(), led2.value())

def check_button_3():
    global button_3_state, button_pressed_released_3, last_time_3, but_3_counter
           
    if button_3_state == 0:
        if button_3.value() == 1:
            new_time_3 = utime.ticks_ms()
            if utime.ticks_diff(new_time_3, last_time_3) > debounce_time:
                last_time_3 = new_time_3
                button_3_state = 1
    elif button_3_state == 1:
        if button_3.value() == 0:
            new_time_3 = utime.ticks_ms()
            if utime.ticks_diff(new_time_3, last_time_3) > debounce_time:
                last_time_3 = new_time_3
                button_3_state = 0
                button_pressed_released_3 = True
                but_3_counter += 1

def check_button_4():
    global button_4_state, button_pressed_released_4, last_time_4, but_4_counter
           
    if button_4_state == 0:
        if button_4.value() == 1:
            new_time_4 = utime.ticks_ms()
            if utime.ticks_diff(new_time_4, last_time_4) > debounce_time:
                last_time_4 = new_time_4
                button_4_state = 1
    elif button_4_state == 1:
        if button_4.value() == 0:
            new_time_4 = utime.ticks_ms()
            if utime.ticks_diff(new_time_4, last_time_4) > debounce_time:
                last_time_4 = new_time_4
                button_4_state = 0
                button_pressed_released_4 = True
                but_4_counter += 1
                
def initialize_motors():
    global led1, led2,led3, led4, enable, button_1, button_2, button_3, button_4
    
    enable_2.duty_u16(0)
    enable_1.duty_u16(0)
    led1.value(0)
    led2.value(0)
    led3.value(0)
    led4.value(0)
    button_1.value(0)
    button_2.value(0)
    button_3.value(0)
    button_4.value(0)
    
def sense_ISR(timer):
    check_button_1()
    check_button_2()
    check_button_3()
    check_button_4()
    
def compute_ISR(timer):
    FSM1()
    FSM2()

en1_last = 0
en2_last = 0

class Protocol:
    global led1 ,led2 ,led3 ,led4 ,enable_1 ,enable_2, en2_last, en1_last
   
    def __init__(self,string):
        global led1 ,led2 ,led3 ,led4 ,enable_1 ,enable_2, en2_last, en1_last
        self._container = []
        self.string = string
        self.run = None
        self.change_direction = None
        self.select_DC = None
        
        self.tempmotor1_DC = 0
        self.tempmotor2_DC = 0
        self.motor1_DC = en1_last
        self.motor2_DC = en2_last
        

    def parser(self):
        
        if self.validate():
            self._container = self.string.split('.')
            self._container.pop(0)
            self._container.pop()
            if len(self._container) == 3:
                a = self._container.pop().split(':')
                self._container.extend(a)

                self.run = self._container[0]  
                self.change_direction = self._container[1] 
                self.select_DC = self._container[2] 
                self.tempmotor1_DC = float(self._container[3])
                self.tempmotor2_DC = float(self._container[4])
            else:
                return ValueError
        else:
            return

    def select_motors_forDC(self):
        if self.select_DC == '00':
            return
        
        elif self.select_DC == '10':
            self.motor1_DC = self.tempmotor1_DC

        elif self.select_DC == '01':
            self.motor2_DC = self.tempmotor2_DC

        elif self.select_DC == '11':
            self.motor1_DC = self.tempmotor1_DC
            self.motor2_DC = self.tempmotor2_DC
        else:
            raise ValueError

    def reverser(self):
        if self.change_direction == '00':
            return
        
        elif self.change_direction == '10':
            temp = led1.value()
            led1.value(led2.value())
            led2.value(temp)

        elif self.change_direction == '01':
            temp = led3.value()
            led3.value(led4.value())
            led4.value(temp)

        elif self.change_direction == '11':
            temp = led1.value()
            led1.value(led2.value())
            led2.value(temp)

            temp = led3.value()
            led3.value(led4.value())
            led4.value(temp)


        else:
            raise ValueError
        
    def runner(self):
        global led1 ,led2 ,led3 ,led4 ,enable_1 ,enable_2, en2_last, en1_last
        if self.run == '00':
            enable_1.duty_u16(0)
            enable_2.duty_u16(0)
            en1_last = self.motor1_DC
            en2_last = self.motor2_DC

        elif self.run == '10':
            enable_1.duty_u16(int(655.35* float(self.motor1_DC)))
            en1_last = self.motor1_DC
            enable_2.duty_u16(0)
            en2_last = self.motor2_DC

        elif self.run == '01':
            enable_1.duty_u16(0)
            enable_2.duty_u16(int(655.35* float(self.motor2_DC)))
            en1_last = self.motor1_DC
            en2_last = self.motor2_DC
            
        elif self.run == '11':
            enable_1.duty_u16(int(655.35* float(self.motor1_DC)))
            enable_2.duty_u16(int(655.35* float(self.motor2_DC)))
            en1_last = self.motor1_DC
            en2_last = self.motor2_DC
            
        else:
            raise ValueError("Not in correct form.") 
        
    def constructer(self):
        self.validate()
        self.parser()
        self.reverser()
        self.select_motors_forDC()
        self.runner()

        return
        
    def validate(self):
        if self.string.startswith('.') and self.string.endswith('.'):
            
            return True

        return False 
        

if __name__ == "__main__":

    initialize_motors()
    timer_sense = Timer()
    timer_compute = Timer()

    #timer_sense.init(period = 1000, mode = Timer.PERIODIC, callback = check_button_1)
    #timer_compute.init(period = 1000, mode = Timer.PERIODIC, callback = check_button_2)

    timer_sense.init(period = 50, mode = Timer.PERIODIC, callback = sense_ISR)
    timer_compute.init(period = 20, mode = Timer.PERIODIC, callback = compute_ISR)

    while True:
        a = Protocol(input("Give commands: "))
        a.constructer()
        

    
    
