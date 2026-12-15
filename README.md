# digital-filter-visualizer
Python tool for designing, analyzing and visualizing digital filters 
# Digital Filter Visualizer

A Python tool that designs a Butterworth filter (low-pass, high-pass or band-pass), shows where its poles and zeros sit on the z-plane, applies it to a test signal, and plots its frequency response.

## What it does
1. Builds a test signal made of a 5 Hz sine wave and a 100 Hz sine wave.
2. Asks for a filter type and a cutoff frequency (or low and high frequencies for band-pass).
3. Designs a 4th-order Butterworth filter with SciPy.
4. Plots the pole-zero diagram, the signal before and after filtering, and the frequency response.

## How to run
Install the libraries and run the script:

    pip install numpy scipy matplotlib
    python p1_code.py

The code assumes a 1000 Hz sampling rate, so frequencies must be below 500 Hz.

## Results

### Low-pass filter
A low-pass filter lets low frequencies through and blocks high ones. In this run it keeps the 5 Hz component and removes the 100 Hz component. In the pole-zero plot the zeros sit at z = -1, the highest frequency the system can represent, and the poles sit on the low-frequency side of the unit circle. The time-domain plot shows the fast 100 Hz ripple disappearing, leaving a clean 5 Hz wave, and the frequency response is flat up to the cutoff before dropping away.

![Pole-zero plot](p1/low1.png)
![Signal before and after](p1/low2.png)
![Frequency response](p1/low3.png)

### High-pass filter
A high-pass filter does the opposite: it blocks low frequencies and lets high ones through. In this run it keeps the 100 Hz component and removes the 5 Hz component. The zeros sit at z = +1, which blocks DC and very low frequencies. The time-domain plot shows only the fast oscillation remaining, and the frequency response starts low and rises to flat after the cutoff.

![Pole-zero plot](p1/high1.png)
![Signal before and after](p1/high2.png)
![Frequency response](p1/high3.png)

### Band-pass filter
A band-pass filter keeps only the frequencies between a chosen low limit and high limit, and blocks everything outside them. SciPy doubles the order for a band-pass design, so this filter has 8 poles, with zeros at both z = -1 and z = +1. The time-domain plot shows only the chosen band left in the signal, and the frequency response shows a single band of near-zero loss with steep drops on both sides.

![Pole-zero plot](p1/band1.png)
![Signal before and after](p1/band2.png)
![Frequency response](p1/band3.png)

## What I learned
Building this showed me that a filter's behaviour is set by where its poles and zeros sit on the z-plane. I saw how the same Butterworth design gives a low-pass, high-pass or band-pass response depending on the settings, and how the frequency response explains why one tone is kept and the other disappears in the time-domain plot.

## Limitations and next steps
- The test signal is made of two sine waves, with no random noise yet.
- Inputs are not validated, so an invalid frequency causes an error.
- Planned: add random noise, report the SNR improvement in dB, validate input, and save the plots automatically.
