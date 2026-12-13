#include <Arduino.h>
#include <Servo.h>
Servo axis;
int angle=15, increment=3;
uint16_t sequence=0;
uint16_t sample(){
    digitalWrite(4,HIGH); delayMicroseconds(10); digitalWrite(4,LOW);
    unsigned long width=pulseIn(2,HIGH,25000);
    unsigned long mm=(width*343+1000)/2000;
    return mm>=20 && mm<=4000 ? mm:0;
}
void setup(){
    Serial.begin(115200);
    pinMode(4,OUTPUT); pinMode(2,INPUT);
    axis.attach(9,1000,2000);
    axis.write(angle); delay(650);
}
void loop(){
    axis.write(angle); delay(50);
    uint16_t a[3];
    for(int i=0;i<3;i++){
        a[i]=sample();
        delay(65);
    }
    for(int i=0;i<2;i++)for(int j=i+1;j<3;j++)
        if(a[i]>a[j]){uint16_t t=a[i]; a[i]=a[j]; a[j]=t;}
    int mm=a[0]?a[1]:0;
    char body[48];
    snprintf(body,sizeof body,"E1,%u,%lu,%d,%d",sequence++,millis(),angle,mm);
    byte checksum=0;
    for(char *p=body;*p;p++)checksum^=*p;
    Serial.print(body);Serial.print('*');
    if(checksum<16)Serial.print('0');
    Serial.println(checksum,HEX);
    if(angle==165)increment=-3;
    if(angle==15)increment=3;
    angle+=increment;
}
