#version 330
in vec4 seed;
out vec2 v;
out vec4 tint;
uniform vec4 clock,cam;
uniform int shot,kind;
const float tau=6.28318531;
const vec2 ar=vec2(1.7777778,1.);
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec2 project(vec2 p){return rot(-cam.w)*((p-cam.xy)*ar)*cam.z;}
void main(){
    float t=clock.x,s=clock.y;
    vec4 a=seed;
    float f=tau*a.x, z=.27+1.75*a.w;
    v=vec2(float(gl_VertexID/2),float(gl_VertexID%2))*2.-1.;
    vec2 p=vec2(0.),d=vec2(0.);
    vec3 gold=vec3(1.,.76,.383);
    tint=vec4(gold,1.);
    if(kind==0){
        // Slow eddies, more defocus for near-lens dust.
        p=vec2(fract(a.x+.023*s/z),fract(a.y-.033*s/z))-.5;
        p+=.014*vec2(sin(1.5*s+6.*a.z),cos(s*a.z+f));
        p*=ar;
        d=v*(.00085+.0012*a.z)/z*(z<.38?2.8:1.);
        tint=vec4(mix(gold,vec3(.98,.91,.72),a.z),(.16+.13*sin(3.*s+18.*a.z))*(z<.38?.16:1.));
    }else if(kind==1){
        float storm=shot==13?1.:0.;
        float speed=(1.07+storm*.98)/z;
        p=(fract(a.xy+vec2(-.045-storm*.113,1.)*speed*t)-.5)*ar;
        d=rot(.08+storm*.2)*v*vec2(.00041+.00037*a.w,.016+.018*storm)/z;
        tint=vec4(.8,.895,.98,(.08+.29*a.z)*min(z,1.));
        if(shot==1)tint.a*=1.-smoothstep(-.3,.09,p.y);
    }else if(kind==2||kind==3){
        // The normal of each petal tumbles as it descends.
        bool petal=kind==2;
        float gust=sin(t*1.68+5.*a.w);
        vec2 drift=vec2((petal?-.129:.055)*t+.031*gust,(petal?.135:.176)*t+.019*cos(4.*t+f));
        p=(fract(a.xy+drift/z)-.5)*ar*1.12;
        float angle=t*(1.3+2.*a.z)+f;
        float width=(petal?.0075:.0032)/z*(.6+a.z);
        d=rot(angle+.8*gust)*(v*vec2(width,width*(petal?.24+.44*abs(cos(1.67*angle)):.9)));
        vec3 col=petal?mix(vec3(.93,.51,.44),vec3(1.,.94,.84),a.w):vec3(.94,.965,1.);
        tint=vec4(col,(petal?.7:.81)*min(1.,z)*(z<.39?.42:1.));
        if(shot==23)tint.a*=1.-smoothstep(-.03,.39,p.x);
    }else if(kind==4){
        // Flight in a vertical plane. Individual grains roll around two axes.
        float h=fract(a.y+t*(.54+.29*a.w));
        float dx=2.*a.x-1.;
        vec2 src=vec2(.321,.785);
        vec2 travel=vec2((.21*dx+.038)*h, -(2.32+1.37*a.z)*h+3.18*h*h);
        if(shot==17){src=vec2(.51,.59);travel=vec2((.51*dx-.25)*h,-1.37*a.z*h+1.96*h*h);}
        if(shot==24){src=vec2(.394,.326);travel=vec2(-.044*h+dx*(.024+.033*h),.77*h*h);}
        p=project(src+travel);
        float pitch=h*8.+f;
        vec3 e=normalize(vec3(cos(pitch),sin(pitch),.69*sin(f+11.*h)));
        vec3 minor=vec3(-sin(pitch),cos(pitch),0.);
        float g=shot==24?.008:.0045;
        d=(e.xy*v.x+minor.xy*v.y*.39)*g*cam.z/(.68+.9*a.w);
        vec3 husk=shot==24?vec3(1.,.94,.79):mix(vec3(.68,.361,.117),gold,a.z);
        tint=vec4(husk*(.85+.26*abs(e.z)),.88*smoothstep(.0,.09,h)*(1.-smoothstep(shot==24?.635:.599,.724,h)));
    }else if(kind==5){
        vec2 home=vec2(.057+.59*a.x,.19+.62*a.y);
        float pulse=pow(.5+.5*cos(4.8*t+13.*a.z),3.);
        p=project(home+vec2(.054*sin(1.73*t+f)+.018*t,.084*cos(1.24*t+5.*a.w)-.035*t)/z);
        d=v*.014/z;
        tint=vec4(vec3(1.,.88,.27),(.067+.91*pulse)*(.36+.59*a.w));
    }else{
        // Ballistic droplets thrown up by impact in the vat, river or paddy.
        float h=fract(a.y+t*(1.6+.71*a.w));
        vec2 src=shot==9?vec2(.48+.44*a.z,.842):(shot==3?vec2(.513,.852):vec2(.476,.778));
        float g=shot==9?.75:.32;
        vec2 flow=vec2((a.x-.5)*.36*h,-g*h*(1.-h)*a.z);
        p=project(src+flow);
        d=v*vec2(.0013,.0028)/z;
        tint=vec4(.84,.94,1.,.57*sin(h*3.14159)*a.w);
    }
    tint.a*=clock.w;
    gl_Position=vec4(2.*(p+d)/ar,0.,1.);
}
