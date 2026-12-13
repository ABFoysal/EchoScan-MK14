"""Run with COM port or --demo for synthetic replay."""
import sys, math, functools, operator
from collections import deque
import matplotlib.pyplot as plt

def decode(line):
    body,crc=line.strip().rsplit(b'*',1)
    if len(crc)!=2 or functools.reduce(operator.xor,body,0)!=int(crc,16):
        raise ValueError('checksum')
    version,s,t,a,d=body.split(b',')
    s,t,a,d=map(int,(s,t,a,d))
    if version!=b'E1' or not (0<=s<=65535 and 0<=t<2**32 and 15<=a<=165 and a%3==0 and (d==0 or 20<=d<=4000)):
        raise ValueError('frame')
    return s,t,a,d

def demo():
    for i,a in enumerate(range(15,166,3)):
        b=f'E1,{i},{i*260},{a},{int(1200+450*math.sin(a/14))}'.encode()
        yield b+b'*'+b'%02X'%functools.reduce(operator.xor,b,0)

def run(port):
    simulated=port=='--demo'
    if simulated:
        lines=list(demo())
        assert decode(lines[-1])[2]==165
        try: decode(lines[0].replace(b'E1',b'E2'))
        except ValueError: pass
        else: raise AssertionError
    else:
        import serial
        stream=serial.Serial(port,115200,timeout=.4)
        lines=iter(stream.readline,None)
    fig,ax=plt.subplots(figsize=(10,6),subplot_kw={'projection':'polar'})
    ax.set_thetalim(0,math.pi)
    ax.set_ylim(0,4)
    ax.set_facecolor('#102638')
    ax.grid(color='#538193')
    dots,=ax.plot([],[],'o',color='#46edc4',ms=5)
    beam,=ax.plot([],[],color='#ffac51')
    points=deque(maxlen=51)
    for line in lines:
        if not plt.fignum_exists(fig.number): break
        try: s,t,a,d=decode(line)
        except ValueError:
            if simulated: raise
            plt.pause(.01)
            continue
        points.append((math.radians(a),d/1000 if d else float('nan')))
        dots.set_data(*zip(*points))
        beam.set_data([math.radians(a)]*2,[0,4])
        ax.set_title('EchoScan-MK14  /  '+('Synthetic sweep' if simulated else port)+f'   /   #{s}   /   metres')
        if not simulated: plt.pause(.01)
    if simulated: fig.savefig('demo.png',dpi=150)
    else: stream.close()
if __name__=='__main__': run(sys.argv[1])
