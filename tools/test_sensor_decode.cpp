#include "../firmware/aiot11/gotry-shield-aiot11/sensor_decode.h"
constexpr bool VerifySensorDecoding() {
 uint8_t bytes[5]={55,0,24,0,79}; uint16_t p[40]={};
 for(int i=0;i<40;++i) p[i]=(bytes[i/8]&(1<<(7-i%8)))?70:27;
 float t=0,h=0,cm=0;
 if(!aiot::DecodeDht11(p,40,t,h)||t!=24||h!=55) return false;
 if(aiot::DecodeDht11(p,39,t,h)) return false;
 p[39]=27; if(aiot::DecodeDht11(p,40,t,h)) return false;
 p[39]=70;p[0]=200;if(aiot::DecodeDht11(p,40,t,h)) return false;
 if(!aiot::EchoToCm(1000,cm)||cm<17.14f||cm>17.16f) return false;
 if(aiot::EchoToCm(0,cm)||aiot::EchoToCm(-1,cm)||aiot::EchoToCm(30000,cm)||aiot::EchoToCm(50,cm)) return false;
 return aiot::LimitChannel(255)==64 && aiot::LimitChannel(0)==0;
}
static_assert(VerifySensorDecoding(), "sensor decoding, checksum, timeout/range and brightness checks");
