"""A Grain / 一粒. 48 kHz Sound master plus deterministic environmental foley."""
from pathlib import Path
import sys,subprocess
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'.lib'))
import numpy as np
from scipy.io import wavfile
from scipy.signal import sosfilt, butter
from edit import timeline,total,FPS

fs,raw=wavfile.read(root/'audio/grain.wav')
assert fs==48000 and raw.shape==(total*fs//FPS,2) and raw.dtype==np.int16
score=raw.astype('float64')/32768.
score*=min(1.43,.755/np.max(np.abs(score)))
rng=np.random.default_rng(2428)

def pos(k,dt):return round((timeline[k-1][1]/FPS+dt)*fs)
def spread(k,dt,x,pan=0.):
    first=pos(k,dt)
    lr=np.asarray(x)[:,None]*np.sqrt(np.array([1-pan,1+pan]))[None,:]
    score[first:first+len(x)] += lr

def wash(k,dt,sec,band,db,in_s,out_s,travel=0):
    # Correlated stereo field. Equal-power drift, raised cosine at both ends.
    first=pos(k,dt)
    n=round(fs*sec)
    t=np.arange(n)/fs
    env=np.clip(np.minimum(t/in_s,(sec-t)/out_s),0.,1.)
    x=rng.normal(size=(n,2))
    x[:,1]=.61*x[:,1]+.793*x[:,0]
    x=sosfilt(butter(3,band,fs=fs,btype='bandpass',output='sos'),x,axis=0)
    x*=10**(db/20)/np.std(x)
    x*=(.5-.5*np.cos(env*np.pi))[:,None]
    x*=np.sqrt(1+np.linspace(-travel,travel,n)[:,None]*np.array([-1.,1.]))
    score[first:first+n]+=x

def scatter(k,dt,sec,number,tail,db,sharp):
    # Rice on bamboo, splinters of straw, or the hiss of hardwood coals.
    for _ in range(number):
        a=rng.uniform(.0,1.)
        t=np.arange(round(fs*tail*rng.uniform(.36,1.6)))/fs
        x=rng.standard_normal(t.shape)
        x[1:]-=sharp*x[:-1]
        x*=np.exp(-6.*t/t[-1])*np.minimum(t/.0006,1.)
        gain=10**((db+rng.uniform(-10.,0.))/20)
        spread(k,dt+a*sec,x*gain*np.sin(np.pi*a)**.64,rng.uniform(-.68,.68))

def drop(k,dt,gain,pan):
    # Rising resonance of an entrained bubble, and the splash that precedes it.
    t=np.arange(round(fs*.19))/fs
    freq=rng.uniform(445,700)
    burst=.25*rng.normal(size=t.size)*np.exp(-t*122)
    bubble=np.sin(2*np.pi*freq*(t+1.46*t*t))*np.exp(-38*t)
    x=(burst+bubble)*np.minimum(1.,t/.003)*10**(gain/20)
    spread(k,dt,x,pan)

# Dawn. A raindrop at the palm, plough, spring rain on a tiled eave, thunder.
wash(1,0.,4.9,(460,4780),-42,.63,1.52,-.4)
drop(1,1.39,-27,-.19)
wash(2,-.95,4.4,(74,330),-37,1.14,2.74,.63)
wash(3,-.86,4.6,(630,8780),-38,1.3,1.38,-.27)
for j in range(3):drop(3,.55+.81*j,-30.-j*1.5,.12-j*.16)
wash(4,.77,3.3,(32,93),-29,.09,2.78,.36)
wash(4,.82,2.28,(80,298),-39,.04,2.14,-.47)
wash(5,-.18,3.18,(295,1520),-38,1.33,1.8,-.85)
wash(6,-.34,3.84,(526,6620),-43,.87,.76)
wash(7,.07,2.13,(108,1050),-39,.36,1.49,.35)
scatter(7,.21,1.32,103,.034,-34,.4)
drop(8,.36,-36,.32)

# Mill race, splash, breeze in the paddies, the heaviest storm.
wash(9,-.81,4.6,(120,3140),-35,.99,1.1,-.46)
wash(9,-.62,3.96,(960,6850),-40,.82,1.32,.64)
for j in range(5):wash(9,j*.54,.43,(73,191),-41,.083,.32)
drop(10,.32,-31,-.08)
wash(10,.23,1.74,(204,3042),-38,.14,1.6,.27)
wash(11,-.44,4.68,(170,1160),-40,1.51,2.39,.73)
wash(12,-.2,3.05,(3690,3980),-53,1.,1.53)
wash(13,-.42,4.15,(360,6630),-33,.67,1.54,.47)
wash(13,.66,3.43,(31,147),-29,.113,3.28,-.46)

# Harvest. Cut, chaff and winnowing. The room goes still as the snow arrives.
wash(15,-.4,6.63,(426,2560),-41,1.17,2.43,.67)
wash(17,.25,1.4,(725,4990),-35,.38,1.02,-.87)
scatter(17,.41,1.12,174,.037,-34,.7)
for j in range(2):
    wash(19,-.11+j*1.33,1.65,(462,3490),-39,.41,1.21,.48)
    scatter(19,.21+j*1.34,1.06,440,.039,-34,.54)
wash(20,.44,2.76,(47,160),-37,.44,2.24)
wash(21,-.66,6.96,(89,614),-41,1.57,2.44,-.68)
for j in range(2):wash(22,.13+j*1.3,1.22,(180,2085),-41,.28,.94,.39)

# Grain measure, fire, steamer opening and an extra bowl on the table.
scatter(24,.02,2.69,1500,.016,-32,.28)
wash(24,-.09,2.97,(1178,6310),-41,.41,.73,-.35)
scatter(25,-.37,4.19,88,.058,-36,.57)
wash(25,-.25,2.94,(365,2740),-40,.44,2.47,.24)
wash(26,-.52,4.89,(133,600),-47,1.,1.51)
wash(27,.04,.56,(79,211),-34,.012,.532)
scatter(27,.01,.21,22,.026,-35,.21)
wash(27,-.44,5.24,(137,902),-46,1.56,2.49,-.22)
score[:1440]*=np.linspace(0.,1.,1440)[:,None]
score[-52800:]*=np.cos(np.linspace(0.,np.pi/2,52800))[:,None]**2
score*=.814/np.max(np.abs(score))
print('90 seconds, stereo. Peak, RMS dBFS:',*[round(20*np.log10(x),2) for x in (np.max(abs(score)),np.sqrt(np.mean(score**2)))])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(fs),'-ac','2','-i','pipe:0',
                '-c:a','pcm_s24le',str(root/'audio'/'score.wav')],input=score.astype('<f4').tobytes(),check=True)
