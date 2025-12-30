# fig → window
# ax → graph
# ax.plot() → draw on that graph

import matplotlib.pyplot as plt
import pandas as pd

plt.ion()                          #this allows window to update without blocking program

fig,ax = plt.subplots()

x,y =[],[]

line, = ax.plot(x,y)               #Line, =Take the first (and only) element from the list and assign it to line    and ax.plot will create a new line again and again

for  i in range(20):
    x.append(i)
    y.append(i * i)

    line.set_xdata(x)
    line.set_ydata(y)

    ax.relim()                     #recalculate the limits of axes
    ax.autoscale_view()            #Automatically adjust the view 

    plt.pause(0.4)                 #Pause for 0.4 seconds

plt.ioff()                         #Turn off interective mode

plt.show()