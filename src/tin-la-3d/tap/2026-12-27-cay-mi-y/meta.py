import json
from playwright.sync_api import sync_playwright
from shot import page
with sync_playwright() as p:
    b,g=page(p);m=g.evaluate('meta()');json.dump(m,open('sh.json','w'));print(m['SH']);print([(t[0],t[1]) for t in m['TR']]);b.close()
