from book import *
import wave
R=48000
def read(file):
 return np.frombuffer(sp.check_output([F,'-loglevel','error','-i','work/'+file,'-ar',str(R),'-ac','2','-f','f32le','-']),'<f4').reshape(-1,2).copy()
def fade(x,f=.03,r=.05):
 y=x.copy();a=min(len(y),round(f*R));b=min(len(y),round(r*R));y[:a]*=np.linspace(0,1,a)[:,None];y[-b:]*=np.linspace(1,0,b)[:,None];return y
def cut(x,a,b):return x[round(a*R):round(b*R)]
mix=np.zeros((round(48.75*R),2))
def put(t,x,gain=1):
 p=round(t*R);z=mix[p:p+len(x)];z+=x[:len(z)]*gain
def envelope(x,keys):
 return np.interp(np.arange(len(x))/R,*zip(*keys))[:,None]*x
music=read('rainmusic.wav')
put(0,envelope(music,[(0,1.8),(7,1.95),(12,1.8),(20,1.9),(22.8,2.8),(24,1.65),(29,1.65),(32,1.3),(35,2),(37,2),(38,1.38),(43,1.76),(45,2.5),(48.6,0)]))
bed=read('rainbed.wav')
put(.68,envelope(bed,[(0,0),(1.9,0),(3,14),(7,11),(12,6),(15,10),(23,9),(25,7),(31,6),(32,6),(32.3,1.1),(36.6,1.1),(37,8),(42,5),(44,4.5),(46,7),(47.9,0)]))
fx=read('click.wav')
put(2.8,fade(cut(fx,4.055,4.6),.006,.1),4.0)
put(32.5,fade(cut(fx,4.055,4.6),.006,.1),1.65)
v=[read(f's3{i}.mp3') for i in range(9)]
def say(i,t,a=0,b=18,g=1):
 x=fade(cut(v[i],a,b)); y=x.reshape(-1,2)
 gain=10**(-18.6/20)/(np.mean(y**2)**.5)
 put(t+a,x,gain*g)
say(0,.04)
say(1,7.3,0,1.77)
say(6,7.35,1.53,3.16,.94)
say(1,8.65,1.8,4.75)
say(2,13.48)
say(3,23.77)
say(4,37.79,g=1.04)
say(7,41.82,g=.98)
with wave.open('work/rainmix.wav','wb') as w:
 w.setparams((2,2,R,0,'NONE',''));w.writeframes((.95*np.tanh(mix*1.16)*32767).astype('<i2').tobytes())
