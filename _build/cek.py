import asyncio, json, sys
from playwright.async_api import async_playwright
K=json.loads(open('/home/claude/eas/web/konten.js').read()[len('window.KONTEN = '):].rstrip().rstrip(';'))
ids=[l['id'] for b in K['babak'] for l in b['langkah']]
shots=sys.argv[1].split(',') if len(sys.argv)>1 else []
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch()
        for w in (1280,390):
            pg=await br.new_page(viewport={'width':w,'height':900})
            errs=[]
            pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
            pg.on('pageerror',lambda e: errs.append(str(e)))
            await pg.goto('http://localhost:8765/index.html#peta'); await pg.wait_for_timeout(1500)
            for i in ids:
                await pg.evaluate(f"location.hash='{i}'"); await pg.wait_for_timeout(250)
                ov=await pg.evaluate("(()=>{const d=document.documentElement;return d.scrollWidth>d.clientWidth+1})()")
                if ov: print(w,i,'OVERFLOW')
                if i in shots:
                    await pg.wait_for_timeout(1200)
                    await pg.screenshot(path=f'/tmp/s_{w}_{i}.png',full_page=True)
            print(w,'errors',errs[:5])
        await br.close()
asyncio.run(main())
