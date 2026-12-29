import torch,torchaudio,re,difflib,librosa
torch.set_num_threads(4)
from senaryo import L
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu');a=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
n=lambda s:re.sub(r'[^a-zçğıöşü]','',s.replace('I','ı').replace('İ','i').lower())
def sc(f,t):
    h=' '.join(x.text for x in a.transcribe(librosa.load(f,sr=16000)[0],language='tr',beam_size=3)[0]);return difflib.SequenceMatcher(None,n(h),n(t),False).ratio(),h
for i in [9,20,16,12,10,19,21,30,36,33]:
    t=L[i]['say'];b,h=(0,'') if i==9 else sc(f'ses0/{i:02d}.wav',t);p=b
    for s in (7,21):
        torch.manual_seed(s*31+i);w=m.generate(t,language_id='tr',exaggeration=.5,cfg_weight=.5,temperature=.6);torchaudio.save('ses/x.wav',w,m.sr);q,g=sc('ses/x.wav',t)
        if q>b: b,h=q,g;torchaudio.save(f'ses/{i:02d}.wav',w,m.sr)
        if b>.95: break
    print(i,round(p,2),'->',round(b,2),h,flush=True)
print('BİTTİ',flush=True)
