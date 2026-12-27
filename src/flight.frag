#version 330
in vec2 v;
in vec4 tint;
out vec4 color;
uniform int kind;
void main(){
    float d=dot(v,v);
    color=tint;
    if(kind==2){
        color.a*=1.-smoothstep(.63,1.,length(vec2(v.x,v.y+.34*v.x*v.x)));
        color.rgb*=.9+.1*v.y;
    }else if(kind==4){
        color.a*=1.-smoothstep(.58,1.,d);
        color.rgb*=.94+.21*v.y;
    }else if(kind==5){
        color.a*=.24*exp(-4.6*d)+1.12*exp(-62.*d);
    }else color.a*=max(0.,exp(-3.34*d)-.029);
}
