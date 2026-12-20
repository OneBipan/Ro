import numpy as np
from scipy.interpolate import PchipInterpolator
import json
T0,G0=json.load(open('timeline.json',encoding='utf8'))
fps=60
N=7800
end=N/fps
back=[0,13.56,23.24,33.04,46.87,59.86,65.64,80.64,94.62,101.08,113.67,119.92,129.42,T0]
dest=[0,12.3,21.7,31.3,44.45,57.2,62.88,77.15,90.38,96.59,108.56,114.64,123.89,end]
to_new=PchipInterpolator(back,dest)
to_old=PchipInterpolator(dest,back)
def new(t):return float(to_new(t))
def old(t):return float(to_old(t))
