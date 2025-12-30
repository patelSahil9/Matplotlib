import matplotlib.pyplot as plt
import pandas as pd

prices=[100,102,101,105,107]
ema =[]
alpha = 0.3       #alpha controls how much importance you give to the latest price

for p in prices:
    if not ema:
        ema.append(p)
    else:
        ema.append(alpha*p + (1-alpha)*ema[-1])

print(ema)


x=range(len(prices))

fig,ax = plt.subplots()
ax.plot(x,prices,label='Price')
ax.plot(x,prices,linestyle='--',label='EMA')

ax.legend()
plt.show()