import urllib.request as U,urllib.error,time
UA='ClaudeCode/1.0 (https://claude.com/claude-code; small one-off attributed photo download)'
def al(u,p,n=12):
    for _ in range(n):
        try: b=U.urlopen(U.Request(u,headers={'User-Agent':UA}),timeout=60).read();open(p,'wb').write(b);time.sleep(.7);return True
        except urllib.error.HTTPError as e:
            if e.code!=429: print(p,e.code,flush=True);return False
            time.sleep(int(e.headers.get('retry-after') or 15)+1)
        except Exception as e: time.sleep(6)
    return False
