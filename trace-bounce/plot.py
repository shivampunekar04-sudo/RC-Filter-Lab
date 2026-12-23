"""Plot the first 18 ns directly from the piecewise-linear vertices."""
from demo import traces
from pulse import vertices

print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 495" width="980" height="495">
<title>Receiver voltage with and without source termination</title>
<rect width="980" height="495" rx="16" fill="#101e30"/>
<g font-family="DejaVu Sans,sans-serif" fill="#e8f2ff" font-size="16">
<text x="37" y="43" font-size="26" font-weight="bold">Trace Bounce</text>
<text x="940" y="42" text-anchor="end">50 Ω open line   /   1 ns flight   /   0.4 ns rise</text>''')
for v in range(-2, 6):
    y = 350-45*v
    print(f'<path d="M80 {y}h828" stroke="#314458"/><text x="34" y="{y+5}">{v} V</text>')
for t in range(0, 19, 2):
    print(f'<text x="{80+t*46}" y="472" text-anchor="middle">{t} ns</text>')
print('<path d="M80 233h828" stroke="#fff" stroke-dasharray="4 6"/><text x="837" y="224">2.6 V</text>')
for i, ((part, e), color) in enumerate(zip(traces(8, .4), ['#ffaa66','#50edcf','#c3a1ff'])):
    pts = ' '.join(f'{80+46*t:.2f},{350-45*v:.2f}' for t,v in vertices(e,.4) if t <= 18)
    dash = 'stroke-dasharray="8 6"' if i == 2 else ''
    print(f'<text x="{80+i*290}" y="88" fill="{color}">{part} Ω series</text>')
    print(f'<polyline points="{pts}" stroke="{color}" stroke-width="3" fill="none" {dash}/>')
print('</g></svg>')
