#pragma once
#include <stdint.h>

inline uint16_t distance_mm(uint32_t width_us){
    if(width_us>25000) return 0;
    uint32_t mm=(width_us*343+1000)/2000;
    return mm>=20 && mm<=4000 ? (uint16_t)mm : 0;
}
inline uint16_t median_echo(uint16_t a,uint16_t b,uint16_t c){
    if(!a||!b||!c)return 0;
    if(a>b){uint16_t t=a;a=b;b=t;}
    if(c<a)return a;
    return c>b?b:c;
}
struct Sweep {
    int angle=15,step=3;
    void advance(){
        if(angle==165)step=-3;
        if(angle==15)step=3;
        angle+=step;
    }
};
