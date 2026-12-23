# Trace Bounce

Can one pulse look like two clock edges? On this simulated PCB trace, the receiver voltage rises above 2.6 V, falls below it and crosses it again. A 33 Ω resistor at the driver removes the second rising crossing in the nominal model.

![Receiver voltage for three series resistors](bounce.svg)

## Run

Use Python 3.9+ with the standard library. Open a terminal in this directory.

```sh
python3 demo.py > sample.csv
python3 select_r.py
python3 -m unittest -v
python3 plot.py > plot.svg
```

The demo sends a 3.3 V pulse with 8 ns between the starts of its edges. Both ramps take 0.4 ns. The line has 50 Ω characteristic impedance, 1 ns one-way delay and an open receiver. The driver has 15 Ω output resistance before adding a series part.

| Added resistance | Minimum | Maximum | Rising crossings at 2.6 V |
|---|---:|---:|---:|
| 0 Ω | −1.628 V | 5.077 V | 2 |
| 33 Ω | −0.067 V | 3.367 V | 1 |
| 35 Ω | 0 V | 3.300 V | 1 |

The summary goes to stderr. [waveform.csv](waveform.csv) samples every 50 ps. The summary uses ramp endpoints and interpolation so a crossing between samples is counted.

## Why does it overshoot?

The first wave launches at 3.3 × 50 / (15 + 50) = 2.538 V. An open end reflects it with the same polarity, doubling the voltage. The return sees a source reflection coefficient of (15 − 50) / (15 + 50). The resulting negative wave reaches the receiver at 3 ns. Adding 35 Ω makes the total source resistance 50 Ω and absorbs that return.

[line.py](line.py) multiplies each successive load increment by the product of the two reflection coefficients. [pulse.py](pulse.py) subtracts a delayed copy to model the falling edge. Each edge uses 24 arrivals. This covers the plotted interval exactly for the example. Increase the count for long captures, especially near total reflection.

## Choose a part

[The sweep](corners.csv) ranks eleven candidate values including a bypass. It checks all eight endpoint combinations of 12–18 Ω driver resistance, 45–55 Ω line impedance and ±1% resistor tolerance. The criterion is worst absolute first-plateau error from 3.3 V for a fast step into an open end. The first voltage increases with line impedance and decreases with total series resistance, so the endpoints bound this metric. The best listed choice is 33 Ω with a 3.083–3.642 V range. The ideal nominal 35 Ω is a separate comparison outside the list.

## Check the model

[reference.py](reference.py) solves both end voltages by current balance using two delay queues. The tests compare 300 samples each for 144 configurations including shorts, matched loads and opens. They also check analytic limits and regenerate both CSV files.

Try `python3 demo.py --rise 3 > slow.csv`. The bare trace now crosses the threshold just once. Why does spreading the edge over more than a round trip change the peak?

This is a lossless line simulation. Real pin capacitance, clamps, losses, vias and receiver hysteresis can change the result. A threshold crossing alone does not establish that a digital input registered an edge. No board was fabricated or measured.
