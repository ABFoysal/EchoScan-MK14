"""Run with COM port or --demo for synthetic replay."""
import sys, math, functools, operator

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

class Scan:
    """Keep exactly one observation per angle until the next visit."""
    def __init__(self):
        self.ranges={}
        self.previous=None

    def accept(self,seq,ms,angle,distance):
        if self.previous is not None:
            last,stamp=self.previous
            if (seq-last)%65536!=1 or (ms-stamp)%2**32>1000:
                self.ranges.clear()
        self.previous=seq,ms
        if distance:self.ranges[angle]=distance
        else:self.ranges.pop(angle,None)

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
    view=Scan()
    for line in lines:
        if not plt.fignum_exists(fig.number): break
        try: s,t,a,d=decode(line)
        except ValueError:
            if simulated: raise
            plt.pause(.01)
            continue
        view.accept(s,t,a,d)
        dots.set_data([math.radians(x) for x in view.ranges],
                      [v/1000 for v in view.ranges.values()])
        beam.set_data([math.radians(a)]*2,[0,4])
        ax.set_title('EchoScan-MK14  /  '+('Synthetic sweep' if simulated else port)+f'   /   #{s}   /   metres')
        if not simulated: plt.pause(.01)
    if simulated: fig.savefig('Results/demo.png',dpi=150)
    else: stream.close()
if __name__=='__main__': run(sys.argv[1])
