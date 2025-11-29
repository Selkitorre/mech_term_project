from machine import Pin, Timer
import utime

print('a')
signalon = 0
signaloff = 0
count = 0

trigger_el = Pin(17, Pin.OUT)
echo_el = Pin(16, Pin.IN)
el_state = False
el_counter = 0
distance_el = 0
init_dist_el = 10


trigger_huni = Pin(18, Pin.OUT)
echo_huni = Pin(19, Pin.IN)
huni_state = False
distance_huni = 0
init_dist_huni = 10
huni_counter = 0

trigger_maze = Pin(17, Pin.OUT)
echo_maze = Pin(16, Pin.IN)
maze_state= False
distance_maze = 0
init_dist_maze = 10 
maze_counter = 0

trigger_dc = Pin(17, Pin.OUT)
echo_dc = Pin(16, Pin.IN)
dc_state = False
distance_dc = 0
dc_counter = 0
init_dist_dc = 10 

def elevator_sense():
    global el_state, distance_el, init_dist_el, el_counter
    
    print("b")
    distance_el = ultra(echo_el, trigger_el)
    el_state = False
        
    if distance_el <= init_dist_el:
        el_state = True
        el_counter +=1

        

def huni_sense():
    global huni_state, distance_huni, init_dist_huni, huni_counter
    distance_huni = ultra(echo_huni, trigger_huni)

    huni_state = False
 
    if distance_maze <= init_dist_maze:
        huni_state = True
        huni_counter += 1

def maze_sense():
    global maze_state, distance_maze, maze_counter
    maze_state = False
        
    distance_maze = ultra(echo_maze, trigger_maze)
    if distance_maze <= init_dist_maze:
        maze_state = True
        maze_counter += 1
    
def dc_sense():     
    global dc_state, distance_dc, dc_counter
    dc_state = False
        
    distance_dc = ultra(echo_dc, trigger_dc)
    if distance_dc <= init_dist_dc:
        dc_state = True
        dc_counter += 1
    
def ultra(echo,trigger):
    global signalon, signaloff
    trigger.low()
    utime.sleep_ms(20)
    trigger.high()
    utime.sleep_ms(50)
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
    global el_counter, count, elevator_sense, timer_elevator

    print(el_counter)
    #elevator_sense()

    """
    print(el_counter)
    if el_counter == 1 and count == 0:
        count += 1
        timer_elevator.deinit()

        pause_start_time = utime.time()
        while utime.time() - pause_start_time < 10:
            # Your main code here
            #function for step motor
            utime.sleep_ms(100)  # Sleep for a short duration to avoid busy waiting
    """
        

    if el_counter == 1 and count == 1:
        count += 1
        timer_elevator.deinit()

        pause_start_time = utime.time()
        while utime.time() - pause_start_time < 10:
            # Your main code here
            #function for step motor
            print("0")  # Sleep for a short duration to avoid busy waiting

    if el_counter == 1 and count == 2:
        count += 1
        timer_elevator.deinit()

        pause_start_time = utime.time()
        while utime.time() - pause_start_time < 10:
            # Your main code here
            #function for step motor
            utime.sleep_ms(100)  # Sleep for a short duration to avoid busy waiting


def func(timer):
    elevator_sense()

if __name__ == "__main__":
    

    #timer_huni = Timer()
    
    #timer_maze = Timer()
    
    #timer_elevator_timer = Timer()
    timer_elevator = Timer()
    #elevator_timer()
    print("b")
    #timer_maze.init(period = 500, mode = Timer.PERIODIC, callback = maze_sense)
    #timer_elevator_timer.init(period = 500, mode = Timer.PERIODIC, callback = elevator_timer)

    timer_elevator.init(period = 500, mode = Timer.PERIODIC, callback = func)
    
    """"
    while True:
        elevator_sense()
    """

  
    
