import os, sys, json, html, shutil, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json as _j
_D=_j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'products.json'),encoding='utf-8'))
P=[(p['slug'],p['title'],p['cat'],p['price_cents'],p['cover'],p['h1'],p['desc'],p['bullets']) for p in _D['products']]
PX={p['slug']:p for p in _D['products']}
CATS=[(c['id'],c['name'],c['desc']) for c in _D['categories']]
from guides import G
from tools import T, TOOL_CSS
from deals import D
KOFI = _D.get('kofi', '')
AFF = _D.get('aff', {}) or {}
AFF_SHOPS = [("amazon_us", "Amazon US", "https://www.amazon.com/s?k="), ("amazon_uk", "Amazon UK", "https://www.amazon.co.uk/s?k="), ("amazon_de", "Amazon DE", "https://www.amazon.de/s?k="), ("amazon_ca", "Amazon CA", "https://www.amazon.ca/s?k=")]


def aff_links(q):
    from urllib.parse import quote_plus
    out = []
    for key, label, url in AFF_SHOPS:
        tag = (AFF.get(key) or "").strip()
        if tag:
            out.append(f'<a class="btn" style="margin:4px 6px 0 0;padding:8px 14px;font-size:14px" rel="sponsored nofollow noopener" target="_blank" href="{url}{quote_plus(q)}&amp;tag={html.escape(tag)}">Check price on {label}</a>')
    return "".join(out)

BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else "https://abuomairmahmoud-wq.github.io"
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_site")
GUM = "https://mahmoudian113.gumroad.com/l/"
IMG = "https://public-files.gumroad.com/"
TODAY = datetime.date.today().isoformat()
E = html.escape
BYSLUG = {p[0]: p for p in P}
CATNAME = {c[0]: c[1] for c in CATS}


def short(t, n):
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '...'


def price(c):
    return "Free" if c == 0 else f"${c/100:.2f}"


PWYW = {p['slug'] for p in _D['products'] if p.get('pwyw')}


GALLERY = {"meal-planner-grocery-budget": ["7y41w7oebv45fz6dvej2ed7aedvm", "ca0lsg9iz0gcr5l3iqygghgd1woc", "eky1ewcufj5ni5l33kb2kf0le4kb"],
           "gamified-habit-goal-tracker": ["xeel6pbkd2wcz82419lbw87gjln6", "34um7accgo4q7j466nna1bo2t35o", "n1bap78e55167djgbn2fngiqnhd6"],
           "kids-chore-chart-allowance-tracker": ["ryq80xbcseq4bdux2mk57mro08nf", "0m67kbx9a6o6yjstalqdc50mpnrd", "aivvkqswf6t5rnxjy9w6p03tmkly"],
           "small-business-income-expense-tracker": ["oderolrzp41504a0bo8c8ikb9rpy", "ewmhc1nqc6lt5fe3pgzjod7137ij", "c2ss9j6jw3sba9nc16cq5z9uaxp6"],
           "monthly-expense-tracker": ["lvd4juijxmujolmf191q1qes8k1z", "4ydnfmqo7waeqg5on65xdi829wi7", "dcyfv0ux6my3kzu44cg2l62gg9mb"],
           "savings-challenge-tracker": ["h9eg4vrh88ouqn2weborbewfdfrc", "hhpm6f3xyu0vdl9wda2l3d3asib4", "3afhaker5v5g5jjevk90kf764qgd"],
           "bill-payment-tracker-due-date-calendar": ["8pc1rd06fjsqb7r9ukpt1rw907os", "z43byhtgfqtn5pk4e7i1sz2t8aui", "f9pazukg4w2vjwudaxq1qpc197h3"],
           "net-worth-dividend-tracker": ["gj9tne2fie0b43cbkzl97lyoduki", "i82bwr2p63pg0xfty5m0fc7pwfxz", "ge7p4wom5rg1y97de60l7fkli1nb"],
           "2027-budget-planner-spreadsheet": ["lo7bffd00zw6kvbrfk9qlz9j926k", "98h82k51yfvnmd25qf4rlznf1sq7", "jogiyvj7yfryu9e1k1yr9jcqxx6c"],
           "paycheck-budget-planner": ["gwf1xrnr2arezm9j9ajto8txhqwo", "82fco4rqohez4jq48zfp6dc85bvd", "xmvffa79rn1hhgwd1l4lppgijus0"],
           "2027-annual-budget-sinking-funds-planner": ["qs89r89f563kkieln2eklvwqpefd", "jehnsd1g311ipn6i553pojtlb7og", "j4d6vwgnmpvo8hl1yo55eo5en0gh"],
           "debt-payoff-calculator": ["0xqvk2lhbeyi1zcicg5wr1h3qyem", "c06583xyo78k83rhzi3c4zu0ayrd", "vqm7sdf0hv5rtqsfbourm0f9gev5"],
           "gozukj": ["mxla7z3hgqd3um471evke20qoi3n", "f7n6mweuz5aylmoy0eawlodmmfbu", "xrs9ntoxfr9qxgc746pmaietksvv"],
           "zqkrl": ["7sbz8rhvs1cmvrqt4af0kk6y12gq", "dlblm9cap9aayfjw474qqndn5kub", "f360lalpi47xx8yqj0330k3m5n0c"],
           "fouvnp": ["sr47cl2i2e97qvd8z01x0s404n5m", "uih3p4jvmabi641ngh4g2ch8owf5", "9w9k7jghmjv90gm0uvthka4si3o7"],
           "xowuxd": ["yemd68f7sgq233pkzy41g6ucggu7", "a1omk2mavgxl3215f4q14m6j1cbh", "a7bp6x644qussjqhfa1s7mz6nzof"],
           "rqfnv": ["d3925urayxcaw7lt4tijuqscfafz", "4y2o7bnv5s4ofk22gcdj3jcb7gyu", "77bkl4xcricu9uvd4aqyfz2rkrou"],
           "caiuhy": ["cl9ztfvrm4lolm6m96p96km5q1pb", "07bfkoobg0ckmt28wx7f2bfdtu9a", "nj7tdmx2waaaa49qtk8khgn8ef8l"],
           "rbqvlc": ["7d6x0g8ki650mgtlcaz543hn8nc9", "yzsipzibqlpkn3rifkly5tdt6ao9", "qttsaxnuccedlt0e4es54ouvcuuj"],
           "bcyoo": ["flr59q8fhck25j6rghoutg87yhna", "0fyqqj1mj8qoyicj1sgabhjsofru", "z2vmy35vxmf7r4zfyuwkjd8qvdac"],
           "kugncc": ["6ekh23nsx3juj11iv0l0riejlk2l", "91d4zavrfx6bi1cszk6eximi44gq", "wq5mwdbib6npqpzluugdi0si94dn"],
           "sxzgkq": ["l1mg9n1nolk17npdm2jhktpv6c3a", "6b7jstw66447bac20y3gmryb1xad", "hlhdoyu9t25p48oozytyh3yg9tgm"],
           "zrmjhn": ["rvef28su9lwo47slvxe83q7dej1s", "iyv569y94wnhud5jt568bonmo1eq", "co900n8xtj8ua9x94fk5xo78l38h"],
           "qollik": ["zdpsg06igez0wx06gooo0qw08mgo", "termvpj0ewwwxxshv5vtk3zx2tio", "9agh54rm8uuuuqr450k01k3yr456"],
           "etrkidb": ["iei9fhg100nvilz54y830ta34pyh", "xuqrto9koh1aawfte5z1jgsowbnl", "vjbjb6pop9srtkyssb0iu5tb612r"],
           "kwvuhk": ["6r9b0hudmqq29xuou8hgjnr5vgpc", "8oksyvmgj8dm36774a187jqfmhgs", "vkhkca27pttjyzdr9v0pzb7rhbsm"]}  # extra inside-page preview images (Gumroad public-files ids)
SALE = TODAY <= "2026-12-02"  # Black Friday: 40% off with code BLACKFRIDAY
XMAS = TODAY <= "2026-12-26"  # Christmas Sale: 30% off auto-applied (Gumroad discount XMAS30)


def xsale(c):
    return f"${round(c * 0.7) / 100:.2f}"


def sale(c):
    return f"${round(c * 0.6) / 100:.2f}"


def onsale(p):
    return SALE and p[3] > 0 and p[0] not in PWYW


def seo_title(kw, limit=60):
    """Short title for Google (about 60 chars show in results)."""
    t = kw
    if len(t) > limit:
        for sep in [": ", " (", " - ", " | ", ", "]:
            i = t.find(sep)
            if 25 <= i <= limit:
                t = t[:i]
                break
    if len(t) > limit:
        t = t[:limit].rsplit(" ", 1)[0].rstrip(" -:,&(")
    if len(t) + len(" | LaunchKit Labs") <= limit + 5:
        t += " | LaunchKit Labs"
    return t


def pr(p):
    if onsale(p):
        return f'<s style="color:#94a3b8;font-weight:400">{price(p[3])}</s> {sale(p[3])} <span style="color:#b91c1c;font-size:13px">40% off</span>'
    return f"Pay what you want ({price(p[3])} suggested)" if p[0] in PWYW else price(p[3])


def is_excel(p):
    t = (p[1] + p[5] + p[6]).lower()
    return ("excel" in t or "spreadsheet" in t) and "word" not in t and "flutter" not in t and "binder" not in t


CSSV = "20261222b"  # bump when CSS changes (cache busting)
CSS = """:root{--bg:#f8fafc;--card:#fff;--ink:#0f172a;--mut:#475569;--line:#e2e8f0;--acc:#16a34a;--acc2:#0f172a;--hl:#fef3c7}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6}
a{color:#0b63c5}img{max-width:100%;height:auto;display:block}
header{background:var(--acc2);color:#fff}header .w{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 16px;flex-wrap:wrap}
header a{color:#fff;text-decoration:none}.logo{font-weight:800;font-size:20px}nav a{margin-left:16px;font-size:15px;opacity:.9}
.w{max-width:1100px;margin:0 auto;padding:0 16px}
.hero{background:linear-gradient(135deg,#0f172a,#1e293b);color:#fff;padding:48px 0 40px}.hero h1{font-size:clamp(28px,4vw,42px);margin:0 0 12px;line-height:1.2}.hero p{color:#cbd5e1;font-size:18px;max-width:720px;margin:0 0 20px}
.btn{display:inline-block;background:var(--acc);color:#fff;padding:12px 22px;border-radius:10px;font-weight:700;text-decoration:none}.btn:hover{filter:brightness(1.08)}.btn.ghost{background:transparent;border:2px solid #fff;margin-left:8px}
h2{font-size:26px;margin:40px 0 6px}.sub{color:var(--mut);margin:0 0 18px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column;text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s}
.card:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(15,23,42,.08)}.card img{aspect-ratio:16/9;object-fit:cover;background:#e2e8f0}
.card .b{padding:12px 14px 16px;display:flex;flex-direction:column;gap:6px;flex:1}.card h3{font-size:16px;margin:0;line-height:1.35}.card .pr{font-weight:800;color:var(--acc)}
.tag{display:inline-block;background:var(--hl);color:#92400e;font-size:12px;font-weight:700;padding:2px 8px;border-radius:99px}
.prod{display:grid;grid-template-columns:1.2fr 1fr;gap:32px;padding:32px 0}@media(max-width:800px){.prod{grid-template-columns:1fr}nav a{margin-left:10px}}
.prod h1{font-size:clamp(24px,3.2vw,34px);line-height:1.25;margin:0 0 10px}.prod .big{font-size:30px;font-weight:800;color:var(--acc);margin:8px 0 16px}
.box{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px}ul.ck{list-style:none;padding:0;margin:0}ul.ck li{padding:6px 0 6px 28px;position:relative}ul.ck li:before{content:"\\2713";position:absolute;left:0;color:var(--acc);font-weight:900}
.crumb{font-size:14px;color:var(--mut);padding-top:18px}.crumb a{color:var(--mut)}
.faq h3{font-size:17px;margin:18px 0 4px}.faq p{margin:0;color:var(--mut)}
article{max-width:760px;margin:0 auto;padding:32px 16px}article h1{font-size:clamp(26px,3.6vw,38px);line-height:1.2}article h2{font-size:22px;margin-top:28px}
.cta{background:#ecfdf5;border:1px solid #bbf7d0;border-radius:14px;padding:20px;margin:28px 0}.cta h3{margin:0 0 6px}
footer{background:var(--acc2);color:#94a3b8;margin-top:56px;padding:28px 0;font-size:14px}footer a{color:#cbd5e1}
.trust{display:flex;gap:18px;flex-wrap:wrap;color:#cbd5e1;font-size:15px;margin-top:18px}
/* 2026 modern layer: warm background, softer cards, tactile buttons, sticky header */
:root{--bg:#faf8f4;--line:#ece6dc;--acc3:#0f766e}
body{-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
a{color:var(--acc3)}
header{position:sticky;top:0;z-index:40;background:rgba(15,23,42,.94);backdrop-filter:saturate(1.4) blur(8px);-webkit-backdrop-filter:saturate(1.4) blur(8px)}
h1,h2,h3{letter-spacing:-.015em}h2{font-size:28px;margin:52px 0 8px}
.grid{gap:24px}
.card{border-radius:20px;border-color:var(--line);box-shadow:0 1px 2px rgba(15,23,42,.04),0 2px 8px rgba(15,23,42,.04);transition:transform .25s cubic-bezier(.2,.8,.2,1),box-shadow .25s}
.card:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(15,23,42,.12)}
.card img{transition:transform .45s cubic-bezier(.2,.8,.2,1)}.card:hover img{transform:scale(1.035)}
.card .b{padding:14px 16px 18px}.card h3{font-size:16.5px}
.btn{border-radius:999px;padding:12px 24px;box-shadow:0 6px 18px rgba(22,163,74,.22);transition:transform .12s ease,filter .15s,box-shadow .15s}
.btn:hover{filter:brightness(1.06);box-shadow:0 10px 24px rgba(22,163,74,.3)}.btn:active{transform:scale(.97)}
.btn.ghost{box-shadow:none}
a:focus-visible,.btn:focus-visible,input:focus-visible{outline:3px solid #f59e0b;outline-offset:2px;border-radius:10px}
.box,.cta{border-radius:20px}.box{box-shadow:0 1px 2px rgba(15,23,42,.04)}
.prod img{border-radius:18px}
.hero{background:radial-gradient(1200px 400px at 80% -10%,rgba(45,212,191,.18),transparent),linear-gradient(135deg,#0f172a,#1e293b)}
.tag{border-radius:999px}
@media(max-width:600px){.grid{grid-template-columns:repeat(2,1fr);gap:12px}.card .b{padding:10px 10px 14px}.card h3{font-size:14px}h2{font-size:23px;margin-top:40px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}.card:hover,.card:hover img{transform:none}}"""


def page(path, title, desc, body, canon=None, img=None, jsonld=None, typ="website"):
    canon = canon or (BASE + "/" + path.replace("index.html", ""))
    img = img or (IMG + P[0][4])
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j)}</script>' for j in (jsonld or []))
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="{typ}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{img}"><meta property="og:site_name" content="LaunchKit Labs">
<meta name="twitter:card" content="summary_large_image"><meta name="p:domain_verify" content="1035c7f2c4361dd960e4be7650a13619"><link rel="stylesheet" href="{rel(path)}style.css?v={CSSV}">{ld}</head><body>
<header><div class="w"><a class="logo" href="{rel(path)}">LaunchKit Labs</a><nav><a href="{rel(path)}tools/">Free calculators</a><a href="{rel(path)}free/">Free templates</a><a href="{rel(path)}#all">All templates</a><a href="{rel(path)}guides/">Guides</a><a href="{rel(path)}deals/">Deals</a><a href="{rel(path)}services/">Hire me</a><a href="{rel(path)}affiliates/">Affiliates - earn 50%</a><a href="https://www.teepublic.com/user/launchkittees" rel="noopener">Shirts &amp; gifts</a></nav></div></header>
{body}
<footer><div class="w"><p><strong style="color:#fff">LaunchKit Labs</strong>: practical Excel templates, planners and calculators. Instant download, no subscriptions.</p>
<p><a href="{rel(path)}tools/">Free calculators</a> · <a href="{rel(path)}free/">Free templates</a> · <a href="{rel(path)}guides/">Guides</a> · <a href="{rel(path)}deals/">Deals &amp; buying guides</a> · <a href="https://www.teepublic.com/user/launchkittees" rel="noopener">Shirts &amp; gifts</a> · <a href="https://mahmoudian113.gumroad.com" rel="noopener">Shop on Gumroad</a> · <a href="https://payhip.com/BestLaunchKitLabs" rel="noopener">Payhip store</a> · <a href="{rel(path)}affiliates/">Affiliates - earn 50%</a></p>
{('<p><a class="kofi" href="'+KOFI+'" rel="noopener">☕ Support LaunchKit Labs on Ko-fi</a></p>') if KOFI else ''}
<p>Templates are planning tools, not financial, legal, tax or medical advice. © {datetime.date.today().year} LaunchKit Labs</p></div></footer><script src="https://gumroad.com/js/gumroad.js"></script></body></html>"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(doc)


DISCLOSURE = ('<p style="font-size:13px;color:#64748b;border-left:3px solid #fbbf24;padding-left:10px">Some links on this page are affiliate links. As an Amazon Associate we earn from qualifying purchases, at no extra cost to you. Prices and availability change, so always check the final price before you buy.</p>' if any((AFF.get(k) or "").strip() for k, _l, _u in AFF_SHOPS) else "")


def rel(path):
    d = path.count("/")
    return "../" * d if d else "./"


def card(p, pre):
    tag = '<span class="tag">FREE</span>' if p[3] == 0 else ""
    return f"""<a class="card" href="{pre}{p[0]}/"><img loading="lazy" src="{IMG}{p[4]}" alt="{E(p[1])} Excel template preview" width="640" height="360">
<div class="b">{tag}<h3>{E(p[1])}</h3><span class="pr">{pr(p)}</span></div></a>"""


CTRS = ["US", "GB", "CA", "AU", "DE", "FR", "IE", "NL", "ES", "IT", "SE", "NZ"]
OFFX = {"shippingDetails": {"@type": "OfferShippingDetails", "shippingRate": {"@type": "MonetaryAmount", "value": "0", "currency": "USD"},
        "shippingDestination": [{"@type": "DefinedRegion", "addressCountry": c} for c in CTRS],
        "deliveryTime": {"@type": "ShippingDeliveryTime", "handlingTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"},
                         "transitTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"}}},
    "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": CTRS, "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 30, "returnFees": "https://schema.org/FreeReturn", "refundType": "https://schema.org/FullRefund"}}

def build():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    open(os.path.join(OUT, "style.css"), "w").write(CSS + "\n" + TOOL_CSS)
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    open(os.path.join(OUT, "a3f9c2e17b4d4e0f9c6b8d2e5f1a7c30.txt"), "w").write("a3f9c2e17b4d4e0f9c6b8d2e5f1a7c30")  # IndexNow key
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    for f in os.listdir(root):
        if f.startswith("google") and f.endswith(".html"):
            shutil.copy(os.path.join(root, f), os.path.join(OUT, f))
    here = os.path.dirname(os.path.abspath(__file__))
    for f in os.listdir(here):
        if f.endswith(".xlsx"):  # free direct downloads -> /files/
            os.makedirs(os.path.join(OUT, "files"), exist_ok=True)
            shutil.copy(os.path.join(here, f), os.path.join(OUT, "files", f))
    urls = []

    # ---------- home ----------
    ORDER = ["free", "money", "home", "health", "business", "creators", "career", "bundles", "deals"]  # seasonal order (January: budgets + family printables first)
    HOMECATS = sorted(CATS, key=lambda c: ORDER.index(c[0]) if c[0] in ORDER else 99)
    chips = '<nav aria-label="Shop by goal" style="display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 6px"><b style="width:100%;font-size:15px">Shop by goal:</b>' + "".join(
        f'<a href="#{c[0]}" style="padding:7px 14px;border:1px solid var(--line);border-radius:999px;text-decoration:none;font-size:14px;background:var(--card,#fff)">{E(c[1])} ({len([p for p in P if p[2] == c[0]])})</a>'
        for c in HOMECATS if any(p[2] == c[0] for p in P)) + '<a href="guides/" style="padding:7px 14px;border:1px solid var(--line);border-radius:999px;text-decoration:none;font-size:14px">Free guides</a></nav>'
    secs = ""
    for cid, cname, cdesc in HOMECATS:
        items = [p for p in P if p[2] == cid]
        if not items:
            continue
        anchor = ' id="all"' if cid == HOMECATS[0][0] else ""
        more = f'<p style="margin:14px 0 0"><a href="c/{cid}/" style="font-weight:700">See all {len(items)} in {E(cname)} &rarr;</a></p>' if len(items) > 8 else ""
        secs += f'<section{anchor}><h2 id="{cid}">{E(cname)}</h2><p class="sub">{E(cdesc)}</p><div class="grid">{"".join(card(p, "") for p in items[:8])}</div>{more}</section>'
    guides = "".join(f'<li><a href="guides/{g[0]}/">{E(g[1])}</a></li>' for g in G)
    dl = "".join(f'<li><a href="deals/{d[0]}/">{E(d[1])}</a></li>' for d in D)
    tl = "".join(f'<li><a href="tools/{t[0]}/">{E(t[1])}</a></li>' for t in T)
    # Holiday / newest picks (edit this list to change the homepage "picks" row)
    PICKS = [
        ("free-2027-printable-calendar", "FREE: 2027 Printable Calendar - US Letter & A4", 0, "qw00m76l30sfh8iub169hi2k7qre", ""),
        ("free-no-spend-january-tracker", "FREE: No Spend January 2027 Tracker - printable", 0, "iohvpvfb1pkmbezxqdbzocm38v9s", ""),
        ("kwvuhk", "2027 Calendar with Holidays - US & UK", 299, "4armemmhi9sf0trck2m5xa24el1k", ""),
        ("caiuhy", "2027 Habit Tracker Printable - build habits that stick", 299, "vo9asqpj6re2i8w0y08px1bu7lk0", ""),
        ("rbqvlc", "2027 Vision Board Kit Printable - goals you can see", 299, "z3avnmpuyyru2fh7ec7tcnmyo7hc", ""),
        ("2027-annual-budget-sinking-funds-planner", "Sinking Funds Tracker & 2027 Annual Budget Planner (Excel)", 799, "uxtxgnvpeucvw5ojkmdj35b255rk", ""),
        ("paycheck-budget-planner", "Biweekly Paycheck Budget Planner (Excel)", 399, "kep2p1es4dvttzaovd6l3o5wpaxj", ""),
        ("rqfnv", "New Year 2027 Activity Pack for Kids", 299, "17w7ov9n8gv1m03n4wcy3gddt0vk", ""),
    ]
    def pick_card(k):
        perm, title, cents, img, code = k
        if SALE and cents:
            code = "BLACKFRIDAY"
        url = GUM + perm + (("/" + code) if code else "")
        btxt = "Black Friday: 40% off until Dec 2" if code == "BLACKFRIDAY" else "First 20 buyers: 25% off"
        badge = f'<span style="display:inline-block;background:#fde68a;color:#7c2d12;font-size:12px;font-weight:700;padding:2px 8px;border-radius:8px;margin-bottom:6px">{btxt}</span><br>' if code else ""
        ptxt = (f'<s style="color:#94a3b8;font-size:14px;font-weight:400">${cents/100:.2f}</s> {sale(cents)}' if code == "BLACKFRIDAY" else ("FREE" if cents == 0 else (f'<s style="color:#94a3b8;font-size:14px;font-weight:400">${cents/100:.2f}</s> {xsale(cents)} <span style="font-size:12px;color:#991b1b">sale</span>' if XMAS else f"${cents/100:.2f}")))
        return (f'<div class="card"><a href="{url}" data-gumroad-overlay-checkout="true" rel="noopener"><img src="{IMG}{img}" alt="{E(title)}" loading="lazy" style="width:100%;aspect-ratio:1/1;object-fit:cover;display:block"></a>'
                f'<div style="padding:12px 14px">{badge}<b>{E(title)}</b><div class="big" style="font-size:18px;margin:6px 0">{ptxt}</div>'
                f'<a class="btn" style="padding:8px 16px;font-size:14px" href="{url}" data-gumroad-overlay-checkout="true" rel="noopener">{"Download free" if cents == 0 else "Buy now"}</a></div></div>')
    S3 = "https://pe56d.s3.amazonaws.com/"
    BFX = "/BLACKFRIDAY" if SALE else ""
    BUNDLES = [
        (GUM + "druthz" + BFX, "Family Library: 18 English & Arabic PDFs (kids books, ebooks, planners)", "$15", "$52.82", "o_1k86ltbfo1837lom1li2e1mmj91f.png"),
        (GUM + "iwbyc" + BFX, "Team Manager Excel Bundle: 6 dashboards (attendance, shifts, hiring, timesheet)", "$15", "$28.44", "o_1k86mcvhkg5d1dt12c9nke3a21f.png"),
        (GUM + "wxcihf" + BFX, "Home Admin Excel Bundle: 7 trackers (bills, home repairs, car, subscriptions)", "$15", "$32.43", "o_1k86me0gf9879qr175u1e5o1ohp1f.png"),
    ]
    bundles_html = '<section id="bundles"><h2>Best value bundles</h2><p class="sub">Several tools in one download for less than buying them one by one. Instant download, 30-day money-back guarantee.</p><div class="grid">' + "".join(
        f'<div class="card"><a href="{u}" rel="noopener"><img src="{S3}{im}" alt="{E(t)}" loading="lazy" style="width:100%;aspect-ratio:16/9;object-fit:cover;display:block"></a>'
        f'<div style="padding:12px 14px"><span style="display:inline-block;background:#fde68a;color:#7c2d12;font-size:12px;font-weight:700;padding:2px 8px;border-radius:8px;margin-bottom:6px">Bundle deal</span><br><b>{E(t)}</b>'
        f'<div class="big" style="font-size:18px;margin:6px 0"><s style="color:#94a3b8;font-size:14px;font-weight:400">{w}</s> {p}</div><a class="btn" style="padding:8px 16px;font-size:14px" href="{u}" rel="noopener">Get the bundle</a></div></div>'
        for u, t, p, w, im in BUNDLES) + '</div></section>'
    picks_html = f'<section id="picks"><h2>New Year 2027 picks: plan, budget, fresh start</h2><p class="sub">Start January organized: free 2027 calendar, habit and goal printables and budget planners. Instant download, nothing to ship.</p><div class="grid">{"".join(pick_card(k) for k in PICKS)}</div></section>'
    body = f"""<section class="hero"><div class="w"><h1>Excel Templates, Printables &amp; Planners for 2027</h1>
<p>Budget spreadsheets, small business dashboards, kids printables and English &amp; Arabic books that do the work for you. Instant download, no subscription and a 30-day money-back guarantee on every paid product.</p>
<a class="btn" href="#picks">New Year picks</a><a class="btn ghost" href="free/">Free templates</a><a class="btn ghost" href="#freetools">Free 2027 tools</a>
<div style="margin-top:18px;max-width:560px"><input id="lksearch" type="search" placeholder="Search templates, ebooks and bundles (e.g. budget, kids, arabic, invoice)" aria-label="Search products" style="width:100%;padding:12px 14px;border-radius:10px;border:0;font-size:16px"></div>
<div class="trust"><span>✓ Instant download</span><span>✓ No subscription</span><span>✓ Works in Excel &amp; Google Sheets</span><span>✓ Sample data included</span></div></div></section>
<main class="w">{chips}<section id="freetools"><h2>Free 2027 tools: start the year organized</h2><p class="sub">No sign-up, no download. Use them right in your browser.</p><div class="grid"><div class="card" style="padding:16px 18px;border-top:5px solid #0f766e"><b style="font-size:18px">52-Week Savings Challenge</b><p style="color:#475569;margin:6px 0 12px">Pick $1, $2 or $5 and print a dated chart</p><a class="btn" style="padding:8px 16px;font-size:14px" href="tools/52-week-savings-challenge-calculator/">Open free tool</a></div><div class="card" style="padding:16px 18px;border-top:5px solid #1d4ed8"><b style="font-size:18px">Savings Goal Calculator</b><p style="color:#475569;margin:6px 0 12px">How much to save each week, payday or month</p><a class="btn" style="padding:8px 16px;font-size:14px" href="tools/savings-goal-calculator/">Open free tool</a></div><div class="card" style="padding:16px 18px;border-top:5px solid #7c3aed"><b style="font-size:18px">Free Printable Sudoku</b><p style="color:#475569;margin:6px 0 12px">New puzzles every click, 1, 4 or 6 per page</p><a class="btn" style="padding:8px 16px;font-size:14px" href="tools/free-printable-sudoku/">Open free tool</a></div><div class="card" style="padding:16px 18px;border-top:5px solid #be185d"><b style="font-size:18px">Party Drink Calculator</b><p style="color:#475569;margin:6px 0 12px">How much wine, beer and ice for your party</p><a class="btn" style="padding:8px 16px;font-size:14px" href="tools/party-drink-calculator/">Open free tool</a></div><div class="card" style="padding:16px 18px;border-top:5px solid #ca8a04"><b style="font-size:18px">Free 2027 Printable Calendar</b><p style="color:#475569;margin:6px 0 12px">US Letter and A4, monthly + year at a glance</p><a class="btn" style="padding:8px 16px;font-size:14px" href="free-2027-printable-calendar/">Get it free</a></div></div></section>{picks_html}{bundles_html}<div class="cta" style="margin:8px 0 28px"><h3>Need a spreadsheet built for you?</h3><p>I build custom Excel dashboards, fix broken spreadsheets and translate Arabic and English - fixed prices from $20, fast delivery.</p><a class="btn" href="services/">See custom services</a></div><section><h2 id="tools">Free online calculators</h2><p class="sub">Quick answers in your browser, no download needed.</p><ul>{tl}</ul></section>{secs}<section><h2>Free money-saving guides</h2><ul>{guides}</ul></section><section><h2 id="deals-guides">Deals &amp; buying guides</h2><ul>{dl}</ul></section><p id="lknone" style="display:none">No match - try another word, or see <a href="free/">free templates</a>.</p></main><script>(function(){{var i=document.getElementById("lksearch");if(!i)return;i.addEventListener("input",function(){{var q=i.value.toLowerCase().trim(),n=0;document.querySelectorAll("main .card").forEach(function(c){{var m=!q||c.innerText.toLowerCase().indexOf(q)>=0;c.style.display=m?"":"none";if(m&&q)n++;}});document.querySelectorAll("main section").forEach(function(sec){{var cs=sec.querySelectorAll(".card");if(!cs.length){{sec.style.display=q?"none":"";return;}}var v=[].some.call(cs,function(c){{return c.style.display!=="none";}});sec.style.display=v?"":"none";}});document.getElementById("lknone").style.display=(q&&!n)?"":"none";}});}})();</script>"""
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "LaunchKit Labs", "url": BASE + "/",
           "sameAs": ["https://mahmoudian113.gumroad.com", "https://payhip.com/BestLaunchKitLabs", "https://contra.com/mahmoud_abuomair_7sxshnhl"]}
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "LaunchKit Labs", "url": BASE + "/"}
    page("index.html", "Excel Templates: Budget, Deal Tracker & Small Business Spreadsheets | LaunchKit Labs",
         "Excel templates, printables and planners for 2027: free budget template, small business dashboards, invoices, meal planners and English & Arabic kids books. Instant download, 30-day money-back guarantee.",
         body, jsonld=[org, site])
    urls.append(BASE + "/")

    # ---------- category pages (full list per category) ----------
    for cid, cname, cdesc in CATS:
        items = [p for p in P if p[2] == cid]
        if len(items) <= 8:
            continue
        cpath = f"c/{cid}/index.html"
        cbody = (f'<main class="w"><p class="crumb"><a href="../../">Home</a> &rsaquo; {E(cname)}</p><h1>{E(cname)}</h1>'
                 f'<p class="sub">{E(cdesc)} {len(items)} templates. Instant download, works in Excel and Google Sheets, 30-day money-back guarantee on paid products.</p>'
                 f'<div class="grid">{"".join(card(p, "../../") for p in items)}</div></main>')
        page(cpath, f"{cname}: {len(items)} Templates | LaunchKit Labs", f"{cdesc} Browse {len(items)} ready-to-use templates with instant download.", cbody)
        urls.append(BASE + f"/c/{cid}/")

    # ---------- services page (custom work on Contra) ----------
    SVC = [
        ("Fix & Clean Up Your Excel Spreadsheet in 24 Hours", "$25", "1 day", "https://contra.com/s/7FqZBQRP-fix-and-clean-up-your-excel-spreadsheet-in-24-hours",
         "Broken formulas, messy data or a spreadsheet nobody understands? Send it and get it back fixed and clean, usually within 24 hours.",
         ["Formula errors like #REF!, #N/A and #VALUE! and broken lookups fixed", "Duplicates, extra spaces, text-numbers and mixed dates cleaned", "Totals, dropdown lists and conditional formatting added", "A short note telling you exactly what changed"]),
        ("Custom Excel Dashboard for Your Business", "$79", "3 days", "https://contra.com/s/EQ2r3kEQ-custom-excel-dashboard-for-your-business-3-day-delivery",
         "A clean, automatic Excel or Google Sheets dashboard built around your own data: sales, costs, profit and the numbers that matter on one screen, without learning formulas.",
         ["KPI cards and charts for income, expenses, profit, sales by product or client", "Data sheets where you just paste new rows and everything updates", "Start Here sheet with instructions", "1 round of changes included"]),
        ("Turn Your Sales Exports into an Automatic Weekly Report", "$49", "2 days", "https://contra.com/s/2NmNUERg-turn-your-sales-exports-into-an-automatic-weekly-report",
         "Send the export from your shop, POS or payment tool and get a workbook that turns it into a weekly and monthly report every time you paste a new export.",
         ["A Paste export here sheet matched to your real export columns", "Weekly and monthly summary: revenue, orders, average order, top products or clients", "Costs and profit too, if they are in your data", "Charts and a one-page dashboard you can print or screenshot"]),
        ("Custom AI Skills & Prompt Templates for Your Business", "$39", "3 days", "https://contra.com/s/oOUYckkm-custom-ai-skills-and-prompt-templates-for-your-business",
         "Ready-to-use prompt templates and AI skills written for your business, so your team gets consistent results from ChatGPT or Claude for emails, posts, quotes and replies.",
         ["Up to 5 custom skills or prompt templates for the tasks you repeat most", "Each with your business details, tone of voice, steps, output template and a quality checklist", "Ready to upload as Skills in Claude or paste as instructions in ChatGPT"]),
        ("Arabic to English & English to Arabic Translation", "$20", "1 day", "https://contra.com/s/UFFrceRB-arabic-to-english-and-english-to-arabic-translation-24h",
         "Natural, accurate translation by a native Arabic speaker who works in English every day, usually within 24 hours.",
         ["Up to 1,000 words, Arabic to English or English to Arabic", "Websites, posts, CVs, menus, emails and short documents", "Delivered in Word, Google Docs or plain text", "1 round of small changes included"]),
    ]
    cards = "".join(f'''<div class="box" style="margin-bottom:20px"><h2 style="margin-top:0">{E(n)}</h2><div class="big">{p} <span style="font-size:15px;color:var(--mut);font-weight:400">· {d} delivery</span></div><p>{E(desc)}</p><ul class="ck">{"".join(f"<li>{E(b)}</li>" for b in bl)}</ul><a class="btn" href="{u}" rel="noopener">See details &amp; message me on Contra</a></div>''' for n, p, d, u, desc, bl in SVC)
    body = f"""<section class="hero"><div class="w"><h1>Custom Excel Dashboards &amp; Spreadsheet Help for Small Businesses</h1><p>Tell me what you track today and I build the spreadsheet for you - fast delivery, fixed price, secure payment through Contra.</p></div></section>
<main class="w" style="padding-top:24px">{cards}<div class="box faq"><h2 style="margin-top:0">Questions</h2><h3>How do I start?</h3><p>Open a service on Contra and press Message. Describe what you track today and, if you can, attach a sample of your data. I confirm the scope and price before starting.</p><h3>Is my payment safe?</h3><p>Yes. You pay securely through Contra, never by bank transfer to a stranger.</p><h3>Excel or Google Sheets?</h3><p>Either. Files are standard .xlsx without macros, so they also open in Google Sheets.</p><h3>Can you work in Arabic?</h3><p>Yes - labels, instructions and prompts can be in English, Arabic or both.</p></div></main>"""
    svcld = [{"@context": "https://schema.org", "@type": "Service", "name": n, "provider": {"@type": "Person", "name": "Mahmoud Abuomair"}, "url": u, "description": desc,
              "offers": {"@type": "Offer", "price": p.strip("$"), "priceCurrency": "USD", "url": u}} for n, p, d, u, desc, bl in SVC]
    page("services/index.html", "Custom Excel Dashboard Service for Small Business | LaunchKit Labs",
         "Hire a freelancer to build a custom Excel or Google Sheets dashboard, an automatic weekly sales report from your CSV exports, or AI prompt templates for your business. Fixed prices from $20.",
         body, jsonld=svcld)
    urls.append(BASE + "/services/")
    # ---------- affiliate program page ----------
    AFFP = [("iwbyc", "Team Manager Excel Bundle", "6 Excel templates with dashboards for managers and small-business owners."),
            ("wxcihf", "Home Admin Excel Bundle", "7 household trackers - a good fit for budgeting and family-organisation audiences."),
            ("druthz", "Family Library Bundle", "18 English and Arabic PDFs for families and teachers."),
            ("employee-shift-schedule-pto-tracker", "Employee Shift Schedule & PTO Tracker", "A weekly staff schedule and PTO tracker for small teams."),
            ("vihaee", "Money Made Simple After 50", "Money basics for readers over 50."),
            ("zqkrl", "Christmas Color by Number for Adults", "A seasonal printable for crafts and holiday audiences.")]
    JOIN = "https://mahmoudian113.gumroad.com/affiliates"
    alist = "".join(f'<li style="margin:10px 0"><a href="{GUM}{s_}" rel="noopener"><strong>{E(n)}</strong></a>{" (" + pr(BYSLUG[s_]) + ")" if s_ in BYSLUG else ""}<br><span style="color:var(--mut)">{E(t)}</span></li>' for s_, n, t in AFFP)
    afaq = [("Who pays the commission?", "Gumroad handles the payment. When someone buys through your affiliate link, Gumroad tracks the sale and pays your 50% share to your Gumroad account."),
            ("Does it cost anything to join?", "No. Joining is free - you only need a free Gumroad account."),
            ("How are referrals tracked?", "Tracking and cookies are handled by Gumroad through your personal affiliate link, so you do not need to install anything on your site."),
            ("Which products can I promote?", "All paid LaunchKit Labs products on Gumroad pay 50% commission. Free products have no commission, but they are a good way to introduce your audience to the shop.")]
    afaqhtml = "".join(f"<h3>{E(q)}</h3><p>{E(a)}</p>" for q, a in afaq)
    abody = f"""<section class="hero"><div class="w"><h1>Earn 50% Promoting Excel Templates &amp; Printables</h1><p>The LaunchKit Labs affiliate program pays a 50% commission on every paid product you refer. It is free to join with a Gumroad account.</p><a class="btn" href="{JOIN}" rel="noopener">Join the affiliate program</a></div></section>
<main class="w" style="padding-top:24px"><div class="box" style="margin-bottom:20px"><h2 style="margin-top:0">What it is</h2><p>LaunchKit Labs sells practical Excel templates, planners, calculators and printables on Gumroad. As an affiliate you share your own link to any paid product and earn <strong>50% of each sale you refer</strong>, on all paid products in the shop.</p>
<h2>Who it suits</h2><ul class="ck"><li>Bloggers writing about budgeting, productivity or home organisation</li><li>YouTubers who show spreadsheets, planners or printables</li><li>Teachers and parents sharing classroom and family resources</li><li>Budget and personal-finance creators</li><li>Small-business creators writing for managers and owners</li></ul>
<h2>How it works in 3 steps</h2><ol><li><strong>Join:</strong> open the <a href="{JOIN}" rel="noopener">LaunchKit Labs affiliate page</a> on Gumroad and sign up with a free Gumroad account.</li><li><strong>Share:</strong> use your affiliate link in a post, video description, newsletter or resource list.</li><li><strong>Earn:</strong> when someone buys a paid product through your link, you receive 50% of the sale, paid by Gumroad.</li></ol></div>
<div class="box" style="margin-bottom:20px"><h2 style="margin-top:0">Best products to promote</h2><ul style="list-style:none;padding:0">{alist}</ul><p>Browse <a href="../#all">all templates</a> to find products that match your audience.</p></div>
<div class="box faq"><h2 style="margin-top:0">Affiliate program FAQ</h2>{afaqhtml}</div>
<div class="cta"><h3>Ready to start?</h3><p>Free to join. 50% commission on every paid product.</p><a class="btn" href="{JOIN}" rel="noopener">Join on Gumroad</a></div></main>"""
    afld = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in afaq]}]
    page("affiliates/index.html", "Earn 50% Promoting Excel Templates & Printables - LaunchKit Labs Affiliate Program",
         "Join the LaunchKit Labs affiliate program free with a Gumroad account and earn 50% of every paid Excel template or printable sale you refer. Payments and tracking handled by Gumroad.",
         abody, jsonld=afld)
    urls.append(BASE + "/affiliates/")

    # ---------- free page ----------
    fr = [p for p in P if p[3] == 0]
    body = f"""<section class="hero"><div class="w"><h1>Free Excel Templates</h1><p>Download free spreadsheets for budgeting, Black Friday shopping, grocery savings and small business. No cost, instant download.</p></div></section>
<main class="w"><h2>Free downloads</h2><div class="grid">{"".join(card(p, "../") for p in fr)}</div></main>"""
    page("free/index.html", "Free Excel Templates: Budget, Black Friday & Grocery Spreadsheets | LaunchKit Labs",
         "Free Excel templates to download: simple monthly budget, Black Friday wishlist and price checker, grocery unit price calculator and small business starter pack.", body)
    urls.append(BASE + "/free/")

    # ---------- product pages ----------
    for p in P:
        slug, name, cat, cents, img, kw, desc, bullets = p
        path = f"{slug}/index.html"
        link = GUM + slug
        fr = [q for q in P if q[3] == 0 and q[2] == cat and q[0] != slug]
        if not fr:
            dflt = "free-simple-monthly-budget" if is_excel(p) else "free-2027-printable-calendar"
            fr = [q for q in P if q[0] == dflt and q[0] != slug]
        rel_items = (fr[:1] + [q for q in P if q[2] == cat and q[0] != slug and q not in fr[:1]])[:4]
        if len(rel_items) < 4:
            rel_items += [q for q in P if q[3] == 0 and q[0] != slug and q not in rel_items][:4 - len(rel_items)]
        faqs = [("How do I get it?", "Click the button to open the secure checkout on Gumroad. You get the download link instantly by email and on screen." if cents else "Click the button, enter your email on Gumroad and download it instantly. It is completely free."),
                ("Is this a subscription?", "No. It is a one-time download with no monthly fees." if cents else "No. It is free, with no subscription.")]
        if is_excel(p):
            faqs.append(("What do I need to use it?", "Microsoft Excel, or free Google Sheets (File > Import the .xlsx). It is a standard .xlsx workbook with no macros and includes sample data so you can see how it works."))
            faqs.append(("Can I edit it?", "Yes. Yellow input cells are for your own data, and categories and labels can be changed to fit you."))
        if cents:
            faqs.append(("What if it is not right for me?", "Every paid LaunchKit Labs template comes with a 30-day money-back guarantee. Just reply to your Gumroad receipt email."))
            faqs.append(("Is there a free version?", (f"Yes. Try {fr[0][1]} first - it is free and listed below under You may also like." if fr else "Yes. Free templates are on the home page under Free templates.")))
        faqs += [tuple(x) for x in PX[slug].get('faq', [])]
        tl_rel = [t for t in T if slug in (t[6], t[7])]
        toolbox = "".join(f'<div class="cta" style="margin-bottom:24px"><h3>Free calculator: {E(t[2])}</h3><p>{E(short(t[3], 170))}</p><a class="btn" href="../tools/{t[0]}/">Open the free calculator</a></div>' for t in tl_rel)
        faqhtml = "".join(f"<h3>{E(q)}</h3><p>{E(a)}</p>" for q, a in faqs)
        btn = "Download free" if cents == 0 else f"Buy now: {price(cents)}"
        pw = slug in PWYW
        if onsale(p):
            link = GUM + slug + "/BLACKFRIDAY"
            btn = f"Buy now: {sale(cents)} (40% off until Dec 2)"
        if pw:
            btn = "Get it: pay what you want"
            faqs.insert(0, ("How does pay what you want work?", f"Enter any amount you like at checkout, from $0. The suggested price is {price(cents)}. If you download it for less, a rating on Gumroad helps a small shop a lot."))
            faqhtml = "".join(f"<h3>{E(q)}</h3><p>{E(a)}</p>" for q, a in faqs)
        gl = GALLERY.get(slug, [])
        galhtml = ('<div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap">' + "".join(
            f'<img src="{IMG}{g}" alt="{E(name)} - inside page {k + 1}" loading="lazy" width="120" height="68" style="width:23%;height:auto;border-radius:8px;border:1px solid var(--line);cursor:pointer" onclick="document.getElementById(\'mainimg\').src=this.src">'
            for k, g in enumerate([img] + gl)) + '</div><p class="mut" style="font-size:13px;margin:6px 0 0">Click a picture to see inside the pack.</p>') if gl else ""
        xm = XMAS and cents > 0 and not pw and not onsale(p)
        if xm:
            ptag = f'<s style="color:var(--mut);font-size:.6em;font-weight:400">{price(cents)}</s> {xsale(cents)} <span style="display:inline-block;background:#fee2e2;color:#991b1b;font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px;vertical-align:middle">Christmas Sale -30% until Dec 26</span>'
            btn = f"Buy now: {xsale(cents)} (Christmas Sale)"
        else:
            ptag = pr(p)
        tl = ["Instant download, nothing shipped"] + (["30-day money-back guarantee"] if cents else ["Free, no subscription"]) + ["Secure checkout by Gumroad: card or PayPal"]
        trust = '<ul style="list-style:none;padding:0;margin:12px 0 0;font-size:14px;color:var(--mut)">' + "".join(f'<li style="margin:4px 0">&#10003; {E(x)}</li>' for x in tl) + '</ul>'
        sprice = xsale(cents) if xm else ("FREE" if cents == 0 else price(cents))
        sticky = (f'<style>.sbuy{{display:none}}@media(max-width:760px){{.sbuy{{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;gap:12px;align-items:center;justify-content:space-between;padding:10px 16px;background:var(--bg,#fff);border-top:1px solid var(--line,#e5e7eb);box-shadow:0 -4px 16px rgba(0,0,0,.08)}}.sbuy .btn{{margin:0;padding:10px 18px}}body{{padding-bottom:72px}}}}</style>'
                  f'<div class="sbuy"><b>{sprice}</b><a class="btn" href="{link}" data-gumroad-overlay-checkout="true" rel="noopener">{"Download free" if cents == 0 else "Buy now"}</a></div>')
        body = f"""<main class="w"><div class="crumb"><a href="../">Home</a> › <a href="../#{cat}">{E(CATNAME[cat])}</a> › {E(name)}</div>
<div class="prod"><div><img id="mainimg" src="{IMG}{img}" alt="{E(name)} preview" width="1280" height="720" style="border-radius:14px;border:1px solid var(--line)">{galhtml}</div>
<div><h1>{E(kw)}</h1><div class="big">{ptag}</div><p>{E(desc)}</p><a class="btn" href="{link}" data-gumroad-overlay-checkout="true" rel="noopener">{btn}</a>{trust}</div></div>{sticky}
<div class="prod" style="padding-top:0"><div class="box"><h2 style="margin-top:0">What's included</h2><ul class="ck">{"".join(f"<li>{E(b)}</li>" for b in bullets)}</ul></div>
<div class="box faq"><h2 style="margin-top:0">Questions</h2>{faqhtml}</div></div>
{('<div class="box" style="margin-bottom:24px"><h2 style="margin-top:0">How it works</h2><ol style="margin:0;padding-left:20px"><li>' + ('Get it free on Gumroad' if cents == 0 else 'Buy securely on Gumroad') + ' and download the file instantly.</li><li>Open it in Microsoft Excel or upload it to Google Sheets, then look through the sample data to see how it works.</li><li>Replace the sample rows with your own numbers in the input cells. The formulas do the math for you.</li></ol></div>') if is_excel(p) else ''}
{PX[slug].get('example', '')}{toolbox}<h2>You may also like</h2><div class="grid">{"".join(card(q, "../") for q in rel_items)}</div></main>"""
        prod = {"@context": "https://schema.org", "@type": "Product", "name": name, "description": desc, "image": IMG + img,
                "brand": {"@type": "Brand", "name": "LaunchKit Labs"}, "url": BASE + f"/{slug}/",
                "offers": {"@type": "Offer", "price": "0.00" if pw else f"{cents/100:.2f}", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": link, **OFFX}}
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
        crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": BASE + f"/{slug}/"}]}
        t = seo_title(kw)
        md = PX[slug].get('meta') or ((desc[:150].rsplit(" ", 1)[0] + "...") if len(desc) > 155 else desc)
        page(path, t, md, body, img=IMG + img, jsonld=[prod, faq, crumbs], typ="product")
        urls.append(BASE + f"/{slug}/")

    # ---------- guides ----------
    gl = ""
    for slug, title, desc, free_slug, paid_slug, content in G:
        f, pd = BYSLUG[free_slug], BYSLUG[paid_slug]
        body = f"""<article><div class="crumb"><a href="../../">Home</a> › <a href="../">Guides</a></div><h1>{E(title)}</h1>{content}
<div class="cta"><h3>Free download: {E(f[1])}</h3><p>{E(short(f[6], 180))}</p><a class="btn" href="../../{f[0]}/">Get it free</a></div>
<div class="cta" style="background:#eff6ff;border-color:#bfdbfe"><h3>Want the full version? {E(pd[1])}</h3><p>{E(short(pd[6], 180))}</p><a class="btn" href="../../{pd[0]}/">See {E(pd[1])}: {pr(pd)}</a></div></article>"""
        art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "datePublished": TODAY, "dateModified": TODAY,
               "author": {"@type": "Organization", "name": "LaunchKit Labs"}, "publisher": {"@type": "Organization", "name": "LaunchKit Labs"}, "image": IMG + pd[4]}
        gj = [art]
        if "FAQ</h2>" in content:
            import re as _re
            qa = _re.findall(r"<h3>(.*?)</h3><p>(.*?)</p>", content.split("FAQ</h2>", 1)[1], _re.S)
            if qa:
                gj.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": html.unescape(_re.sub(r"<[^>]+>", "", q)), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(_re.sub(r"<[^>]+>", "", a))}} for q, a in qa]})
        page(f"guides/{slug}/index.html", title, desc, body, img=IMG + pd[4], jsonld=gj, typ="article")
        urls.append(BASE + f"/guides/{slug}/")
        gl += f'<li style="margin:10px 0"><a href="{slug}/"><strong>{E(title)}</strong></a><br><span style="color:var(--mut)">{E(desc)}</span></li>'
    page("guides/index.html", "Money-Saving Guides: Budgeting, Deals & Grocery Savings | LaunchKit Labs",
         "Free step-by-step guides: Christmas budget, 52-week savings challenge, yearly budget with sinking funds, debt snowball vs avalanche, Black Friday deals and more.",
         f'<article><h1>Money-Saving Guides</h1><ul style="list-style:none;padding:0">{gl}</ul></article>')
    urls.append(BASE + "/guides/")


    # ---------- tools ----------
    tlist = ""
    XTRA = {"christmas-budget-calculator": '<div class="cta" style="background:#ecfdf5;border-color:#a7f3d0"><h3>Start saving for Christmas 2027 now</h3><p>Split next Christmas into small monthly amounts and it stops being a January shock. 12 months to go: divide your total by 12 (or by 26 if you are paid every two weeks).</p><ul>'
             '<li><a href="../../2027-annual-budget-sinking-funds-planner/">Sinking Funds Tracker &amp; 2027 Annual Budget Planner</a> - a Christmas fund, a car fund and more in one Excel file</li>'
             '<li><a href="../../guides/3-paycheck-months-2027/">Which months have 3 paychecks in 2027?</a> - put the extra paycheck into your Christmas fund</li>'
             '<li><a href="../../free-no-spend-january-tracker/">Free No Spend January 2027 Tracker</a> - recover from December spending</li></ul></div>'}
    for slug, title, h1, desc, intro, tool, paid_slug, free_slug in T:
        pd, f = BYSLUG[paid_slug], BYSLUG[free_slug]
        kofi = f'<p class="mut">Found this useful? <a href="{KOFI}" rel="noopener">Buy me a coffee on Ko-fi</a>.</p>' if KOFI else ""
        body = f"""<article><div class="crumb"><a href="../../">Home</a> \u203a <a href="../">Free calculators</a></div><h1>{E(h1)}</h1>{intro}{tool}{XTRA.get(slug, "")}
<div class="cta" style="background:#eff6ff;border-color:#bfdbfe"><h3>Want to track this every week? {E(pd[1])}</h3><p>{E(short(pd[6], 200))}</p><a class="btn" href="../../{pd[0]}/">See {E(pd[1])}: {pr(pd)}</a></div>
<div class="cta"><h3>Free download: {E(f[1])}</h3><p>{E(short(f[6], 160))}</p><a class="btn" href="../../{f[0]}/">Get it free</a></div>{kofi}</article>"""
        app = {"@context": "https://schema.org", "@type": "WebApplication", "name": title, "url": BASE + f"/tools/{slug}/", "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": desc}
        page(f"tools/{slug}/index.html", f"{h1} | Free", desc, body, img=IMG + pd[4], jsonld=[app], typ="website")
        urls.append(BASE + f"/tools/{slug}/")
        tlist += f'<li style="margin:10px 0"><a href="{slug}/"><strong>{E(h1)}</strong></a><br><span style="color:var(--mut)">{E(desc)}</span></li>'
    page("tools/index.html", "Free Online Money Calculators: Budget, Debt, Mortgage, Car & Grocery | LaunchKit Labs",
         "Free calculators: grocery unit price, Black Friday countdown, lease vs buy, debt snowball vs avalanche, mortgage payment and 50/30/20 budget.",
         f'<article><h1>Free Online Money Calculators</h1><p>No sign-up, no download. Your numbers stay in your browser.</p><ul style="list-style:none;padding:0">{tlist}</ul></article>')
    urls.append(BASE + "/tools/")

    # ---------- deals / buying guides ----------
    dlist = ""
    for slug, title, desc, intro, sections, tool_slug, paid_slug in D:
        pd = BYSLUG[paid_slug]
        tt = [t for t in T if t[0] == tool_slug]
        sec = ""
        items_ld = []
        for h, txt, items in sections:
            rows = ""
            for name, why, q in items:
                links = aff_links(q)
                rows += f'<div class="deal" style="border:1px solid #e2e8f0;border-radius:12px;padding:14px 16px;margin:12px 0"><h3 style="margin:0 0 4px">{E(name)}</h3><p style="margin:0 0 6px">{E(why)}</p>{links}</div>'
                items_ld.append(name)
            sec += f"<h2>{E(h)}</h2><p>{E(txt)}</p>{rows}"
        toolcta = f'<div class="cta"><h3>Free tool: {E(tt[0][2])}</h3><p>{E(short(tt[0][3], 160))}</p><a class="btn" href="../../tools/{tool_slug}/">Open the free calculator</a></div>' if tt else ""
        body = f"""<article><div class="crumb"><a href="../../">Home</a> \u203a <a href="../">Deals &amp; buying guides</a></div><h1>{E(title)}</h1>{DISCLOSURE}{intro}
<p><strong>Tip:</strong> prices change daily. Set a target price before you shop, compare a few stores, and check the seller rating and return policy before you buy.</p>{sec}{toolcta}
<div class="cta" style="background:#eff6ff;border-color:#bfdbfe"><h3>Plan your spending: {E(pd[1])}</h3><p>{E(short(pd[6], 180))}</p><a class="btn" href="../../{pd[0]}/">See {E(pd[1])}: {pr(pd)}</a></div></article>"""
        art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "datePublished": TODAY, "dateModified": TODAY,
               "author": {"@type": "Organization", "name": "LaunchKit Labs"}, "publisher": {"@type": "Organization", "name": "LaunchKit Labs"}, "image": IMG + pd[4]}
        page(f"deals/{slug}/index.html", title, desc, body, img=IMG + pd[4], jsonld=[art], typ="article")
        urls.append(BASE + f"/deals/{slug}/")
        dlist += f'<li style="margin:10px 0"><a href="{slug}/"><strong>{E(title)}</strong></a><br><span style="color:var(--mut)">{E(desc)}</span></li>'
    page("deals/index.html", "Deals & Buying Guides: Black Friday, Kitchen, Home Office & Gifts | LaunchKit Labs",
         "Honest buying guides to save money: what to buy on Black Friday 2026, money-saving kitchen tools, energy-saving gadgets, budget home office, Christmas gifts for him and her, Secret Santa ideas and stocking stuffers.",
         f'<article><h1>Deals &amp; Buying Guides</h1><p>Practical lists to help you spend less, plus free tools to plan every purchase.</p>{DISCLOSURE}<ul style="list-style:none;padding:0">{dlist}</ul></article>')
    urls.append(BASE + "/deals/")

    # ---------- 404, robots, sitemap ----------
    page("404.html", "Page not found | LaunchKit Labs", "Page not found.", '<article><h1>Page not found</h1><p><a href="/">Go to the home page</a></p></article>', canon=BASE + "/")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\nSitemap: {BASE}/sitemap.txt\n")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "sitemap.txt"), "w").write("\n".join(urls) + "\n")
    open(os.path.join(OUT, "llms.txt"), "w").write("# LaunchKit Labs\n\n> Low-cost printable planners, Excel templates, holiday printables, free calculators and how-to guides. Instant digital download, no subscription.\n\n## Key pages\n- [Home](" + BASE + "/): all products\n- [Guides](" + BASE + "/guides/): free how-to guides\n- [Deals](" + BASE + "/deals/): buying guides\n- [Free 2027 printable calendar](" + BASE + "/free-2027-printable-calendar/)\n\n## Products\n" + "\n".join("- [" + p[1] + "](" + BASE + "/" + p[0] + "/): $" + ("%.2f" % (p[3] / 100)) + ". " + " ".join(str(p[6]).split())[:160] for p in P) + "\n")
    return urls


if __name__ == "__main__":
    u = build()
    print(len(u), "pages ->", OUT)
