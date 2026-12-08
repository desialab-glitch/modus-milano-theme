"""perf_variant.py css_file [runs] : same as guam perf measure, but serves css_file as guam-epilogue.css"""
import sys, statistics
from playwright.sync_api import sync_playwright
CSS=open(sys.argv[1]).read() if sys.argv[1]!='-' else None; RUNS=int(sys.argv[2]) if len(sys.argv)>2 else 3
URL="https://guam2026.myshopify.com/?preview_theme_id=198084034886"
def once(p):
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=["--no-sandbox"])
    ctx=b.new_context(viewport={"width":412,"height":823},user_agent="Mozilla/5.0 (Linux; Android 11; moto g power (2022)) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36")
    if CSS is not None: ctx.route("**/guam-epilogue.css*",lambda r: r.fulfill(status=200,content_type="text/css",body=CSS))
    pg=ctx.new_page(); cdp=ctx.new_cdp_session(pg)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":4}); cdp.send("Performance.enable")
    pg.goto(URL,wait_until="commit",timeout=60000)
    for _ in range(25):
        pg.wait_for_timeout(2000)
        try:
            if pg.evaluate("document.readyState")=="complete": break
        except Exception: pass
    pg.wait_for_timeout(2000)
    m={x["name"]:x["value"] for x in cdp.send("Performance.getMetrics")["metrics"]}
    b.close(); return m["RecalcStyleDuration"]*1000
with sync_playwright() as p:
    r=[once(p) for _ in range(RUNS)]
print(sys.argv[1],'recalc runs',[round(x) for x in r],'MEDIAN',round(statistics.median(r)))
