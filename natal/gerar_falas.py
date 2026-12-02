"""Gera os áudios do Natal em Família com voz neural (edge-tts).
Lê natal/falas.json e cria natal/audio/<id>.mp3. Só regera o que mudou."""
import asyncio, json, hashlib, os, edge_tts
BASE=os.path.dirname(os.path.abspath(__file__))
cfg=json.load(open(os.path.join(BASE,"falas.json"),encoding="utf-8"))
AUD=os.path.join(BASE,"audio"); os.makedirs(AUD,exist_ok=True)
MAN=os.path.join(AUD,"manifesto.json")
man=json.load(open(MAN,encoding="utf-8")) if os.path.exists(MAN) else {}
async def main():
    feitos=0; sem=asyncio.Semaphore(8)
    async def uma(f):
        nonlocal feitos
        voz=f.get("voz",cfg["voz"]); vel=f.get("velocidade",cfg.get("velocidade","+0%")); tom=f.get("tom",cfg.get("tom","+0Hz"))
        h=hashlib.sha1(f"{voz}|{vel}|{tom}|{f['texto']}".encode()).hexdigest()[:12]
        dst=os.path.join(AUD,f["id"]+".mp3")
        if man.get(f["id"])==h and os.path.exists(dst): return
        async with sem:
            for tent in range(4):
                try:
                    await edge_tts.Communicate(f["texto"],voz,rate=vel,pitch=tom).save(dst); break
                except Exception as e:
                    print("erro",f["id"],e); await asyncio.sleep(3+tent*3)
            else:
                return
        man[f["id"]]=h; feitos+=1
        if feitos%50==0: print("feitos",feitos)
    await asyncio.gather(*[uma(f) for f in cfg["falas"]])
    ids={f["id"] for f in cfg["falas"]}
    for k in list(man):
        if k not in ids:
            man.pop(k); p=os.path.join(AUD,k+".mp3")
            if os.path.exists(p): os.remove(p)
    json.dump(man,open(MAN,"w",encoding="utf-8"),ensure_ascii=False,indent=1,sort_keys=True)
    print("gerados:",feitos)
asyncio.run(main())
