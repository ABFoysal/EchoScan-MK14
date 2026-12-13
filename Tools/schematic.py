"""Render a module schematic from a pin/net list and export the BOM."""
from pathlib import Path
import csv
root=Path(__file__).resolve().parents[1]
parts=[
("U1","Uno R3 USB powered","5V:VCC GND:GND D4:TRIG D2:ECHO D9:PWM"),
("U2","HC-SR04","VCC:VCC GND:GND TRIG:TRIG ECHO:ECHO"),
("M1","SG90","Red:VS Brown:GND Orange:PWM"),
("J1","5 V 2 A input","+:VS -:GND"),
("C1","470 uF 10 V","+:VS -:GND"),
("C2","100 nF","1:VS 2:GND"),
("C3","100 nF","1:VCC 2:GND")]
def render(title,parts):
    with (root/'Hardware/bom.csv').open('w',newline='') as f:
        csv.writer(f).writerows([['Ref','Part','Pin:net']]+parts)
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="960" font-family="Segoe UI, sans-serif" fill="#18334a"><rect width="100%" height="100%" fill="#f5f8fb"/>',
       f'<text x="32" y="48" font-size="30" font-weight="bold">{title} / Electrical schematic</text>',
       '<text x="32" y="80">REV A    |    Matching labels connect electrically. All grounds common.</text>']
    heights=[110]*3
    nets=[]
    for ref,name,pins in parts:
        col=heights.index(min(heights))
        x,y=30+390*col,heights[col]
        h=55+23*len(pins.split())
        heights[col]+=h+14
        s.append(f'<rect x="{x}" y="{y}" width="244" height="{h}" rx="5" fill="white" stroke="#7894aa"/><text x="{x+10}" y="{y+26}" font-weight="bold">{ref}   {name}</text>')
        for i,p in enumerate(pins.split()):
            pin,n=p.split(':')
            nets.append(n)
            k=y+52+23*i
            s.append(f'<text x="{x+230}" y="{k}" text-anchor="end">{pin}</text><path d="M{x+244} {k-5}h34" stroke="#00796c" stroke-width="2"/><text fill="#00796c" x="{x+282}" y="{k}">{n}</text>')
    assert all(nets.count(n)>1 for n in nets)
    (root/'Hardware/schematic.svg').write_text(''.join(s+['</svg>']).replace('960"',f'{max(heights)+10}"',1))
if __name__=='__main__': render('EchoScan-MK14',parts)

