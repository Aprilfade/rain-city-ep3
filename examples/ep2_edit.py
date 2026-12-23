from book import *
from pathlib import Path
A='work/rain1.mp4'
B='work/rain2.mp4'
D='work/duo.mp4'
frames=[
(0,D,8.75,11.92,''),
(3.25,A,.04,3.11,'crop=906:510:310:0,'),
(6.25,A,3.2,4.13,'crop=990:556:0:0,'),
(7.67,A,7.1,9.65,''),
(11.13,A,9.65,11.29,'crop=1152:648:10:34,'),
(13.37,A,4.13,5.56,'crop=896:504:384:216,'),
(15.29,A,5.56,7.04,''),
(17.25,A,11.35,15.98,''),
(23.50,B,0,3.98,''),
(28.13,B,4.03,7.98,''),
(32.55,V,12.74,13.5,''),
(34.18,D,.38,1.78,''),
(35.96,D,1.81,3.42,'crop=1568:882:176:152,'),
(37.72,B,6.28,7.98,'crop=950:534:150:70,'),
(39.62,B,8.0,10.99,''),
(44.58,A,13.08,15.98,''),
(48.75,None,0,0,'')]
for i,((t,file,start,end,c),(e,*_)) in enumerate(zip(frames,frames[1:])):
 n=round(e*24)-round(t*24)
 f=f"{c}settb=1/24000,setpts=(PTS-STARTPTS)*{n/24/(end-start)},fps=24,tpad=stop_mode=clone:stop_duration=1,scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p"
 if i in (10,11,12):f+=',eq=saturation=0.84:brightness=0.026'
 if i in (1,2,3,4,5,6,7,8,9,13,14,15):f+=',unsharp=5:5:0.34:3:3:0'
 run(['-ss',str(start),'-t',str(end-start),'-i',file,'-vf',f,'-frames:v',str(n),'-an','-c:v','libx264','-preset','veryfast','-crf','13',f'work/sq{i}.mp4'])
Path('work/list3.txt').write_text(''.join('file sq%d.mp4\n'%i for i in range(len(frames)-1)))
run(['-f','concat','-safe','0','-i','work/list3.txt','-c','copy','work/rainbase.mp4'])
