"""Render the demo CSV as a standalone SVG on stdout."""
import csv
from math import log
from pathlib import Path

with Path('nominal.csv').open() as stream:
    rows = list(csv.reader(stream))[1:]


def x(f):
    return 90+800*log(f)/log(30)


print('''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="530" viewBox="0 0 960 530">
<title>Rail Peak, simulated PCB supply impedance</title>
<rect width="960" height="530" rx="16" fill="#101e30"/>
<g font-family="DejaVu Sans,sans-serif" fill="#edf6ff" font-size="16">
<text x="36" y="45" font-size="27" font-weight="bold">Rail Peak</text>
<text x="894" y="44" text-anchor="end">Simulated impedance magnitude (mΩ)</text>''')
for v in range(0,701,100):
    y = 460-v/2
    print(f'<path d="M90 {y}h800" stroke="#34475c"/><text x="42" y="{y+6}">{v}</text>')
for f in (1,2,3,5,10,15,20,30):
    print(f'<text x="{x(f)}" y="487" text-anchor="middle">{f}</text>')
print('<text x="490" y="516" text-anchor="middle">Frequency (MHz, logarithmic)</text>')
for k,(label,col) in enumerate(zip(('1 µF alone','1 µF + 100 nF','Pair with 330 mΩ damping'),
                                   ('#c5b9ff','#ffa557','#53edcc')),1):
    pts = ' '.join(f'{x(float(row[0])):.1f},{460-float(row[k])/2:.2f}' for row in rows)
    print(f'<text x="{90+255*(k-1)}" y="82" fill="{col}">{label}</text>')
    print(f'<polyline points="{pts}" stroke="{col}" stroke-width="3" fill="none"/>')
print('</g></svg>')
