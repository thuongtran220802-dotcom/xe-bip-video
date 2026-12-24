import sys,base64,time
from playwright.sync_api import sync_playwright
def page(p):
    b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1080,'height':1920})
    g.on('console',lambda m:print('LOG',m.text[:400]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    g.goto('http://127.0.0.1:8125/index.html');g.wait_for_function('window.ready');g.evaluate('window.ready');return b,g
if __name__=='__main__':
    B=1
    with sync_playwright() as p:
        b,g=page(p)
        for a in sys.argv[1:]:
            t0=time.time();d=g.evaluate('t=>jpg(t)',float(a)*B);open(f'sh_{a}.jpg','wb').write(base64.b64decode(d.split(',')[1]));print(a,round(time.time()-t0,2),end=' ')
        b.close();print()
