mkdir -p kd; rm -f kd/*; W=1080 H=1920 P="dikey.html?v=${2:-veri-dikey}.json" node kare.cjs $1 0 kd/ ; python3 -c "
from PIL import Image;ts='$1'.split(',');n=len(ts);w,h=360,640;c=Image.new('RGB',(6*w,-(-n//6)*h))
for i,t in enumerate(ts): c.paste(Image.open('kd/'+t+'.jpg').resize((w,h)),(i%6*w,i//6*h))
c.save('o.png')"
