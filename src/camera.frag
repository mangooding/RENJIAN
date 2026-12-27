#version 330
// Lens coordinates are measured downwards from the upper left of each plate.
in vec2 uv;
out vec4 color;
uniform int k;
uniform vec4 cam,future,clock;
uniform float blendTime;
uniform sampler2D sheet,after,noiseMap;
const vec2 ar=vec2(1.7777778,1.);
const vec3 honey=vec3(1.,.704,.344);
const vec3 moon=vec3(.712,.866,1.);
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float n(vec2 p){return texture(noiseMap,p).r;}
float sq(float x){return x*x;}
float bell(float x){return exp(-x*x);}
float dist2(vec2 p){return dot(p*ar,p*ar);}
vec2 lens(vec2 p,vec4 pos){return pos.xy+rot(pos.w)*((p-.5)*ar)/pos.z/ar;}
float luma(vec3 c){return dot(c,vec3(.24,.67,.09));}
// Successive wavefronts seen at a grazing angle on the water.
float rings(vec2 q, vec2 source, float t,float ratio,float speed){
    vec2 p=(q-source)*vec2(1.77778,ratio);
    float r=length(p),delta=r-t*speed;
    float x=fract(delta/.21+.5)-.5;
    return (bell(x*13.)-.64*bell((x-.071)*14.))*smoothstep(.046,.149,r)*bell(r*2.38);
}
vec3 lit(sampler2D film, int shot, vec2 q, float t,float s,float a,float b){
    vec3 c=texture(film,q).rgb;
    float y=luma(c);
    float high=smoothstep(.42,.94,y);
    float veil=smoothstep(.24,.94,a*.64+b*.36);
    float shimmer=sq(sq(.69*b+.31*a));
    vec3 sky=mix(moon,vec3(1.,.895,.74),smoothstep(.00,.48,c.r-c.b));
    if(shot==1||shot==8||shot==14||shot==15){
        vec2 glint=shot==1?vec2(.41,.6):vec2(.515,.293);
        c+=honey*high*(.061+.15*shimmer);
        if(shot==1||shot==8)c+=vec3(1.,.9,.72)*exp(-846.*dist2(q-glint))*(.15+.42*bell((t-1.42)*3.));
    }
    if(shot==2||shot==4||shot==6||shot==11||shot==13||shot==16||shot==21||shot==22){
        float valley=bell(3.45*(q.y-.488));
        c=mix(c,sky,.225*valley*veil);
    }
    if(shot==3||shot==4||shot==7||shot==9||shot==10||shot==13||shot==22){
        vec2 wave=q*vec2(.74,5.5);
        float ripple=texture(noiseMap,wave+vec2(.164*t,-.43*t)).g;
        float water=smoothstep(.70,.86,q.y);
        if(shot==7)water=1.-smoothstep(.34,.49,sqrt(dist2(q-.5)));
        if(shot==22)water=smoothstep(.533,.78,q.y);
        float r=0.;
        if(shot==3){
            r=rings(q,vec2(.512,.852),t,6.2,.26);
            float tau=fract((t+.26)/.81);
            vec2 drop=q-vec2(.52,.509+.338*tau*tau);
            float droplet=exp(-sq(drop.x/.004)-sq(drop.y/(.006+.021*tau)));
            c=mix(c,vec3(.85,.95,1.),.62*droplet);
        }
        if(shot==7)r=rings(q,vec2(.54,.43),t,1.4,.102);
        if(shot==10)r=rings(q,vec2(.476,.778),t,4.3,.147);
        if(shot==22)r=rings(q,vec2(.50,.714),t,3.,.096);
        c+=sky*water*((.291*high+.048)*sq(ripple)+.125*shimmer+.145*r);
    }
    if(shot==4||shot==13){
        float flash=bell(16.*(t-.58))+.35*bell(30.*(t-.722))+.36*bell(18.*(t-1.75));
        c+=vec3(.67,.797,1.)*flash*(.18+.46*high)*(1.-smoothstep(.24,.97,q.y));
    }
    if(shot==5||shot==8||shot==9||shot==11||shot==14||shot==15||shot==16||shot==17||shot==18||shot==19||shot==20||shot==24){
        // Passing light sweeps across the fields and the barn.
        float ray=n(vec2((q.x-.58)*.88+q.y*(shot==20?-.54:.45)-.077*t,.073*s));
        c+=sky*(1.-c)*(.185*sq(ray)+.14*shimmer)*smoothstep(.01,.69,y);
        c*=.96+.082*b;
        if(shot==9)c+=honey*(.155+.066*cos(8.*t))*exp(-13.*dist2(q-vec2(.795,.129)));
    }
    if(shot==12||shot==22||shot==23||shot==25||shot==26||shot==27){
        float fire=.61+.185*sin(5.18*t)+.092*sin(11.46*t)+.30*a;
        vec2 p=shot==12?vec2(.43,.31):(shot==22?vec2(.525,.666):vec2(.372,.523));
        if(shot==25||shot==26)p=vec2(.51,.23);
        if(shot==27)p=vec2(.502,.345);
        float rr=dist2(q-p);
        c+=honey*fire*(.083*high*max(0.,c.r-c.b)+.13*exp(-26.*rr));
        if(shot==27){
            c+=vec3(1.,.242,.062)*fire*(.18*exp(-1431.*rr)+.56*exp(-17000.*rr));
            float h=p.y-q.y;
            float phi=2.7*t-17.*h;
            float offset=q.x-p.x+(.06+.052*a)*h*sin(phi)+.035*h*sin(2.8*phi+2.*b);
            float stream=bell(offset/(.0019+.03*max(h,0.)))*smoothstep(.0,.105,h);
            c+=moon*(.056+.165*a)*stream*(1.-smoothstep(.15,.378,h));
        }
        if(shot>=25){
            // Independently rising hot and cooling vapour above each bowl.
            vec2 center=shot==25?vec2(.51,.435):(shot==26?vec2(.432,.609):vec2(.501,.621));
            vec2 r=vec2(q.x-center.x,center.y-q.y);
            float width=shot==25?.24:.075;
            float vapour=n(q*vec2(2.53,1.36)+vec2(.05*sin(3.*t+r.y*5.),t*.22));
            float wisps=n(q*vec2(1.43,.88)+vec2(-.042*t,.174*t));
            float cloud=smoothstep(.0,.08,r.y)*(1.-smoothstep(.14,.50,r.y))*bell((r.x+.029*sin(2.4*t+r.y*6.))/(width+.08*max(0.,r.y)));
            c=mix(c,vec3(1.,.933,.81),(shot==27?.086:.189)*cloud*smoothstep(.15,.9,.49*vapour+.51*wisps));
        }
    }
    c+=sky*(.044*shimmer+.02*a)*high;
    return c;
}
void main(){
    float u=clock.x,t=clock.y,s=clock.z;
    vec2 q=lens(uv,cam),w=(uv-.5)*ar;
    float a=n(w*.47+vec2(.052*s,.016*t));
    float b=n(w*vec2(.88,1.38)+vec2(-.049*s,.032*t));
    float edge=dot(w,w);
    vec3 c=lit(sheet,k,q,t,s,a,b);
    float duration=(k==1||k>=26)?4.5:3.;
    float remain=(1.-u)*(duration-1./24.);
    if(blendTime>0.&&remain<blendTime){
        float amount=1.-smoothstep(0.,blendTime,remain);
        float field=clamp(.49*a+.24*b+.27*(1.-edge),0.,1.);
        float f=smoothstep(0.,1.,amount*1.74+.74*field-.74);
        vec3 next=texture(after,lens(uv,future)).rgb;
        c=mix(c,next,f);
        if(k==4||k==13||k==19||k==25)c+=vec3(1.,.918,.79)*(.62*f*(1.-f));
    }
    c*=1.022-.214*edge;
    if(k>=2&&k<=25)c*=1.-.36*bell((uv.x-.068)*10.04)*bell((uv.y-.334)*4.5);
    if(k==1)c*=1.-.28*bell((uv.y-.86)*5.);
    float grain=texture(noiseMap,gl_FragCoord.xy/1024.+fract(s*vec2(.7253,.4112))).b;
    color=vec4(clamp(c+(grain-.5)*.014,0.,1.)*clock.w,1.);
}
