import sys, json
hist={}; pos={}
for line in sys.stdin:
    line=line.strip()
    if not line: continue
    try: d=json.loads(line)
    except Exception: continue
    a=d.get("asset"); 
    try: c=float(d.get("close",0))
    except Exception: c=0
    if not a or c<=0:
        print(json.dumps({"action":"hold"}),flush=True); continue
    h=hist.setdefault(a,[]); h.append(c)
    act={"action":"hold"}
    if a in pos:
        entry=pos[a]
        mom=(c/h[-5]-1) if len(h)>=5 else 0
        if c<entry*0.97 or mom<-0.01 or (len(h)>=16 and c<sum(h[-16:])/16*0.995):
            act={"action":"sell","pct":100}; del pos[a]
    elif len(h)>=17:
        sma=sum(h[-16:])/16; mom=c/h[-9]-1; mom4=c/h[-5]-1
        if c>sma*1.005 and mom>0.02 and mom4>0:
            act={"action":"buy","pct":25}; pos[a]=c
    print(json.dumps(act),flush=True)
