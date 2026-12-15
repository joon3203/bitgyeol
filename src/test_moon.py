import pathlib,sys
from playwright.sync_api import sync_playwright
f=pathlib.Path(__file__).parent.parent/'moon.html';o=pathlib.Path(sys.argv[1]);bad=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((1200,820),(375,800)):
        g=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce');e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto(f.as_uri());n=0
        while True:
            L,S=g.evaluate("JSON.parse(localStorage.getItem('bg-moon'))");q=g.evaluate(f"MOON[{L}].steps[{S}].q?.a??null")
            if q is not None:g.locator(f'#q [data-j="{q}"]').click();assert '맞습니다' in g.inner_text('#q')
            g.screenshot(path=o/f'moon{w}_{L+1}_{S+1}.png');n+=1
            if '처음부터' in g.inner_text('#nx'):break
            g.click('#nx')
        v=g.evaluate('document.documentElement.scrollWidth-innerWidth');print(w,'걸음',n,e,v);bad+=len(e)+(v>0)
sys.exit(bool(bad))
