# dikey kırpmada karenin yatay odağı (0-100)
C=dict(akiba6=70,akiba8=45,ameyoko16=48,ameyoko20=55,haneda0=42,haneda10=40,haneda30=47,hoz12=50,hoz15=55,hoz24=48,kabukicho12=48,kabukicho16=45,kiyosumi0=52,kiyosumi24=45,man0=70,man12=35,man14=55,man4=62,man6=45,man8=48,mus3=62,nakamise9=45,oko18=48,oko8=50,omo1=45,omo2=50,omo6=45,omo8=50,ram10=48,ram4=52,ram5=50,sensoji0=52,shi12=62,shi3=45,shi33=50,shibuya3=55,shimokita14=45,shimokita28=48,shn0=66,shn21=55,shn24=48,sob0=32,sob9=50,toc6=50,toc9=45,tsu3=48,tsukiji0=42,tsukiji12=54,tsukiji16=45,ueno24=50,yanaka12=50,yanaka18=68,yanaka24=70)
def pos(k):
    from PIL import Image
    w,h=Image.open(f'fotob/{k}.jpg').size;v=1166/1613*h/w;return round(min(100,max(0,(C.get(k,50)/100-v/2)/(1-v)*100)),1)
