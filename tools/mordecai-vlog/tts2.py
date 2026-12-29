import torch,torchaudio,os,sys,json
torch.set_num_threads(4)
from senaryo import L
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
ids=[int(x) for x in sys.argv[1:]] or range(len(L))
for i in ids:
    f=f'ses/{i:02d}.wav'
    if os.path.exists(f) and len(sys.argv)<2: continue
    torch.manual_seed(100+i+(777 if len(sys.argv)>1 else 0))
    w=m.generate(L[i]['say'],language_id='tr',exaggeration=.65,cfg_weight=.45,temperature=.75)
    torchaudio.save(f,w,m.sr); print(i,round(w.shape[-1]/m.sr,1),L[i]['cap'][:40],flush=True)
print('BİTTİ',flush=True)
