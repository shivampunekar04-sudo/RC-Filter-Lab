# Why the measured cutoff can move

A 10 kΩ resistor and 10 nF capacitor give a nominal pole at 1592 Hz. Now connect a 10 kΩ load from the output to ground. The DC output halves, and the pole doubles to 3183 Hz. Both effects matter when comparing a measurement with the ideal simulator.

From the repository root with Python 3.8 or later:

```sh
python3 loaded.py 10 10 --load 10
python3 transient.py 10 10 100 --load-kohm 10 > pulse.csv
python3 -m unittest test_sweep test_loaded test_transient
```

The model puts source resistance in series with R and the load across C. Call the series sum S. DC gain is load/(S + load). The capacitor sees S in parallel with the load when the source is set to zero. Multiply this resistance by C to find the time constant.

| Case | DC gain | Time constant | Peak for a 100 µs, 1 V pulse |
|---|---:|---:|---:|
| Unloaded | 1 | 100 µs | 0.6321 V |
| 10 kΩ load | 0.5 | 50 µs | 0.4323 V |

Plot the CSV as an XY chart using the time column in microseconds. The sample at the falling edge shows zero input and the capacitor still at its peak. The export follows discharge for five time constants. Sample spacing changes at the edge.

For a bench comparison, measure the low-frequency output first. Sweep until the output is 0.707 times that measured value. With the 10 kΩ load the target is 0.354 V for a 1 V sinusoidal input. These calculations ignore probe capacitance and component tolerances.
