#include <Arduino.h>
#include <Servo.h>
#include "scan.h"
Servo axis;
Sweep sweep;
uint16_t sequence=0;
uint16_t sample(){
    digitalWrite(4,HIGH); delayMicroseconds(10); digitalWrite(4,LOW);
    unsigned long width=pulseIn(2,HIGH,25000);
    return distance_mm(width);
}
void setup(){
    Serial.begin(115200);
    pinMode(4,OUTPUT); pinMode(2,INPUT);
    axis.attach(9,1000,2000);
    axis.write(sweep.angle); delay(650);
}
void loop(){
    axis.write(sweep.angle); delay(50);
    uint16_t a[3];
    for(int i=0;i<3;i++){
        a[i]=sample();
        delay(65);
    }
    int mm=median_echo(a[0],a[1],a[2]);
    char body[48];
    snprintf(body,sizeof body,"E1,%u,%lu,%d,%d",sequence++,millis(),sweep.angle,mm);
    byte checksum=0;
    for(char *p=body;*p;p++)checksum^=*p;
    Serial.print(body);Serial.print('*');
    if(checksum<16)Serial.print('0');
    Serial.println(checksum,HEX);
    sweep.advance();
}
