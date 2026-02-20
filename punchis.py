from tkinter import *
from tkinter import ttk
import numpy as np
import pygame.mixer
import time
import threading

pygame.mixer.init()
np.set_printoptions(threshold=np.inf) 

root=Tk()

bpm = IntVar(root)
bpm.set(60)

punchis_length = 60/bpm.get()
single_note = punchis_length/4

seq = IntVar(root, 0)
bar = IntVar(root, 0)
loop=BooleanVar(root)
running=True

but_wid = 15
but_ht = 2

#ARRAY OF 0s WITH 6(or any) SEQS WITH 4 BARS, WITH 4 PUNCHIS, WITH 4 BUTTONS
s = np.full((9,4,4,4), fill_value='00')  

sounds = [
    '',                                      #Extra element to offset from index 0 to 1
    pygame.mixer.Sound('/home/dev/Punchis/sounds/kick.mp3'),
    pygame.mixer.Sound('/home/dev/Punchis/sounds/snare.mp3'),
    pygame.mixer.Sound('/home/dev/Punchis/sounds/hh_short.mp3'),
    pygame.mixer.Sound('/home/dev/Punchis/sounds/hh.mp3')
   ]



def modArray(x):
    newpunchis, newbutton = map(int, x.split('-'))  #CONVERT BUTTON NAME TO LAST 2 DIMENSIONS OF s
    prior_click = s[seq.get()][bar.get()][newpunchis][newbutton][1]  #FIRST INDEX OF str(24) == 2
    click_map = {
        "0": "1",
        "1": "2",
        "2": "3",
        "3": "4",
        "4": "0"    
    }  
    new_click = click_map.get(prior_click)
    s[seq.get()][bar.get()][newpunchis][newbutton] = str(sound.get()) + new_click #UPDATES 13 (1 time/ sound 3) to 23 (2 times/ sound 3)
    new_color = color_change(new_click) #SENDS NEW CLICK TO color_change
    buttons[newpunchis][newbutton].config(bg=new_color) #CHANGES BUTTON TO COLOR BY CLICK

colors=['#d9d9d9', '#00f','#999', '#5fbcd3', '#ffaacc']

#DARK GRAY, BLUE, PINK, STANDARDS

def color_change(color):
    return colors[int(color)]

buttons = [[0] * 4 for _ in range(4)]  # [4][4] OF ZEROES

def create_buttons():
    for section in range(4):  # Loop over each section
        for button_num in range(4):  # Loop to create 4 buttons per section
            n=f"{section} - {button_num}"      # NAMES DISPLAYED ON BUTTONS, i.e. "0-1 or 2-2"  
            button = Button(root, text=n, width=15, height=2, command = lambda n=n:modArray(n))
            buttons[section][button_num]=button
            button.grid(row=section+1, column=button_num, padx=5, pady=5)

#PLAY CONTROL FUNCTIONS 
def starts():
    while running:
        while loop.get()==True:
            for i in range(4):
                for j in range(4):
                    trigger(s[seq.get()][bar.get()][i][j])  
        for sq in range(len(s)):
            for br in range(4):
                for punchis in range(4):
                    for note in range(4):
                        trigger(s[sq][br][punchis][note])
                        print(sq, br, punchis, note)

def trigger(x):  #TAKES note, i.e.: '30', '10'
    sound= int(x[0])  #FIRST PART OF note: 1,2,3,4
    t = int(x[1])                 #TIMES - 0,1,2,3 
    if t == 0:
        time.sleep(single_note)
    else:
        for i in range(t):
            dur = single_note/t
            sounds[sound].play()
            print(sound)
            time.sleep(dur/2)
            sounds[sound].stop()
            time.sleep(dur/2)

def stop():
     running=False
     seq=0
     bar=0
     print(running)

def reset_buttons():
    for row in range(len(buttons)):
        for col in range(len(buttons[row])):
            arr_color_value = int(s[seq.get()][bar.get()][row][col][0])
            buttons[row][col].config(bg=color_change(arr_color_value))

#ARDUINO FUNCTIONS
def arduinize_array():
    pin_map = {'1':13, 
               '2':12,
               '3':11,
               '4':10,
               '0':0}
    
    new_array = np.full((9,4,4,8), fill_value=00) 
    for seq in range(len(s)):
        for bar in range(4):
            for punchis in range(4):
                arr = []
                for note in range(4):     
                    x = s[seq][bar][punchis][note]  
                    arr.append(pin_map.get(x[0]))
                    arr.append(int(x[1]))
                new_array[seq][bar][punchis] = arr
    stringy = np.array2string(new_array, separator=', ').replace('[','{').replace(']','}')  #STRINGED new_array with [] replaced by {}
    return stringy


def convert_to_arduino():
    origFile = '/home/jb/dev/Arduino/drumkit/drumkit.ino'
    newFile = '/home/jb/dev/Arduino/python_to_arduino/python_to_arduino.ino'

    s1 = ''
    s2 = arduinize_array()
    s3 = ''
    start = 'int s[7][4][4][8] =\n'
    end = 'void setup(){\n'

    with open(origFile,'r') as f:
        lines = f.readlines()
        start_index = lines.index(start)+1
        end_index = lines.index(end) #227th line

    for i in range(0, start_index):
        s1 = s1 + lines[i]
        print(s1 + '\n')
        

    for i in range(end_index, len(lines)):
        s3 = s3 + lines[i]
        print(s3)

    full = s1+s2+';'+s3 

    with open(newFile, 'w') as ard:
        ard.write(full)
#END OF ARDUINO FUNCTIONS   

def show():
    print(s)
         
 # BPM ENTRY
bpm_input = Entry(root, textvariable=bpm)
bpm_input.grid(row=0, column=6, sticky=NE)        
     
# 4 SOUNDS RADIOBUTTONS
sound = StringVar(root,"1")

#UI STARTS
#************
#CREATE 4 RADIO BUTTONS FOR sound Stringvar
for i in range(4):
     r = Radiobutton(root, text=f's{i+1}', variable=sound, indicatoron=0, value=i+1)
     r.grid(row=0 , column=i)
for i in range(4):
    radio = Radiobutton(root)
    radio.grid(row=5, column=i)

#CREATE BUTTONS
create_buttons()

# 9 SEQS RADIOBUTTONS

for i in range(3):
    for j in range(3):
        num = i * 3 + j  # Calculate the number for the radio button (0 to 8)
        rb = Radiobutton(root, text=str(num), value=num, variable=seq, indicatoron=0, width=1, height=1, command=reset_buttons)
        rb.grid(row=i+1, column=j+5, padx=0, pady=0, sticky=N, ipadx=2, ipady=2)

# 4 BARS RADIOBUTTONS
for i in range(4):
        rb = Radiobutton(root, text=str(i), value=i, variable=bar, command=reset_buttons)
        rb.grid(row=4, column=i+5, padx=1, pady=1)


#CONTROL BUTTONS - PLAY, STOP, ARDUINIZE

play_button = Button(root, text="Play", width=but_wid, height=but_ht, command=threading.Thread(target=starts).start)
play_button.grid(row=6, column=0)

stop_button = Button(root, text = "Stop", width=but_wid, height=but_ht, command=stop)
stop_button.grid(row=6, column=1)

arduinize = Button(root, text="Arduinize!", command=convert_to_arduino, width=but_wid, height=but_ht)
arduinize.grid(row=6, column=2)

save_button = Button(root, text="Show", width=but_wid, height=but_ht, command=show)
save_button.grid(row=6, column=3)

loop_radio = Checkbutton(root, text='Loop', variable=loop)
loop_radio.grid(row=6, column=6)

root.mainloop()
