# RC Filter Lab

Choose a resistor for a target cutoff, inspect the frequency response of a passive RC filter and export the results for a lab report.

## Try the simulator

Download [index.html](index.html) and open it in a browser. It runs offline. Set **10 kΩ** and **10 nF**, then move the probe to the middle of the slider. Switch between low-pass and high-pass. The amplitude stays at 0.7071 V RMS for a 1 V RMS input at cutoff, but the phase changes by 90°.

| Filter | Series component | Component from output to ground | Gain at cutoff | Phase at cutoff |
| --- | --- | --- | --- | --- |
| Low-pass | R | C | −3.01 dB | −45° |
| High-pass | C | R | −3.01 dB | +45° |

The slider covers 0.01 to 100 times the cutoff on a logarithmic scale. With R in ohms and C in farads, the cutoff in Hz is **1 / (2πRC)**. Double R and the cutoff halves.

## Design for a 1.5 kHz target

The optional command-line tools use Python 3.8+ with the standard library. Run these commands from the project directory.

```sh
python3 design.py 1500 10 --r-tol 5 --c-tol 10
```

For a 10 nF capacitor, the E12 resistor that minimizes absolute cutoff error is **10 kΩ**. The nominal cutoff is **1591.55 Hz** (+6.10%). With ±5% resistance and ±10% capacitance, the cutoff can range from **1377.96 to 1861.46 Hz**. The largest R and C produce the lowest cutoff. Try tighter tolerances and compare the bounds.

## Export a sweep

```sh
python3 sweep.py 10 10 > response.csv
```

The arguments are resistance in kΩ and capacitance in nF. Plot the gain columns against frequency with a logarithmic horizontal axis. The file includes 401 frequencies and the phase of each output in degrees. The script evaluates the voltage divider using capacitor impedance Zc = 1/(j2πfC). The two transfer functions are Zc/(R+Zc) and R/(R+Zc).

## Run the checks

```sh
python3 -m unittest -v test_design
node test_lab.js
```

The Python tests cover E12 selection and tolerance limits. The Node.js test runs the embedded calculator with simulated inputs, checks the cutoff readings and verifies that the squared magnitudes of both filters sum to one throughout the sweep.

These are ideal circuit calculations. Source resistance, load impedance and component parasitics can change measured results.


## Fast PCB edges

[Trace Bounce](trace-bounce/) explores propagation delay and reflections. Compare an unterminated line with two source resistors and count receiver threshold crossings.


## PCB supply impedance

[Rail Peak](rail-peak/) shows how two decoupling capacitors create an antiresonance and compares damping choices across eight component corners. Run `cd rail-peak && python3 demo.py > sweep.csv`.
