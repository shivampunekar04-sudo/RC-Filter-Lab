# Rail Peak

Can adding a 100 nF capacitor make a PCB supply noisier? In this model it creates a sharp impedance peak at **11.07 MHz**. A small resistor in series with that capacitor reduces the peak, at the cost of higher impedance near 30 MHz.

![Three simulated decoupling networks over 1 to 30 MHz](rail.svg)

## Run the lab

From this directory use Python 3.9+ and the standard library. No packages or board are needed.

```sh
python3 demo.py > fresh.csv
python3 optimize.py
python3 -m unittest -v
python3 plot.py > chart.svg
```

The demo writes a 601-point sweep to standard output and the summary to standard error. The plot reads the checked-in [nominal.csv](nominal.csv). Replace that file with the new sweep to visualize changes to component values. The tests check against the original fixtures.

## Example

A 100 mA **peak sinusoidal** load is swept over 1–30 MHz. Each row reports the largest nominal magnitude in that band. The rows can peak at different frequencies.

| Network | Frequency | Impedance | Ripple amplitude |
|---|---:|---:|---:|
| Bulk only | 30 MHz | 319.38 mΩ | 31.94 mV |
| Bulk plus local | 11.0706 MHz | 670.52 mΩ | 67.05 mV |
| Add 330 mΩ in series with local | 30 MHz | 217.17 mΩ | 21.72 mV |

Try `python3 demo.py --ma 50 > half.csv`. Predict which values halve and why the peak frequencies stay put.

## Circuit model

The load pin sees three parallel paths to AC ground. Each row lists the series elements in one path. The supply is an ideal AC ground behind its feed impedance.

| Path | Resistance | Total loop inductance | Effective capacitance |
|---|---:|---:|---:|
| Feed | 40 mΩ | 12 nH | — |
| Bulk | 12 mΩ | 2 nH | 1 µF |
| Local | 8 mΩ plus damping | 0.5 nH | 100 nF |

Each capacitor branch has impedance R + j(ωL − 1/(ωC)). The feed omits the capacitive term. Sum branch admittances, then invert to get the rail impedance. Multiply its magnitude by the sinusoidal current amplitude to obtain the voltage amplitude.

Above its series resonance the bulk branch looks inductive. The smaller capacitor still looks capacitive near 11 MHz. Their reactive currents partly cancel at the pin, making the combined admittance small. Added series loss reduces this antiresonance. Keep the damping resistor in the local capacitor branch, outside the DC supply path.

## Design search and checks

[Corner results](corners.csv) rank 14 choices by the largest peak among eight endpoint combinations. Each capacitance varies independently by ±20% and local loop inductance by ±40%. The undamped worst case is 969.24 mΩ. The best listed resistor, 330 mΩ, gives 246.27 mΩ. The corner search does not guarantee a continuous optimum.

The solver refines the highest interior grid point by narrowing its adjacent log-frequency interval. Endpoints remain candidates. Extremely narrow peaks could be missed. The tests compare every case with a 6,001-point sweep and check complex impedance with the expanded three-branch parallel formula. Both calculations share the same circuit assumptions.

This is a linear lumped simulation. There are no bench measurements, layout extraction, distributed planes, mutual inductance, active regulator dynamics or voltage-dependent capacitor curves. Component values are illustrative. Re-evaluate with the actual stackup, component models and load spectrum before choosing parts.
