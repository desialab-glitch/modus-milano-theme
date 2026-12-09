"""Lab measurement of style/layout cost on mobile with 4x CPU throttle (same slowdown PageSpeed applies).
Usage: python3 "guam perf measure.py" [URL]   (needs: pip install playwright && playwright install chromium, or a Chrome path)
Prints, per run, DOM size, number and total duration of style recalculations, layout time, script time.
Numbers vary by about 2 s between runs, so run each variant 3 times and compare medians."""
import sys, re, time, statistics
from playwright.sync_api import sync_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else "https://guam2026.myshopify.com/?preview_theme_id=198084034886"
RUNS = 3
def once(p):
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 412, "height": 823},
        user_agent="Mozilla/5.0 (Linux; Android 11; moto g power (2022)) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36")
    pg = ctx.new_page(); cdp = ctx.new_cdp_session(pg)
    cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4}); cdp.send("Performance.enable")
    pg.goto(URL, wait_until="commit", timeout=60000)
    for _ in range(25):
        pg.wait_for_timeout(2000)
        try:
            if pg.evaluate("document.readyState") == "complete": break
        except Exception: pass
    pg.wait_for_timeout(2000)
    m = {x["name"]: x["value"] for x in cdp.send("Performance.getMetrics")["metrics"]}
    dom = pg.evaluate("document.getElementsByTagName('*').length")
    b.close()
    return dict(dom=dom, recalc_ms=m["RecalcStyleDuration"]*1000, recalc_n=m["RecalcStyleCount"],
                layout_ms=m["LayoutDuration"]*1000, script_ms=m["ScriptDuration"]*1000, task_ms=m["TaskDuration"]*1000)
with sync_playwright() as p:
    res = [once(p) for _ in range(RUNS)]
for r in res: print({k: round(v) for k, v in r.items()})
print("MEDIAN recalc_ms=%d layout_ms=%d script_ms=%d task_ms=%d" % tuple(round(statistics.median(r[k] for r in res)) for k in ("recalc_ms","layout_ms","script_ms","task_ms")))
