"""Phone-width captures of pardewale.in for the video, popup and chat blocked. Read only: nothing is submitted.
usage: python capture_site.py "<product page url>" "<search words>"   (writes ..\\1 Footage\\website)
makes: p_top.png p_long.png p_size0..2.png g_long.png, and prints ring rectangles for specs.py
"""
import os, sys, urllib.parse
from playwright.sync_api import sync_playwright

if len(sys.argv) != 3:
    sys.exit(__doc__)
product, query = sys.argv[1], sys.argv[2]
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "1 Footage", "website")
os.makedirs(out, exist_ok=True)
CLEAN = """()=>{for(const e of document.body.querySelectorAll('*')){if(e.shadowRoot){e.remove();continue}
  const s=getComputedStyle(e); if(s.position!=='fixed') continue; const t=e.innerText||'';
  if(t.includes('Register to avail')||t.includes('Unlock your discount')||e.getBoundingClientRect().top>200) e.remove();}
  for(const e of document.querySelectorAll('[class*=chat i],[id*=chat i],[class*=popup i],iframe')) e.style.display='none'}"""
UA = "Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36"


def load(page, url):
    r = page.goto(url, wait_until="domcontentloaded", timeout=60000)
    if r and r.status == 429:
        sys.exit("the store said 'too many requests': wait a few minutes, then run once")
    page.wait_for_timeout(7000)
    for _ in range(8):
        page.mouse.wheel(0, 500)
        page.wait_for_timeout(300)
    page.evaluate("window.scrollTo(0,0)")
    page.wait_for_timeout(1200)
    page.evaluate(CLEAN)


def shot(page, name, height=None):
    path = os.path.join(out, name + ".png")
    if height:
        total = page.evaluate("document.body.scrollHeight")
        page.screenshot(path=path, full_page=True, clip={"x": 0, "y": 0, "width": 390, "height": min(height, total)})
    else:
        page.screenshot(path=path)
    print("saved", name)


def ring(page, js, label, full_page):
    b = page.evaluate(js)
    if not b:
        print(label, "not found: measure it on the capture")
        return
    y = b["y"] + (b["sy"] if full_page else 0)
    print(f"{label} = ({int(b['x'] * 3)}, {int(y * 3)}, {int(b['w'] * 3)}, {int(b['h'] * 3)})")


PRICE_JS = """()=>{const e=[...document.querySelectorAll('body *')].find(n=>n.children.length<=3 && /^\\s*₹/.test(n.innerText||'')
  && n.getBoundingClientRect().height>0 && n.getBoundingClientRect().height<40 && n.getBoundingClientRect().top>150);
  if(!e) return null; const r=e.getBoundingClientRect(); return {x:r.x,y:r.y,w:Math.max(r.width,130),h:r.height,sy:scrollY}}"""
SIZE_JS = """()=>{const e=document.querySelector('select'); if(!e) return null; const r=e.getBoundingClientRect();
  return {x:r.x,y:r.y,w:r.width,h:r.height,sy:scrollY}}"""

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True,
                              has_touch=True, user_agent=UA)
    ctx.route("**/*", lambda r: r.abort() if any(k in r.request.url.lower() for k in ["steps", "chat", "popup", "widget"])
              else r.continue_())
    page = ctx.new_page()
    load(page, product)
    shot(page, "p_top", 1150)
    shot(page, "p_long", 2600)
    ring(page, PRICE_JS, "PRICE_TOP", full_page=True)
    page.evaluate("window.scrollTo(0,420)")
    page.wait_for_timeout(800)
    page.evaluate(CLEAN)
    options = page.evaluate("[...(document.querySelector('select')?.options||[])].map(o=>o.textContent.trim())")
    print("size options:", options[:6])
    for i in range(min(3, len(options))):
        page.locator("select").first.select_option(index=i, timeout=5000)
        page.wait_for_timeout(1500)
        page.evaluate(CLEAN)
        shot(page, f"p_size{i}")
    custom = [o for o in options if "custom" in o.lower()]
    if custom:
        page.locator("select").first.select_option(label=custom[0], timeout=5000)
        page.wait_for_timeout(1800)
        page.evaluate(CLEAN)
        shot(page, "p_custom")
        ring(page, PRICE_JS, "PRICE_CUSTOM", full_page=False)
        page.locator("select").first.select_option(index=0, timeout=5000)
        page.wait_for_timeout(1500)
    ring(page, PRICE_JS, "PRICE", full_page=False)
    ring(page, SIZE_JS, "SIZE", full_page=False)
    page.wait_for_timeout(15000)
    load(page, "https://pardewale.in/search?type=product&q=" + urllib.parse.quote_plus(query))
    shot(page, "g_long", 2400)
    browser.close()
print("folder:", out)
