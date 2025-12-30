import pandas as pd
# import numpy as np
import matplotlib.pyplot as plt

dates = pd.date_range("2019-01-01",periods=5,freq="D")
prices = [100,102,101,105,107]

fig ,ax = plt.subplots()
ax.plot(dates,prices)   

fig.autofmt_xdate()

plt.show()