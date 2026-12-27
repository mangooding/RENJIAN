"""Deterministic projection of rain, hulls, blossom, pollen, sparks and snow."""
from pathlib import Path
import moderngl as gl
import numpy as np
from edit import pose, fades, timeline, FPS
P=Path(__file__).resolve().parent

class Swarm:
    def __init__(self,c):
        self.c=c
        self.p=c.program(vertex_shader=(P/'flight.vert').read_text('utf8'),
                         fragment_shader=(P/'flight.frag').read_text('utf8'))
        rng=np.random.default_rng(2406)
        seeds=c.buffer(rng.random((4200,4),dtype='f4').tobytes())
        self.obj=c.vertex_array(self.p,[(seeds,'4f/i','seed')])

    def draw(self,kind,n):
        self.p['kind'].value=kind
        self.obj.render(gl.TRIANGLE_STRIP,vertices=4,instances=n)

    def paint(self,k,t,s,u,alpha):
        if k in fades:
            alpha*=min(1., (1.-u)*timeline[k-1][2]/FPS/fades[k])
        self.c.enable(gl.BLEND)
        self.c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        self.p['clock'].value=(t,s,u,alpha)
        self.p['cam'].value=pose(k,u)
        self.p['shot'].value=k
        if k in (1,3,4,6,13): self.draw(1,{1:110,3:540,4:375,6:300,13:3400}[k])
        if k in (2,3,5,6): self.draw(2,{2:38,3:14,5:72,6:17}[k])
        if k in (21,22,23): self.draw(3,{21:226,22:1370,23:119}[k])
        if k in (17,19,24): self.draw(4,{17:134,19:1450,24:360}[k])
        self.c.blend_func=gl.SRC_ALPHA,gl.ONE
        if k==12:self.draw(5,57)
        if k in (3,9,10):self.draw(6,{3:64,9:870,10:65}[k])
        if k in (8,9,11,14,15,16,17,18,19,20,24,25,26,27,28):
            self.draw(0,565 if k in (9,14,16,18,19,20) else (72 if k>=24 else 187))
        self.c.disable(gl.BLEND)
