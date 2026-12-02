import json, html
import os
_here=os.path.dirname(os.path.abspath(__file__))
CFG=json.load(open(os.path.join(_here,"..","data","market.json")))
D=CFG["towns"]; Y=CFG["year"]; PY=Y-1; MON=CFG["through_month"]; UPD=CFG["updated"]; DATAUPD=CFG["data_updated"]
def pct(a,b): return (a-b)/b*100
def fmt_pct(x): 
    s=f"{x:+.1f}%"; return s.replace("+0.0%","0.0%").replace("-0.0%","0.0%")
def money(x): return f"${x:,.0f}"
def days(x): return (f"{x:g}")
for k,d in D.items():
    d["pc"]=pct(d["p26"],d["p25"]); d["sc"]=pct(d["s26"],d["s25"])
SRC = f"Source: MIBOR Broker Listing Cooperative, Market Insights (Domus Analytics), data updated {DATAUPD}. Residential sales (single family, condominium and townhouse) closed January 1 through the end of {MON} in each year, by city as listed in the MLS. Updated monthly."
def price_word(pc):
    if pc>=3: return f"up {pc:.1f}%"
    if pc<=-3: return f"down {abs(pc):.1f}%"
    if abs(pc)<0.5: return "about the same as"
    return ("up " if pc>0 else "down ")+f"{abs(pc):.1f}%"
def headline(d):
    pc,sc=d["pc"],d["sc"]
    p = "prices are up" if pc>=3 else ("prices dipped" if pc<=-2 else "prices held steady")
    s = "fewer homes sold" if sc<=-3 else ("more homes sold" if sc>=3 else "sales held steady")
    return f"{d['name']} {p} and {s} in {Y}."
def lead(d):
    pw = price_word(d["pc"])
    vs = f"{pw} {PY}" if pw.startswith("about") else f"{pw} from the same months of {PY}"
    return (f"From January through {MON} {Y}, the median sale price for homes in {d['name']} was {money(d['p26'])}, {vs}. "
            f"{d['s26']:,} homes sold, {fmt_pct(d['sc']).replace('+','up ').replace('-','down ')} from a year earlier, and the typical home went under contract in {days(d['d26'])} days.")
def read(d):
    out=[]
    if d["d26"]<d["d25"]: out.append(f"Homes are selling faster than last year ({days(d['d26'])} days vs. {days(d['d25'])}). Well-priced homes in {d['name']} are still moving quickly, so sellers who price right shouldn't expect to wait.")
    elif d["d26"]>d["d25"]+2: out.append(f"Homes are taking longer to sell than last year ({days(d['d26'])} days vs. {days(d['d25'])}). Buyers have a little more time to decide, and sellers need to price for what's selling now, not last year.")
    else: out.append(f"Homes are selling at about last year's pace ({days(d['d26'])} days). Well-priced homes still go under contract fast.")
    out.append(f"Sellers received {d['pl']:.1f}% of their list price on average, so offers are coming in close to asking. A home priced right gets close to full price. One priced high sits.")
    if d["s26"]<150: out.append(f"{d['name']} is a small market, with {d['s26']} sales so far so far in {Y}, so a few sales can move these numbers a lot. Every street is different.")
    else: out.append("Every street is different. These numbers are a starting point, not a price for your home.")
    return out
def qas(d):
    return [
     (f"What is the median home price in {d['name']}, Indiana?", f"The median sale price for homes in {d['name']} from January through {MON} {Y} was {money(d['p26'])}, {price_word(d['pc'])}{'' if price_word(d['pc']).startswith('about') else ' from'} {money(d['p25'])} in the same months of {PY}, based on MIBOR Broker Listing Cooperative data."),
     (f"How fast are homes selling in {d['name']}?", f"Homes in {d['name']} that sold in {Y} through {MON} went under contract in a median of {days(d['d26'])} days, compared with {days(d['d25'])} days in the same months of {PY}. Sellers received {d['pl']:.1f}% of list price on average."),
     (f"How many homes have sold in {d['name']} so far in {Y}?", f"{d['s26']:,} homes sold in {d['name']} from January through {MON} {Y}, compared with {d['s25']:,} in the same months of {PY}, a change of {fmt_pct(d['sc'])}."),
    ]
STYLE = """<style>
.mkt{width:100%;border-collapse:collapse;margin:0 0 8px;font-size:1rem}
.mkt caption{text-align:left;font-weight:600;font-size:1.15rem;padding:0 0 10px}
.mkt th,.mkt td{padding:10px 8px;border-bottom:1px solid #e4e0d8;text-align:left}
.mkt th{font-size:.85rem;color:#6b7178;font-weight:600}
.mkt .n{text-align:right;white-space:nowrap}
.mkt-note{color:#6b7178;font-size:.9rem;margin-top:24px;max-width:760px}
.read p{max-width:720px;line-height:1.6}
.qa{border-bottom:1px solid #e3e0da;padding:18px 0}.qa summary{cursor:pointer;font-weight:600;font-size:1.05rem}.qa p{margin:12px 0 0;max-width:720px;line-height:1.6}
.faq-wrap{max-width:820px}.townlinks{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}.townlinks a{border:1px solid #e4e0d8;padding:8px 14px;text-decoration:none}
.scroll{overflow-x:auto}
</style>"""
def page(title, desc, ld, body, datapage="market"):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="img/logo.webp">
<link rel="stylesheet" href="style.css">
{STYLE}
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body data-page="{datapage}">
<div id="site-header"></div>
{body}
<div id="site-footer"></div>
<script src="site.js"></script>
</body>
</html>
'''
pub = {"@type":"RealEstateAgent","name":"Coffey Compass Realty Group - Keller Williams","url":"https://coffeycompassrealtygroup.com/"}
order = sorted(D, key=lambda k: D[k]["name"])
townlinks = "".join(f'<a href="market-{k}.html">{D[k]["name"]}</a>' for k in order)
for k,d in D.items():
    rows = [("Median sale price", money(d["p26"]), money(d["p25"]), fmt_pct(d["pc"])),
            ("Homes sold", f"{d['s26']:,}", f"{d['s25']:,}", fmt_pct(d["sc"])),
            ("Median days to contract", days(d["d26"]), days(d["d25"]), ""),
            ("Share of list price received", f"{d['pl']:.1f}%", "", "")]
    tr="".join(f"<tr><td>{a}</td><td class='n'>{b}</td><td class='n'>{c}</td><td class='n'>{e}</td></tr>" for a,b,c,e in rows)
    q = qas(d)
    ld = [{"@context":"https://schema.org","@type":"Article","headline":f"{d['name']}, Indiana Housing Market: {Y} Year to Date","datePublished":CFG["updated_iso"],"dateModified":CFG["updated_iso"],"author":{"@type":"Person","name":"Mark Coffey"},"publisher":pub,"about":{"@type":"Place","name":f"{d['name']}, Indiana"}},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]}]
    body = f'''<header class="page-hero"><div class="wrap">
<div class="eyebrow"><a href="market.html" style="text-decoration:none">Market report</a> &middot; {d['county']} &middot; Updated {UPD}</div>
<h1>{headline(d)}</h1>
<p class="lead">{lead(d)}</p>
<div class="btns"><a class="btn solid" href="index.html#contact">What's my home worth?</a><a class="btn line" href="tel:13174009258">Call 317-400-9258</a></div>
</div></header>
<section><div class="wrap">
<div class="scroll"><table class="mkt"><caption>{d['name']}, January to {MON}</caption><thead><tr><th></th><th class="n">{Y}</th><th class="n">{PY}</th><th class="n">Change</th></tr></thead><tbody>{tr}</tbody></table></div>
<p class="mkt-note">{SRC}</p>
</div></section>
<section class="cream"><div class="wrap read">
<div class="eyebrow">Our read</div>
<h2>What it means if you're buying or selling in {d['name']}.</h2>
{"".join(f"<p>{x}</p>" for x in read(d))}
<p>Want to know what this means for your home? We'll pull the sales that matter for your street and give you a straight answer. <a href="{d['area']}">More about {d['name'] if d['area']!='areas.html' else 'the areas we serve'}</a>.</p>
</div></section>
<section><div class="wrap faq-wrap">
{"".join(f'<details class="qa"><summary>{html.escape(a)}</summary><p>{html.escape(b)}</p></details>' for a,b in q)}
<h3 style="margin-top:36px">Other towns we cover</h3>
<div class="townlinks">{townlinks}</div>
</div></section>'''
    open(f"market-{k}.html","w").write(page(f"{d['name']}, IN Housing Market {Y} | Home Prices &amp; Sales | Coffey Compass Realty Group",
        f"{d['name']}, Indiana home prices, sales and days on market for {Y} from MIBOR BLC data, with Mark Coffey's read for buyers and sellers.", ld, body))
# hub (all text generated from the data)
byp=sorted(D,key=lambda k:-D[k]['p26'])
hub_rows="".join(f"<tr><td><a href='market-{k}.html'>{D[k]['name']}</a></td><td class='n'>{money(D[k]['p26'])}</td><td class='n'>{fmt_pct(D[k]['pc'])}</td><td class='n'>{D[k]['s26']:,}</td><td class='n'>{fmt_pct(D[k]['sc'])}</td><td class='n'>{days(D[k]['d26'])}</td></tr>" for k in byp)
def joinand(n): return n[0] if len(n)==1 else ", ".join(n[:-1])+" and "+n[-1]
def names(ks): 
    n=[D[k]['name'] for k in ks]
    return n[0] if len(n)==1 else (", ".join(n[:-1])+" and "+n[-1] if n else "")
up=[k for k in sorted(D,key=lambda k:-D[k]['pc']) if D[k]['pc']>=3]
flat=[k for k in D if D[k]['pc']<3]
fewer=sum(1 for k in D if D[k]['sc']<0)
pls=[D[k]['pl'] for k in D]
dmin=min(D,key=lambda k:D[k]['d26']); dmax=max(D,key=lambda k:D[k]['d26'])
morgan_up=[k for k in up if 'Morgan' in D[k]['county']]
if up:
    h1=("Morgan County prices are rising. " if morgan_up and len(morgan_up)==len(up) else f"Prices are rising in {names(up)}. ")+("The suburbs have leveled off." if flat else "")
else:
    h1="Prices have leveled off across the area."
lead_txt=(f"From January through {MON} {Y}, median prices rose in "+joinand([f"{D[k]['name']} ({fmt_pct(D[k]['pc'])})" for k in up])+(f", while {names(flat)} held flat or dipped." if flat else ".") if up else f"From January through {MON} {Y}, median prices held flat or dipped in every town we track.")
lead_txt+=f" Fewer homes sold in {fewer} of {len(D)} towns, and sellers got {min(pls):.0f}% to {max(pls):.0f}% of list price on average."
slow=[k for k in D if D[k]['d26']>D[k]['d25']+2]
fast_up=[k for k in up]
read_html=""
if fast_up: read_html+=f"<p><strong>Selling in {names(fast_up)}:</strong> prices are up compared with last year. Price for what's selling now, and a well-prepared home should move fast.</p>"
if slow: read_html+=f"<p><strong>Buying in {names(slow)}:</strong> homes are taking longer to sell than last year, which gives buyers a bit more room to look and negotiate on homes that have sat.</p>"
read_html+="<p>Every street is different. If you want to know what this means for your home, we'll pull the sales that matter and give you a straight answer.</p>"
t3=byp[:3]
hq=[("Which towns near Mooresville, Indiana have the highest home prices?",f"Among the towns we track, {D[t3[0]]['name']} had the highest median sale price from January through {MON} {Y} at {money(D[t3[0]]['p26'])}, followed by {D[t3[1]]['name']} at {money(D[t3[1]]['p26'])} and {D[t3[2]]['name']} at {money(D[t3[2]]['p26'])}, based on MIBOR Broker Listing Cooperative data."),
    ("Where are home prices rising?",(f"In {Y} through {MON}, the median sale price rose in "+joinand([f"{D[k]['name']} ({fmt_pct(D[k]['pc'])}, to {money(D[k]['p26'])})" for k in up])+f" compared with the same months of {PY}.") if up else f"In {Y} through {MON}, no town we track saw its median sale price rise 3% or more compared with {PY}."),
    ("How fast are homes selling in these towns?",f"Median days to contract in {Y} ranged from {days(D[dmin]['d26'])} days in {D[dmin]['name']} to {days(D[dmax]['d26'])} days in {D[dmax]['name']}, and sellers received {min(pls):.0f}% to {max(pls):.0f}% of list price on average.")]
ld=[{"@context":"https://schema.org","@type":"Article","headline":f"Mooresville, Martinsville, Monrovia, Plainfield, Greenwood and Camby Housing Market {Y}","datePublished":CFG["updated_iso"],"dateModified":CFG["updated_iso"],"author":{"@type":"Person","name":"Mark Coffey"},"publisher":pub},
    {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in hq]}]
body=f'''<header class="page-hero"><div class="wrap">
<div class="eyebrow">Market report &middot; Updated {UPD}</div>
<h1>{h1}</h1>
<p class="lead">{lead_txt}</p>
<div class="btns"><a class="btn solid" href="index.html#contact">What's my home worth?</a><a class="btn line" href="tel:13174009258">Call 317-400-9258</a></div>
</div></header>
<section><div class="wrap">
<div class="scroll"><table class="mkt"><caption>{Y} year to date (January to {MON})</caption><thead><tr><th>Town</th><th class="n">Median price</th><th class="n">vs. {PY}</th><th class="n">Homes sold</th><th class="n">vs. {PY}</th><th class="n">Days to contract</th></tr></thead><tbody>{hub_rows}</tbody></table></div>
<p class="mkt-note">{SRC} Tap a town for its full report.</p>
</div></section>
<section class="cream"><div class="wrap read">
<div class="eyebrow">Our read</div>
<h2>What it means if you're buying or selling.</h2>
{read_html}
</div></section>
<section><div class="wrap faq-wrap">
{"".join(f'<details class="qa"><summary>{html.escape(a)}</summary><p>{html.escape(b)}</p></details>' for a,b in hq)}
<p class="mkt-note">More questions? See <a href="faq.html">questions buyers and sellers ask us most</a>.</p>
</div></section>'''
open("market.html","w").write(page(f"Mooresville, Martinsville, Plainfield, Greenwood &amp; Camby Housing Market {Y} | Coffey Compass Realty Group",
  f"{Y} home prices, sales and days on market for Mooresville, Martinsville, Monrovia, Plainfield, Greenwood and Camby, Indiana from MIBOR BLC data.", ld, body))
print("built", len(D), "towns +hub")
