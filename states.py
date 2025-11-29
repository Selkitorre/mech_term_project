import machine
import utime as time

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




#Operational functions
def rotate_servo(serv_pin,angle):
    servo_pin=machine.Pin(serv_pin)
    servo_pwm=machine.PWM(servo_pin,freq=50)
    duty_cycle = (angle / 180.0) * 2000.0 + 500.0
    servo_pwm.duty_ns(int(duty_cycle * 1000))
    time.sleep(0.01)

def stepper_motor(counter,sleep,direction):
    c=0
    motor_in1 = machine.Pin(elevator_step_pin_1, machine.Pin.OUT)
    motor_in2 = machine.Pin(elevator_step_pin_2, machine.Pin.OUT)
    motor_in3 = machine.Pin(elevator_step_pin_3, machine.Pin.OUT)
    motor_in4 = machine.Pin(elevator_step_pin_4, machine.Pin.OUT)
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
                    time.sleep(sleep)
            c+=1
    #To rotate in "-" direction
    elif direction==False:
        full_sequence = [seq4,seq3,seq2,seq1]
        while c<counter:
            for step in full_sequence:
                for item in range(len(all_pins)):
                    all_pins[item].value(step[item])
                    time.sleep(sleep)
            c+=1


#State_functions
    
#Initiallizing state 
#This function takes 3 arguments as input 
#init_dur: Determines the duration to wait before starting operation 

def init_state():
    #Waiting 5 seconds to initiallize the system
    rotate_servo(door_servo_pin,180)
    rotate_servo(huni_servo_pin,0)
    rotate_servo(elevator_servo_path_pin,90)
    rotate_servo(elevator_servo_push_pin,0)
    rotate_servo(maze_servo_pin,80)
    time.sleep(init_duration)
    #Ritating the servo used for door 
    rotate_servo(door_servo_pin,door_servo_angle)


def huni_state():
    if elevator_sesnor_index==0:
        rotate_servo(huni_servo_pin,out_huni_angle)

    elif elevator_sesnor_index==1:
        rotate_servo(huni_servo_pin,in_huni_angle)
    else:
        pass

def elevator_state():
    if elevator_sesnor_index==1:
        #Pulling up the elevator
        stepper_motor(counter,elevator_step_sleep,True)
        time.sleep(1)
        #Rotating the path servo 
        rotate_servo(elevator_servo_path_pin,10)
        time.sleep(1)
        #Activating pushing servo
        rotate_servo(elevator_servo_push_pin,45)
        time.sleep(1)
        rotate_servo(elevator_servo_push_pin,0)
        #Pulling down the elevator
        stepper_motor(counter,0.001,False)
        #Inititallizing the path servo
        rotate_servo(elevator_servo_path_pin,90)
    elif elevator_sesnor_index==2:
        #Pulling up the elevator
        stepper_motor(counter,elevator_step_sleep,True)
        time.sleep(1)
        #Rotating the path servo 
        rotate_servo(elevator_servo_path_pin,90)
        time.sleep(1)
        #Activating pushing servo
        rotate_servo(elevator_servo_push_pin,45)
        time.sleep(1)
        rotate_servo(elevator_servo_push_pin,0)
        #Pulling down the elevator
        stepper_motor(counter,0.001,False)
        #Inititallizing the path servo
        rotate_servo(elevator_servo_path_pin,90)
    elif elevator_sesnor_index==3:
        #Pulling up the elevator
        stepper_motor(counter,elevator_step_sleep,True)
        time.sleep(1)
        #Rotating the path servo 
        rotate_servo(elevator_servo_path_pin,170)
        time.sleep(1)
        #Activating pushing servo
        rotate_servo(elevator_servo_push_pin,45)
        time.sleep(1)
        rotate_servo(elevator_servo_push_pin,0)
        #Pulling down the elevator
        stepper_motor(counter,0.001,False)
        
        rotate_servo(elevator_servo_path_pin,90)
    else:
        pass
def maze():
    angle=80
    left_angle=55
    right_angle=105
    for x in range(5):
        while angle>left_angle:
            rotate_servo(maze_servo_pin,angle)
            angle=angle-1
            time.sleep(0.001)
        time.sleep(maze_sleep)
        while angle<right_angle:
            rotate_servo(maze_servo_pin,angle)
            angle+=1
            time.sleep(0.001)
        time.sleep(maze_sleep)


    
    



#Running alll states
if __name__=="__main__":
    #init_state(1,door_servo_pin,door_servo_angle)
    #maze()
    #
    #stepper_motor(1000,0.001,True)

    #stepper_motor(1000,0.001,False)

    







    



