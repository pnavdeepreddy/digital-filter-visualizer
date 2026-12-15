#importing different modules

import matplotlib.pyplot as plt
import numpy as np
from scipy import signal 

#creating a signal(noisy)

t=np.linspace(0,1,1000)
A1=1
A2=1
sig1 = (A1*np.sin(2*np.pi*5*t))+(A2*np.sin(2*np.pi*100*t))

#creating a filter & transfer function and assigning zero and pole values

filter_type=input('Enter Type Of Filter(low/high/band):')
if (filter_type == 'band'):
    low_hz=int(input("Enter Low Frequency:"))
    high_hz=int(input("Enter High Frequency:"))
    low_norm=low_hz/500
    high_norm=high_hz/500
    b,a = signal.butter(4, [low_norm,high_norm], btype= 'band')
else:
    cutoff=int(input("Enter Cutoff Frequency For Filter:"))
    nfrq=cutoff/500
    b,a = signal.butter(4, nfrq, btype= filter_type)
z,p,k=signal.tf2zpk(b,a)

#representing the filer graphically

theeta=np.linspace(0, 2*np.pi,100)
plt.plot(np.cos(theeta), np.sin(theeta), 'k--' )
plt.plot(p.real, p.imag,'x', label='poles')
plt.plot(z.real, z.imag, 'o', label="zeroes")
plt.legend()
plt.axis('equal')
plt.show()

#plotting the noisy and the cleaned out signal both

filt_sig = signal.lfilter(b, a, sig1)
plt.subplot(2, 1, 1)
plt.plot(t, sig1)
plt.title('Original Signal')
plt.xlabel('Time')
plt.ylabel('Amplitude')

plt.subplot(2, 1, 2)
plt.plot(t, filt_sig, color='orange')
plt.title('Filtered Signal')
plt.xlabel('Time')
plt.ylabel('Amplitude')

plt.tight_layout()
plt.show()
#plotting magnitude vs frequency graph

w,h=signal.freqz(b,a)
frequencies=w * (1000/(2*np.pi))
plt.plot(frequencies,abs(h))
plt.xlabel("Frequency")
plt.ylabel("Magnitude")
plt.title("Frequence Response of Given Filter")
plt.show()
