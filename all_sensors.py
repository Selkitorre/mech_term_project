from machine import Timer, Pin, PWM
import utime

#DECLARATIONS FOR HC-SR
signalon = 0
signaloff = 0
count = 0

trigger_el = Pin(17, Pin.OUT)
echo_el = Pin(16, Pin.IN)
el_state = False
elevator_sesnor_index = 0
distance_el = 0
init_dist_el = 10


trigger_huni = Pin(18, Pin.OUT)
echo_huni = Pin(19, Pin.IN)
huni_state = False
distance_huni = 0
init_dist_huni = 10
huni_counter = 0
temp_huni = False

trigger_maze = Pin(17, Pin.OUT)
echo_maze = Pin(16, Pin.IN)
maze_state = False
distance_maze = 0
init_dist_maze = 10 
maze_counter = 0

trigger_dc = Pin(17, Pin.OUT)
echo_dc = Pin(16, Pin.IN)
dc_state = False
distance_dc = 0
dc_counter = 0
init_dist_dc = 10 
temp_dc = False

#DECLARATIONS FOR DC

time = 0
input_item = 0

led1 = Pin(19, Pin.OUT)
led2 = Pin(20, Pin.OUT)

enable_1 = PWM(Pin(18))

enable_1.freq(1000)
enable_1.duty_u16(0)

#DECLARATIONS FOR STEP,SERVO


#Global Variables
duration=None 
#initiallizing variables
door_servo_pin=0
door_servo_angle=0
init_duration=5
#huni_state_variables
out_huni_angle=30
in_huni_angle=60
huni_servo_pin=15
#Elevator state variables
elevator_sesnor_index=0
elevator_step_pin_1=2
elevator_step_pin_2=3
elevator_step_pin_3=4
elevator_step_pin_4=5
elevator_servo_path_pin=10
elevator_servo_push_pin=11
elevator_step_sleep=None
counter=None
#Maze state variables
maze_servo_pin=1
maze_sleep=0.5
#Bang variables
bang_sensor_index=0
DC_motor_pin=None
dc_sleep=None

#########################

#HC-SR IMP.
def elevator_sense():
    global el_state, distance_el, init_dist_el, elevator_sesnor_index
    
    distance_el = ultra(echo_el, trigger_el)
    el_state = False
        
    if distance_el <= init_dist_el:
        el_state = True
        elevator_sesnor_index += 1
        

def huni_sense():
    global huni_state, distance_huni, init_dist_huni, huni_counter
    distance_huni = ultra(echo_huni, trigger_huni)

    huni_state = False
 
    if distance_maze <= init_dist_maze:
        huni_state = True
        huni_counter += 1

def maze_sense():
    global maze_state, distance_maze, maze_counter, temp_huni
    maze_state = False
        
    distance_maze = ultra(echo_maze, trigger_maze)
    if distance_maze <= init_dist_maze:
        maze_state = True
        temp_huni = True
        maze_counter += 1
    
def dc_sense_():     
    global dc_state, distance_dc, dc_counter, temp_dc
    dc_state = False
        
    distance_dc = ultra(echo_dc, trigger_dc)
    if distance_dc <= init_dist_dc:
        dc_state = True
        temp_dc = True
        dc_counter += 1
    
def ultra(echo,trigger):
    global signalon, signaloff
    trigger.low()
    utime.sleep_us(2)
    trigger.high()
    utime.sleep_us(5)
    trigger.low()
    while echo.value() == 0:
        signaloff = utime.ticks_us()
    while echo.value() == 1:
        signalon = utime.ticks_us()
        
    timepassed = signalon - signaloff
    distance = (timepassed * 0.0343) / 2
    distance_toprint = "{:.1f}".format(distance)

    print(distance_toprint + " cm")

    return distance


def elevator_timer():
    global elevator_sesnor_index, count, elevator_sense, timer_elevator, elevator_state_func

    #timer_elevator = Timer()
    #timer_elevator.init(period = 500, mode = Timer.PERIODIC, callback = elevator_sense)
    
    #elevator_sense()
    print(elevator_sesnor_index)

    if elevator_sesnor_index == 1 and count == 0:
        count += 1
        timer_elevator.deinit()

        pause_start_time = utime.time()
        while utime.time() - pause_start_time < 10:
            # Your main code here
            #function for step motor
            elevator_state_func()
            utime.sleep_ms(100)  # Sleep for a short duration to avoid busy waiting

    if elevator_sesnor_index == 1 and count == 1:
        count += 1
        timer_elevator.deinit()

        pause_start_time = utime.time()
        while utime.time() - pause_start_time < 10:
            # Your main code here
            #function for step motor
            elevator_state_func()
            utime.sleep_ms(100)  # Sleep for a short duration to avoid busy waiting

    if elevator_sesnor_index == 1 and count == 2:
        count += 1
        timer_elevator.deinit()

        pause_start_time = utime.time()
        while utime.time() - pause_start_time < 10:
            # Your main code here
            #function for step motor
            elevator_state_func()
            utime.sleep_ms(100)  # Sleep for a short duration to avoid busy waiting

###################################################

#DC IMP.          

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
    global time,input_item, temp_dc
    while temp_dc:
        led1.value(1)
        led2.value(0)
        #time = 3
        time = float((1/float(input))*100)
        timer = utime.time()
        #if dc_sense():
        
        input_item = int(655.35* float(input))
        while utime.time() - timer < time: 
            enable_1.duty_u16(input_item)  
        dc_motor2()
        break

def initialize_motors():
    global led1, led2, enable_1
    
    enable_1.duty_u16(0)
    led1.value(0)
    led2.value(0)

#SERVO, STEP IMP.
    

#Operational functions
def rotate_servo(serv_pin,angle):
    servo_pin = Pin(serv_pin)
    servo_pwm = PWM(servo_pin,freq=50)
    duty_cycle = (angle / 180.0) * 2000.0 + 500.0
    servo_pwm.duty_ns(int(duty_cycle * 1000))
    utime.sleep(0.01)

def stepper_motor(counter,sleep,direction):
    c=0
    motor_in1 = Pin(elevator_step_pin_1, Pin.OUT)
    motor_in2 = Pin(elevator_step_pin_2, Pin.OUT)
    motor_in3 = Pin(elevator_step_pin_3, Pin.OUT)
    motor_in4 = Pin(elevator_step_pin_4, Pin.OUT)
    seq1 = [1, 0, 0, 0]
    seq2 = [0, 1, 0, 0]
    seq3 = [0, 0, 1, 0]
    seq4 = [0, 0, 0, 1]
    all_pins = [motor_in1 ,motor_in2 ,motor_in3, motor_in4]
    #To rotate in "+" direction
    if direction==True:
        full_sequence = [seq1,seq2,seq3,seq4]
        while c<counter:
            for step in full_sequence:
                for item in range(len(all_pins)):
                    all_pins[item].value(step[item])
                    utime.sleep(sleep)
            c+=1
    #To rotate in "-" direction
    elif direction==False:
        full_sequence = [seq4,seq3,seq2,seq1]
        while c<counter:
            for step in full_sequence:
                for item in range(len(all_pins)):
                    all_pins[item].value(step[item])
                    utime.sleep(sleep)
            c+=1


#State_functions
    
#Initiallizing state 
#This function takes 3 arguments as input 
#init_dur: Determines the duration to wait before starting operation 

def init_state_servo():
    #Waiting 5 seconds to initiallize the system
    rotate_servo(door_servo_pin,180)
    rotate_servo(huni_servo_pin,0)
    rotate_servo(elevator_servo_path_pin,90)
    rotate_servo(elevator_servo_push_pin,0)
    rotate_servo(maze_servo_pin,80)
    utime.sleep(init_duration)
    #Ritating the servo used for door 
    rotate_servo(door_servo_pin,door_servo_angle)


def huni_state_func():
    
    if elevator_sesnor_index==0:
        rotate_servo(huni_servo_pin,out_huni_angle)

    elif elevator_sesnor_index==1:
        rotate_servo(huni_servo_pin,in_huni_angle)
    else:
        pass

def elevator_state_func():
    if elevator_sesnor_index==1:
        #Pulling up the elevator
        stepper_motor(counter,elevator_step_sleep,True)
        utime.sleep(1)
        #Rotating the path servo 
        rotate_servo(elevator_servo_path_pin,10)
        utime.sleep(1)
        #Activating pushing servo
        rotate_servo(elevator_servo_push_pin,45)
        utime.sleep(1)
        rotate_servo(elevator_servo_push_pin,0)
        #Pulling down the elevator
        stepper_motor(counter,0.001,False)
        #Inititallizing the path servo
        rotate_servo(elevator_servo_path_pin,90)
    elif elevator_sesnor_index==2:
        #Pulling up the elevator
        stepper_motor(counter,elevator_step_sleep,True)
        utime.sleep(1)
        #Rotating the path servo 
        rotate_servo(elevator_servo_path_pin,90)
        utime.sleep(1)
        #Activating pushing servo
        rotate_servo(elevator_servo_push_pin,45)
        utime.sleep(1)
        rotate_servo(elevator_servo_push_pin,0)
        #Pulling down the elevator
        stepper_motor(counter,0.001,False)
        #Inititallizing the path servo
        rotate_servo(elevator_servo_path_pin,90)
    elif elevator_sesnor_index==3:
        #Pulling up the elevator
        stepper_motor(counter,elevator_step_sleep,True)
        utime.sleep(1)
        #Rotating the path servo 
        rotate_servo(elevator_servo_path_pin,170)
        utime.sleep(1)
        #Activating pushing servo
        rotate_servo(elevator_servo_push_pin,45)
        utime.sleep(1)
        rotate_servo(elevator_servo_push_pin,0)
        #Pulling down the elevator
        stepper_motor(counter,0.001,False)
        
        rotate_servo(elevator_servo_path_pin,90)
    else:
        pass

def maze_func():
    global maze_state, temp_huni
    while temp_huni:
        angle=80
        left_angle=55
        right_angle=105
        for x in range(5):
            while angle>left_angle:
                rotate_servo(maze_servo_pin,angle)
                angle=angle-1
                utime.sleep(0.001)
            utime.sleep(maze_sleep)
            while angle<right_angle:
                rotate_servo(maze_servo_pin,angle)
                angle+=1
                utime.sleep(0.001)
            utime.sleep(maze_sleep)
        break 

if __name__ == "__main__":

    timer_dc = Timer()
    timer_huni = Timer()
    timer_maze = Timer()
    timer_elevator = Timer()
    timer_elevator_timer = Timer()
    #timer_elevat
    timer_dc_func = Timer()
    timer_maze_func = Timer()

    timer_maze_func.init(period = 500, mode = Timer.PERIODIC, callback = maze_func)
    timer_dc.init(period = 500, mode = Timer.PERIODIC, callback = dc_sense_)
    timer_dc_func.init(period = 500, mode = Timer.PERIODIC, callback = dc_motor1)
    timer_maze.init(period = 500, mode = Timer.PERIODIC, callback = maze_sense)
    timer_huni.init(period = 500, mode = Timer.PERIODIC, callback = huni_sense)
    timer_elevator.init(period = 500, mode = Timer.PERIODIC, callback = elevator_sense)
    timer_elevator_timer.init(period = 500, mode = Timer.PERIODIC, callback = elevator_timer)

    

