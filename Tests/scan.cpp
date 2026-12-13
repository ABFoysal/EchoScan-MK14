#include "../Firmware/src/scan.h"
#include <assert.h>
#include <stdio.h>
int main(){
    assert(distance_mm(0)==0 && distance_mm(100)==0);
    assert(distance_mm(2000)==343 && distance_mm(25001)==0);
    assert(!median_echo(300,0,400));
    for(int a=1;a<=3;a++)for(int b=1;b<=3;b++)for(int c=1;c<=3;c++)
        if(a!=b && b!=c && a!=c)assert(median_echo(a,b,c)==2);
    Sweep s;
    for(int i=0;i<=200;i++){
        int phase=i%100;
        assert(s.angle==15+3*(phase<=50?phase:100-phase));
        s.advance();
    }
    puts("PASS distance limits, median permutations and two scan cycles");
}
