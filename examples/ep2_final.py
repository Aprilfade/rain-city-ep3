from book import *
from pathlib import Path
sub=[(.14,1.49,'第一次合照'),(1.49,3.32,'我和纱雪都闭了眼'),(3.68,5.22,'第一次一起回家'),(5.22,7.34,'我们俩，都撒了谎'),(7.54,8.96,'没带伞呀？'),(9.02,10.4,'嗯，忘带了'),(10.56,12.19,'走吧，我送你'),(12.19,13.35,'正好顺路'),(13.65,15.69,'其实，我带了'),(15.8,18.38,'可她把伞往我这边'),(18.46,19.85,'挪了那么一点'),(19.88,22.96,'我就舍不得拿出来了'),(23.91,25.22,'到了楼下'),(25.22,26.4,'我看着她'),(26.4,29.02,'沿着来时的路走了回去'),(29.38,30.65,'她家在哪儿'),(30.65,32.34,'我怎么会不知道'),(32.67,34.36,'上星期她搬家'),(34.36,35.94,'最后那只箱子'),(35.94,37.6,'还是我帮她搬的'),(38,39.23,'纱雪！'),(39.41,41.58,'明天，还顺路吗？'),(41.98,42.98,'顺啊！'),(43.06,44.76,'晴天也顺路')]
head="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: D,Microsoft YaHei,67,&H00F7FBFF,&H00FFFFFF,&H7023110B,&H700D090B,-1,0,0,0,100,100,3,0,1,3,2,2,30,30,94,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def ts(x):return '0:00:%05.2f'%x
def line(t,e,s):return f'Dialogue: 0,{ts(t)},{ts(e)},D,,0,0,0,,{s}\n'
for i,(a,b,s) in enumerate(sub):
 c=r'\c&H9EE6FF&' if i in (4,6,7,22,23) else ''
 head+=line(a,b,r'{\fad(72,90)'+c+'}'+s)
head+=line(.06,3.1,r'{\an7\pos(74,65)\fs37\bord2\fad(150,260)}雨之城   /   同人短片   02')
head+=line(3.51,6.17,r'{\an5\pos(441,354)\fs43\bord2\fad(320,330)\fsp12}倒数到一以前   ·   续篇')
head+=line(3.51,6.17,r'{\an5\pos(434,496)\fnKaiTi\fs148\bord2\fad(400,400)\fsp10}第二把伞')
head+=line(32.65,34.1,r'{\an7\pos(78,78)\fs42\bord2\fad(120,180)}一周前   /   纱雪的 Vlog')
head+=line(44.95,48.55,r'{\an5\pos(960,785)\fs93\fnKaiTi\fad(430,420)\fsp13}第二把伞')
head+=line(45.59,48.55,r'{\an5\pos(960,917)\fs38\bord1\fad(400,430)}原片《纱雪的一天》  ·  同人续写  /  即梦 AI 画面与配音  /  AI 配乐与音效')
Path('work/third.ass').write_text(head,encoding='utf8')
im=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(im)
for y in range(730,1080):d.line((0,y,1920,y),fill=(3,8,24,round(182*ease((y-730)/375))))
im.save('work/edge3.png')
run(['-i','work/rainbase.mp4','-i','work/edge3.png','-i','work/rainmix.wav','-filter_complex',"[0:v][1:v]overlay=0:0,drawbox=x=0:y=0:w=iw:h=ih:color=0x07122a@0.37:t=fill:enable='gte(t,44.6)',fade=in:st=0:d=0.16,fade=out:st=48:d=.7,ass=work/third.ass[v]".replace('d=.7','d=0.7'),'-map','[v]','-map','2:a','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','work/master3.mp4'])
