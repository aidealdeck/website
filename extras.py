import re
"""Search/AI-search data, card pages and lead-capture blocks for the AiDealDeck site."""
import json, os

SITE = "https://aidealdeck.com"
PHONE_DISPLAY = "(414) 946-6479"
PHONE_TEL = "+14149466479"
SUBSCRIBE = "https://shop.aidealdeck.com/subscribe"
SALE_ENDS = "2027-01-31"
# Google merchant listing fields: digital download, emailed at once, 7-day refund window (reviewed).
OFFER_EXTRA = {
    "validFrom": "2026-11-24",
    "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "US",
                                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                                "merchantReturnDays": 7, "returnFees": "https://schema.org/FreeReturn",
                                "merchantReturnLink": "https://aidealdeck.com/refund/"},
    "shippingDetails": {"@type": "OfferShippingDetails",
                        "shippingRate": {"@type": "MonetaryAmount", "value": "0", "currency": "USD"},
                        "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "US"},
                        "deliveryTime": {"@type": "ShippingDeliveryTime",
                                         "handlingTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"},
                                         "transitTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"}}},
}

CARDS = [
    dict(slug="kpi-tracker", key="KPI", n="1", name="Real Estate KPI Tracker",
         short="A KPI tracker for real estate pros. It shows how many leads turn into closings at each step, and the one number to hit each week.",
         h1="Stop guessing. <em>See where your deals leak.</em>",
         sub="Your AI numbers worker counts every step from lead to closing. It gives you one number to hit each week.",
         does=["Counts every step: lead, appointment set, appointment held, signed, under contract, closed. Shows the real percent at each one",
               "You type in your goal. It tells you what to do each week to reach it",
               "Shows which lead sources turn into closings, and what each closing costs you",
               "Starts with sample averages, clearly marked. Switches to your own numbers as you add them"],
         inside=["START HERE guide (PDF)", "Your KPI Tracker workbook, blank (Excel or Google Sheets)", "Example KPI Tracker filled with sample data",
                 "The copy-and-paste setup prompt for Claude", "Setup Pack (for Claude)", "MAKE IT YOURS prompts", "Terms, short version"],
         who="Real estate pros who want to manage by numbers instead of by feel."),
    dict(slug="listing-exposure-playbook", key="LISTING", n="2", name="Listing Exposure Playbook",
         short="A 14-day listing launch plan for real estate pros, with fill-in templates and a seller dashboard that updates every week.",
         h1="Launch every listing <em>like your best one.</em>",
         sub="Your AI listing worker runs the same 14-day plan every time. Your seller gets a dashboard, updated every week.",
         does=["Tells you what to do each day for 14 days", "Gives you fill-in templates, so you are not starting from a blank page",
               "Builds a dashboard for your seller, updated every week", "Keeps a checklist so nothing gets skipped"],
         inside=["START HERE guide (PDF)", "Your Listing Launch Tracker workbook, blank", "Listing Exposure Playbook (PDF)", "Listing Templates (PDF)",
                 "Example Listing Launch Tracker filled with sample data", "The copy-and-paste setup prompt for Claude", "Setup Pack (for Claude)", "MAKE IT YOURS prompts", "Terms, short version"],
         who="Real estate pros who want a consistent listing launch and an easy way to show sellers the work."),
    dict(slug="lead-for-life-system", key="LEAD", n="3", name="Lead-for-Life System",
         short="A lead follow-up system for real estate pros: call fast, follow a set plan until they book, and track how fast you call.",
         h1="Never lose <em>a lead you paid for.</em>",
         sub="Your AI lead worker finds the leads nobody called and writes the follow-up. You read it and send it. Nothing goes out on its own.",
         does=["Gives you a follow-up plan for every new lead, until they book", "Makes a call list each day, so you know who to call",
               "Shows how fast you reach new leads", "Has a checklist of the rules for texting and calling (TCPA)"],
         inside=["START HERE guide (PDF)", "Your Lead-for-Life Plan & Call List workbook, blank", "Lead-for-Life System Playbook (PDF)",
                 "Example Plan & Call List filled with sample data", "The copy-and-paste setup prompt for Claude", "Setup Pack (for Claude)", "MAKE IT YOURS prompts", "Terms, short version"],
         who="Real estate pros who pay for leads or get more inquiries than they can follow up from memory. Claude helps you set it up. Plan extra time to build your plan in your CRM and write your own emails."),
    dict(slug="commission-gci-ledger", key="GCI", n="4", name="Commission & GCI Ledger",
         short="A commission and GCI tracker for real estate pros: every closing, fee and split in one place, so you can see what you really kept.",
         h1="Know <em>what you really kept.</em>",
         sub="Your AI money worker logs every closing, fee and split. See what you earned and what you kept, deal by deal.",
         does=["Keeps every closing with its commission, fees and splits", "Shows what you earned and what you kept, for each deal and for the year",
               "Keeps team numbers apart from your own income", "Gives you one place to check a commission statement"],
         inside=["START HERE guide (PDF)", "Your Commission Ledger workbook, blank", "Example Commission Ledger filled with sample data",
                 "The copy-and-paste setup prompt for Claude", "Setup Pack (for Claude)", "MAKE IT YOURS prompts", "Terms, short version"],
         who="Real estate pros who want one clear record of the money. It is a tracking tool, not accounting software or tax advice."),
    dict(slug="va-playbook-scorecard", key="VA", n="5", name="VA Playbook & Scorecard",
         short="Three clear jobs, a daily routine, a report each night and a score each week. For your assistant, or for Claude as your Ai assistant if you work alone.",
         h1="Give your assistant <em>a clear job and a score.</em>",
         sub="Have an assistant? It sets their three jobs, daily routine and nightly report. Work alone? Claude becomes your Ai assistant and gets the work ready for your OK.",
         does=["Gives your assistant three clear jobs", "Sets a daily routine and a report each night",
               "Scores each week, so you can see what got done", "Works if you are solo: Claude is your Ai assistant"],
         inside=["START HERE guide (PDF)", "Your VA Scorecard workbook, blank", "Real Estate VA Playbook (PDF)", "VA Templates (PDF)",
                 "Example VA Scorecard filled with sample data", "The copy-and-paste setup prompt for Claude", "Setup Pack (for Claude)", "MAKE IT YOURS prompts", "Terms, short version"],
         who="Real estate pros with an assistant, about to hire one, or working alone. Check your state's rules on what an unlicensed assistant may do."),
]


def esc(s):
    return s.replace("&", "&amp;")


def org_ld():
    return {"@type": "Organization", "@id": SITE + "/#org", "name": "AiDealDeck", "url": SITE + "/",
            "logo": SITE + "/assets/og.png?v=2", "email": "support@aidealdeck.com", "telephone": PHONE_TEL,
            "legalName": "The Showing Partner LLC",
            "description": "Do-it-yourself AI toolkits (cards) for real estate pros, set up with Claude.",
            "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_TEL, "email": "support@aidealdeck.com",
                             "contactType": "sales and customer support", "areaServed": "US", "availableLanguage": "English"}}


def offer(price, url):
    return {"@type": "Offer", "price": str(price), "priceCurrency": "USD", "availability": "https://schema.org/InStock",
            "priceValidUntil": SALE_ENDS, "url": url, "seller": {"@id": SITE + "/#org"}, **OFFER_EXTRA}


def deck_ld(url):
    return {"@type": "Product", "@id": SITE + "/#deck", "name": "The AI Agent Deck", "brand": {"@type": "Brand", "name": "AiDealDeck"},
            "category": "Real estate agent software toolkit", "image": SITE + "/assets/og.png?v=2",
            "description": "Five copy-and-paste AI cards for real estate pros (KPI Tracker, Listing Exposure Playbook, Lead-for-Life System, "
                           "Commission & GCI Ledger, VA Playbook & Scorecard) plus two bonus cards (Listing Watchdog and Morning Brief). "
                           "Claude helps you set them up. Requires the Claude desktop app and a paid Claude plan.",
            "offers": offer(49, url)}


def card_ld(c, url):
    return {"@type": "Product", "name": c["name"], "brand": {"@type": "Brand", "name": "AiDealDeck"},
            "category": "Real estate agent software toolkit", "image": SITE + "/assets/og.png?v=2", "description": c["short"],
            "isRelatedTo": {"@id": SITE + "/#deck"}, "offers": offer(19, url)}


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def video_ld(name, desc, slug, secs):
    return {"@type": "VideoObject", "name": name, "description": desc, "thumbnailUrl": f"{SITE}/assets/video/{slug}.jpg",
            "contentUrl": f"{SITE}/assets/video/{slug}.mp4", "uploadDate": "2026-11-25", "duration": f"PT{secs}S"}


def ld_script(items):
    graph = [org_ld(), {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "AiDealDeck", "publisher": {"@id": SITE + "/#org"}}] + items
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":")).replace("</", "<\\/") + "</script>"


def reviews():
    return '''<section id="reviews" class="sand" hidden><div class="wrap">
<div class="center"><div class="eyebrow" style="color:var(--gold-dark)">Real buyers</div><h2 class="h2">What real estate pros say</h2></div>
<div class="revs" id="revlist"></div>
<p class="center fine" style="margin-top:18px">Real reviews from buyers, shown with their OK. Reviewers got 10% off a future order for answering, whatever they said.</p>
</div></section>
<script>(function(){var s=document.getElementById('reviews'),l=document.getElementById('revlist');if(!s||!window.fetch)return;
function go(){fetch('__U__',{method:'POST',headers:{'Content-Type':'text/plain'},body:JSON.stringify({action:'feedback',list:1})}).then(function(r){return r.json();}).then(function(j){var a=(j&&j.reviews)||[];if(!a.length)return;a.forEach(function(r){var d=document.createElement('div');d.className='rev';var st=document.createElement('div');st.className='revst';st.setAttribute('aria-label',r.st+' of 5 stars');st.textContent=new Array(r.st+1).join('\\u2605');var p=document.createElement('p');p.textContent='\\u201c'+r.t+'\\u201d';var b=document.createElement('b');b.textContent=[r.n,r.w].filter(Boolean).join(', ')||'Verified buyer';d.appendChild(st);d.appendChild(p);d.appendChild(b);l.appendChild(d);});s.hidden=false;}).catch(function(){});}
if('requestIdleCallback' in window)requestIdleCallback(go,{timeout:4000});else setTimeout(go,2500);})();</script>'''.replace('__U__', 'https://script.google.com/macros/s/AKfycbxgjN_RQJlPgyL2hd6ZNf9QPRy020qsZmSF9f0kVub5vX9DwiadjtiLUhGkQRXyIXw/exec')

def kpiband(kpi_url, deck_url):
    return f'''<section class="leadband" id="start-free">
<div class="wrap">
<div class="lb-main">
<div class="eyebrow gold">Pick one</div>
<h2 class="h2">One card, or all 7.</h2>
<p class="lead" style="margin-left:0">The link is emailed to you right after checkout.</p>
<div class="cta-row" style="margin-top:22px"><a class="btn" href="{kpi_url}" data-buy="Real Estate KPI Tracker" data-value="19">KPI Tracker: <s class="strike sm">$49</s> $19</a>
<a class="btn" href="{deck_url}" data-buy="The AI Agent Deck" data-value="49" style="background:transparent;color:#fff;border:2px solid var(--gold)">Full Deck: <s class="strike sm">$199</s> $49</a></div>
</div>
<div class="lb-side">
<b>Have a question first?</b>
<p>Call <a href="tel:{PHONE_TEL}" data-lead="call">{PHONE_DISPLAY}</a>. Sarah answers around the clock.</p>
<p><span style="white-space:nowrap">Or email</span> <a href="mailto:support@aidealdeck.com" data-lead="email" style="white-space:nowrap">support@aidealdeck.com</a>.</p>
</div>
</div>
</section>'''

def leadband(free_url, cards=False):
    if cards:
        return leadband(free_url)
    return f'''<section class="leadband" id="start-free">
<div class="wrap">
<div class="lb-main">
<div class="eyebrow gold">Not ready?</div>
<h2 class="h2">Get a free Ai prompt every day.</h2>
<p class="lead" style="margin-left:0">One new prompt by email each day. Copy it. Paste it into Claude. Watch it work. No payment card needed.</p>
<a class="btn" style="margin-top:22px" href="/how-to/" data-daily="1">Send me the daily prompt</a>
</div>
<div class="lb-side">
<b>Have a question first?</b>
<p>Call <a href="tel:{PHONE_TEL}" data-lead="call">{PHONE_DISPLAY}</a>. Sarah answers around the clock.</p>
<p><span style="white-space:nowrap">Or email</span> <a href="mailto:support@aidealdeck.com" data-lead="email" style="white-space:nowrap">support@aidealdeck.com</a>.</p>
<p>Want to see it work? <a href="/demo/" style="white-space:nowrap">Open the live demo</a>.</p>
</div>
</div>
</section>'''


def nudge(free_url, bar=True):
    """Small slide-in offer of the free cards, shown once per visit to people who have not clicked a buy or free button."""
    solo = '' if bar else ' solo'
    mbar = '<div class="mbar" id="mbar"><a href="/how-to/" data-daily="1" class="mfree">Free daily prompt</a><a href="__DECK__" data-buy="The AI Agent Deck" data-value="49" class="mbuy">Build your Deck: $49</a></div>' if bar else ''
    return f'''<aside class="nudge" id="nudge" hidden aria-label="Free cards offer">
<button type="button" class="nx" aria-label="Close">×</button>
<b>Free daily prompt</b>
<span>One Ai prompt by email each day</span>
<a class="btn sm" href="/how-to/" data-daily="1">Get the daily prompt</a>
</aside>
<a class="freepill{solo}" id="freepill" href="/how-to/" data-daily="1"><span class="fpic">FREE<i>1</i></span><span><b>Free daily prompt</b><small>One Ai prompt by email each day.</small></span></a>
{mbar}
<script>
(function(){{var n=document.getElementById('nudge'),pill=document.getElementById('freepill');if(!n)return;var done=false;
try{{done=sessionStorage.getItem('nudge')==='1';}}catch(e){{}}
function show(){{if(done)return;done=true;try{{sessionStorage.setItem('nudge','1');}}catch(e){{}}n.hidden=false;pill.hidden=true;if(window.gtag)gtag('event','free_offer_shown',{{content_type:'nudge',content_id:location.pathname}});}}
function stop(){{done=true;try{{sessionStorage.setItem('nudge','1');}}catch(e){{}}}}
document.addEventListener('click',function(e){{if(e.target.closest('.nx')){{n.hidden=true;pill.hidden=false;return;}}if(e.target.closest('a[data-buy]'))stop();
var l=e.target.closest('a[data-lead]');if(l){{var k=l.getAttribute('data-lead');if(window.gtag)gtag('event','generate_lead',{{method:k,page:location.pathname}});if(window.fbq)fbq('track','Contact',{{method:k}});}}}});
/* The slide-in is off (owner, Nov 25): the deck shuffle is the only pop-up. The round free-cards button stays. */
}})();
</script>'''


DOES_SHORT = {'kpi-tracker': [('Counts every step', 'Lead, appointment, signed, closed. See where they drop off.'), ('One number to hit each week', "Type your goal. It tells you this week's number."), ('Your best lead sources', 'See which ones turn into closings, and what each closing costs.'), ('Make it your own', 'Tell Claude what to change: colors, numbers, layout.')], 'listing-exposure-playbook': [('A task for each day', '14 days. You always know what is next.'), ('Fill-in templates', 'Posts, emails and mailers. No blank page.'), ('Seller dashboard', 'Your seller sees the work. Updated every week.'), ('Make it your own', 'Tell Claude what to add, cut or reword.')], 'lead-for-life-system': [('A plan for every lead', 'Follow-up steps until they book.'), ('A call list each day', 'You know who to call first.'), ('See how fast you call', 'Tracks how quickly new leads hear from you.'), ('Make it your own', 'Tell Claude your steps and your wording.')], 'commission-gci-ledger': [('Every closing in one place', 'Commission, fees and splits on one line.'), ('Earned and kept', 'See both, deal by deal and for the year.'), ('Team numbers kept apart', 'Your income stays separate.'), ('Make it your own', 'Tell Claude your splits, fees and columns.')], 'va-playbook-scorecard': [('Three clear jobs', 'Your assistant knows what matters.'), ('A daily routine', 'Plus a short report each night.'), ('A score each week', 'See what got done at a glance.'), ('Make it your own', 'Tell Claude your tasks and how to score them.')]}
_DICONS = ['<path d="M4 19V9M10 19V5M16 19v-7M22 19H2"/>', '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', '<path d="M12 3l2.6 5.6 6 .8-4.4 4.2 1.1 6L12 16.8 6.7 19.6l1.1-6L3.4 9.4l6-.8z"/>', '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>']

def _file_note(x):
    t = x.lower()
    if 'start here' in t: return 'A short PDF. It walks you through each step in order.'
    if 'example' in t: return 'The same workbook filled with sample data, so you can see how yours will look.'
    if 'workbook' in t: return 'Your own blank copy, ready to fill. Works in Excel or Google Sheets.'
    if 'prompt' in t: return 'One block of text. Paste it into Claude. Claude asks you plain questions and builds it with you.'
    if 'setup pack' in t: return 'Files Claude reads for you during setup. You do not need to open them.'
    if 'playbook' in t: return 'The full plan in plain words, as a PDF.'
    if 'templates' in t: return 'Fill-in wording you can reuse, as a PDF.'
    if 'terms' in t: return 'The license and the fine print.'
    return ''

def card_page(c, urls, snip, faq_html, shop_html):
    buy = urls[c["key"]]
    does = "".join(f"<li>{snip['CHECKSM']}<span>{esc(x)}</span></li>" for x in c["does"])
    inside = "".join(f"<li>{esc(x)}</li>" for x in c["inside"])
    name = esc(c["name"])
    _ds = DOES_SHORT.get(c["slug"], [])
    gets = "".join('<div class="gt"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#C99A3E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + _DICONS[k % 4] + '</svg><b>' + esc(t[0]) + '</b><span>' + esc(t[1]) + '</span></div>' for k, t in enumerate(_ds))
    _fi = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#C99A3E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/></svg>'
    def _pk(x):
        t = x.lower()
        for a_, b_ in (("start here", "start"), ("example", "example"), ("workbook", "blank"), ("prompt", "prompt"), ("setup pack", "pack"), ("terms", "terms"), ("templates", "templates"), ("playbook", "playbook")):
            if a_ in t: return b_
        return ""
    def _pv(x):
        k = _pk(x); f = c["slug"] + "-" + k + ".jpg"
        return ("/assets/shots/prev/" + f) if (k and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "shots", "prev", f))) else ""
    files = "".join('<span class="fchip">' + _fi + '<span>' + esc(re.sub(r"\s*\(.*?\)", "", x)) + '</span></span>' for x in c["inside"])
    _t = {"KPI": "KPI<br>Tracker", "LISTING": "Listing Exposure<br>Playbook", "LEAD": "Lead-for-Life<br>System", "GCI": "Commission &amp;<br>GCI Ledger", "VA": "VA Playbook<br>&amp; Scorecard"}[c["key"]]
    fan = (snip["FAN"].replace('aria-label="The AI Agent Deck: all 7 cards"', 'aria-label="' + name + '"')
           .replace('<div class="t">The AI<br>Agent Deck</div>', '<div class="t" style="font-size:24px">' + _t + '</div>')
           .replace('All 7 cards', 'Card ' + c["n"] + ' of 5')
           .replace('<small><s>$199</s></small><b>$49</b>', '<small><s>$49</s></small><b>$19</b>'))
    assert "$199" not in fan and "Agent Deck</div>" not in fan
    _v = os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'video', c['slug'] + '.mp4'))
    vid = (f'<video controls playsinline preload="none" poster="/assets/video/{c["slug"]}.jpg?v=22" style=\"display:block;width:100%;max-width:960px;aspect-ratio:16/9;margin:28px auto 8px;border-radius:16px;border:1px solid rgba(212,175,90,.55);background:#0E1730\"><source src="/assets/video/{c["slug"]}.mp4?v=3" type="video/mp4"></video><p class="center fine" style="margin:0 0 28px">Sample data shown.</p>') if _v else ''
    howvid = ('<video controls playsinline preload="none" poster="/assets/video/start-to-finish.jpg?v=23" style="display:block;width:100%;max-width:960px;aspect-ratio:16/9;margin:28px auto 8px;border-radius:16px;border:1px solid rgba(212,175,90,.55);background:#0E1730"><source src="/assets/video/start-to-finish.mp4?v=6" type="video/mp4"></video><p class="center fine" style="margin:0 0 28px">Watch how it works. 40 seconds.</p>') if c["key"] == "KPI" else ""
    _hv = (f'<video class="hv" playsinline preload="none" poster="/assets/video/{c["slug"]}.jpg?v=22"><source src="/assets/video/{c["slug"]}.mp4?v=3" type="video/mp4"></video>') if _v else ''
    heroart = ('<div class="art hvart">' + _hv + '<p class="fine" style="margin:8px 0 0;color:#aab4d0;text-align:center">Press play. Sample data shown.</p></div>') if _v else ('<div class="art">' + fan + '</div>')
    herophone = ('<div class="hvphone">' + _hv + '</div>') if _v else ''
    if _v: vid = ''
    _sv = os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'video', c['slug'] + '-setup.mp4'))
    if _sv: vid = (f'<video controls playsinline preload="none" poster="/assets/video/{c["slug"]}-setup.jpg?v=22" style="display:block;width:100%;max-width:960px;aspect-ratio:16/9;margin:28px auto 8px;border-radius:16px;border:1px solid rgba(212,175,90,.55);background:#0E1730"><source src="/assets/video/{c["slug"]}-setup.mp4?v=4" type="video/mp4"></video><p class="center fine" style="margin:0 0 28px">' + ('Watch it work in Claude.' if c["key"]=="KPI" else 'Watch a real setup in Claude.') + ' Sample data shown.</p>')
    demo = '<a class="btn" href="/demo/" style="background:transparent;color:#fff;border:2px solid var(--gold)">Try the live demo first</a>' if c["key"] == "KPI" else ""
    return f'''<section class="hero">
<div class="wrap">
<div class="copy">
<span class="pill">Card {c["n"]} of The AI Agent Deck</span>
<h1>{c["h1"]}</h1>
<p class="sub">{esc(c["sub"])}</p>
{herophone}
<div class="cta-row">
<a class="btn" href="{buy}" data-buy="{name}" data-value="19">Get this card: <s class="strike sm">$49</s> $19 {snip["ARROW"]}</a>
{demo}
<p class="howbuy-line">Digital download. Claude helps you set it up.</p>
<div class="meta"><span data-sale>Holiday sale</span> through Jan 31.</div>
</div>
<p class="alt-buy">Want all 7 cards? <a href="{urls["DECK"]}" data-buy="The AI Agent Deck" data-value="49">Build your Deck for <s>$199</s> $49</a></p>
</div>
{heroart}
</div>
</section>

<section style="padding-top:44px">
<div class="wrap">
<div class="center"><div class="eyebrow">What it does</div><h2 class="h2">{name}</h2></div>
{vid}
<div class="gts">{gets}</div>
<p class="center" style="margin:30px 0 0"><a class="btn" href="{buy}" data-buy="{name}" data-value="19">Get this card: <s class="strike sm">$49</s> $19 {snip["ARROW"]}</a></p>
<p class="center deck-mini"><a href="{urls["DECK"]}" data-buy="The AI Agent Deck" data-value="49">Or get all 7 cards in the Deck: <s>$199</s> $49</a></p>
<div class="center" style="margin-top:44px"><div class="eyebrow">In the download</div></div>
<div class="fchips">{files}</div>
<p class="lead center" style="margin-top:32px">{esc(c["short"])}</p>
<p class="lead center" style="margin-top:14px"><b>Who it is for.</b> {esc(c["who"])}</p>
<p class="center bridge"><a href="#setup"><span>Next: how setup works</span><i aria-hidden="true">&#8595;</i></a></p>
</div>
</section>

<section class="sand" id="setup">
<div class="wrap">
<div class="center"><div class="eyebrow" style="color:var(--gold-dark)">How setup works</div><h2 class="h2">Claude helps you set it up</h2></div>
{howvid}
<div class="steps">
<div class="step"><div class="n">1</div><div><b>Download the card</b><span>The link is emailed to you right after checkout.</span></div></div>
<div class="step"><div class="n">2</div><div><b>Paste one prompt into Claude</b><span>Claude reads the Setup Pack and asks you simple questions.</span></div></div>
<div class="step"><div class="n">3</div><div><b>Pick your view</b><span>A live dashboard inside Claude that Claude helps you build, or the spreadsheet on its own. You choose.</span></div></div>
</div>
<p class="center" style="margin:28px 0 0"><a class="btn" href="{buy}" data-buy="{name}" data-value="19">Get this card: <s class="strike sm">$49</s> $19 {snip["ARROW"]}</a></p>
<p class="center deck-mini"><a href="{urls["DECK"]}" data-buy="The AI Agent Deck" data-value="49">Or get all 7 cards in the Deck: <s>$199</s> $49</a></p>
<p class="center fine" style="margin-top:16px">Needs the Claude app and a paid Claude plan, sold by Anthropic. <a href="/demo/">Try the live demo</a>.</p>
</div>
</section>

{shop_html}

<section>
<div class="narrow">
<h2 class="h2 center">Straight answers</h2>
{faq_html}
</div>
</section>'''


def llms_txt(cards, faq):
    lines = ["# AiDealDeck", "",
             "> AiDealDeck puts AI to work in your business with copy-and-paste prompts for Claude. You set it up yourself, at a fraction of what it costs to hire someone to do it for you. A done-for-you service is coming for those who want it. Today it is built for real estate pros. Each product is called a card: a spreadsheet, a playbook and a copy-and-paste prompt that sets up a Claude agent on a schedule. "
             "The buyer pastes the prompt into Claude (Anthropic's AI assistant) and Claude helps them set the tool up, with the option of a live dashboard built inside Claude.", "",
             "AiDealDeck is a brand of The Showing Partner LLC (Wisconsin, USA). It is independent and is not made or endorsed by Anthropic.", "",
             "## Products", "",
             f"- [The AI Agent Deck]({SITE}/): all five cards plus two bonus cards. Holiday sale: $49 through January 31, 2027."]
    for c in cards:
        lines.append(f"- [{c['name']}]({SITE}/cards/{c['slug']}/): {c['short']} Holiday sale: $19 through January 31, 2027.")
    lines += [f"- [Bonus cards: Listing Watchdog and Morning Brief]({SITE}/free/): included in The Ai Agent Deck. Listing Watchdog tells an agent when an address they are watching lists with another agent. Morning Brief is one short summary from Claude each morning.",
              f"- [Live demo]({SITE}/demo/): a playable sample of the KPI dashboard, with sample data.", "",
              "## What buyers need", "",
              "- The Claude desktop app and a paid Claude plan (sold separately by Anthropic; heavier use may need a higher plan)",
              "- Google Sheets or Excel", "- A CRM is optional", "",
              "## Facts", ""]
    lines += [f"- {q} {a}" for q, a in faq]
    lines += ["", "## Contact", "", "- Email: support@aidealdeck.com", f"- Phone: {PHONE_DISPLAY} (answered around the clock)",
              f"- Terms: {SITE}/terms/", f"- Privacy: {SITE}/privacy/", ""]
    return "\n".join(lines)


def faq_page(groups):
    import re as _re
    blocks = []
    nav = []
    deck_btn = '<p class="center" style="margin:18px 0 0"><a class="btn sm" href="https://buy.stripe.com/28E00j8WD1na6ur54ldQQ00" data-buy="The AI Agent Deck" data-value="49">Build your Deck: <s class="strike sm">$199</s> $49</a></p>'
    for cat, items in groups:
        gid = "q-" + _re.sub(r"[^a-z0-9]+", "-", cat.lower()).strip("-")
        nav.append(f'<a href="#{gid}">{esc(cat)}</a>')
        rows = "".join(f'<details data-k="{esc(k)}"><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a, k in items)
        blocks.append(f'<div class="faqgroup" id="{gid}"><h2 class="h3">{esc(cat)}</h2><div class="faq">{rows}</div>{deck_btn}</div>')
    nav = '<nav class="tipnav" aria-label="Jump to a group" style="margin-top:0">' + "".join(nav) + '</nav>' 
    return f'''<section class="hero" style="padding-bottom:56px">
<div class="wrap" style="display:block;max-width:820px;text-align:center"><div class="copy" style="max-width:none">
<span class="pill">Answers</span>
<h1>Questions, <em>answered straight.</em></h1>
<p class="sub" style="margin-left:auto;margin-right:auto">Type your question. If we do not have an answer yet, we will see what you asked and add it.</p>
<form class="faqsearch" role="search" onsubmit="return false" style="justify-content:center"><input id="faqq" type="search" placeholder="Try: refund, CRM, dashboard" aria-label="Search the questions" autocomplete="off"><span id="faqcount" aria-live="polite"></span></form>
</div></div>
</section>
<section>
<div class="narrow">
{nav}
<div id="faqmiss" class="faqmiss" hidden><b>We do not have that one yet.</b> We have noted your question and will add an answer. For an answer now, call <a href="tel:{PHONE_TEL}" data-lead="call">{PHONE_DISPLAY}</a> or email <a href="mailto:support@aidealdeck.com" data-lead="email">support@aidealdeck.com</a>.</div>
{"".join(blocks)}
</div>
</section>
<script>
(function(){{var q=document.getElementById('faqq'),miss=document.getElementById('faqmiss'),cnt=document.getElementById('faqcount');if(!q)return;
var items=[].slice.call(document.querySelectorAll('.faqgroup details'));var stop={{the:1,a:1,an:1,is:1,it:1,do:1,does:1,i:1,to:1,of:1,and:1,or:1,can:1,my:1,you:1,what:1,how:1,for:1,with:1,in:1,on:1,me:1,will:1,be:1,this:1,that:1,are:1,if:1,get:1,have:1}};
items.forEach(function(d){{d._t=(d.textContent+' '+d.getAttribute('data-k')).toLowerCase().replace(/\s/g,' ');}});
var timer=null,last='';
function run(){{var raw=q.value.trim().toLowerCase();var words=raw.split(/[^a-z0-9$]+/).filter(function(w){{return w.length>1&&!stop[w];}});var n=0;
items.forEach(function(d){{var hit=!words.length||words.some(function(w){{return d._t.indexOf(w.replace(/s$/,''))>-1;}});d.hidden=!hit;if(hit)n++;if(words.length&&hit&&n<=1)d.open=true;}});
document.querySelectorAll('.faqgroup').forEach(function(g){{g.hidden=!g.querySelector('details:not([hidden])');}});
miss.hidden=!(raw&&n===0);cnt.textContent=raw?(n+(n===1?' answer':' answers')):'';
clearTimeout(timer);if(raw.length>2){{timer=setTimeout(function(){{if(raw===last)return;last=raw;if(window.gtag)gtag('event','view_search_results',{{search_term:(n?'':'MISS: ')+(window.ADD_SCRUB?ADD_SCRUB(raw):raw).slice(0,90),content_type:n?'faq_hit':'faq_miss',value:n}});}},1500);}}}}
q.addEventListener('input',run);
document.addEventListener('toggle',function(e){{var d=e.target;if(d.tagName==='DETAILS'&&d.open&&d.closest('.faqgroup')&&window.gtag)gtag('event','faq_open',{{content_type:'faq_open',content_id:d.querySelector('summary').textContent.slice(0,90)}});}},true);
}})();
</script>'''


CHAT_URL = "https://script.google.com/macros/s/AKfycbxgjN_RQJlPgyL2hd6ZNf9QPRy020qsZmSF9f0kVub5vX9DwiadjtiLUhGkQRXyIXw/exec"


def after_free(urls):
    """Shown on the site right after someone clicks a free-cards button. The free checkout opens in a new tab;
    the offer shows first (Deck, then one card); the last No thanks goes to the free checkout."""
    cards = "".join('<a class="no" href="%s" data-buy="%s" data-value="19">%s: $19</a>' % (urls[c["key"]], c["name"].replace("&", "&amp;"), c["name"].replace("&", "&amp;")) for c in CARDS)
    html = """<dialog id="offer" aria-labelledby="offer-h">
<form method="dialog"><button class="x" aria-label="Close">×</button></form>
<div data-step="email">
<div class="eyebrow">2 free cards + a free daily prompt</div>
<h2 id="offer-h" class="h2" style="font-size:28px">Where should we send your free cards?</h2>
<p class="lead" style="font-size:16px">Listing Watchdog + Morning Brief, right away. Plus one free Ai prompt by email every day. No payment card.</p>
<form id="offer-form" style="margin-top:16px"><input type="email" name="email" required maxlength="120" placeholder="Your email address" autocomplete="email" aria-label="Your email address" style="width:100%;box-sizing:border-box;padding:15px 14px;font:inherit;font-size:17px;border:2px solid var(--navy);border-radius:10px">
<input name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
<button class="btn block" type="submit" style="margin-top:12px">Email me my free cards</button></form>
<p class="fine" id="offer-msg" aria-live="polite" style="margin-top:10px"></p>
<p class="fine" style="margin-top:6px">By sending, you agree to our <a href="/terms/">Terms</a> and <a href="/privacy/">Privacy</a>. We email your cards, then one free prompt a day, plus a few tips and offers. Unsubscribe in one click.</p>
</div>
<div data-step="deck" hidden>
<div class="eyebrow">Sent. Check your email in a minute.</div>
<h2 class="h2" style="font-size:28px">Want the rest of the cards for <s class="strike sm">$199</s> $49?</h2>
<p class="lead" style="font-size:16px">The Deck has five more cards: your numbers, listings, new leads, money and assistant. Your two free cards are included.</p>
<a class="btn block" style="margin-top:20px" href="__DECK__" data-buy="The AI Agent Deck" data-value="49">Yes, get the Deck: $49</a>
<button type="button" class="no" data-next>No thanks</button>
<p class="fine" style="margin-top:10px">Holiday sale through Jan 31.</p>
</div>
<div data-step="card" hidden>
<div class="eyebrow">One more idea</div>
<h2 class="h2" style="font-size:28px">Just one card for <s class="strike sm">$49</s> $19?</h2>
<p class="lead" style="font-size:16px">Pick the one that helps you most.</p>
__CARDS__
<button type="button" class="no" data-next style="margin-top:18px;border-style:dashed">No thanks, I am all set</button>
<p class="fine" style="margin-top:10px">$19 in the Holiday sale through Jan 31.</p>
</div>
</dialog>
<script>
(function(){var d=document.getElementById('offer');if(!d||!d.showModal)return;var i=0,steps=['email','deck','card'],fallback='',f=document.getElementById('offer-form'),msg=document.getElementById('offer-msg');
function show(){d.querySelectorAll('[data-step]').forEach(function(s){s.hidden=s.getAttribute('data-step')!==steps[i];});}
if(location.hash==='#get'){setTimeout(function(){if(!document.querySelector('dialog[open]')){fallback='__FREEURL__';i=0;show();d.showModal();try{f.email.focus();}catch(x){}}},400);}
window.ADD_offerFrom=function(n){i=n;show();if(!d.open)d.showModal();if(window.gtag)gtag('event','free_offer_shown',{content_type:'after_pick',content_id:location.pathname});};
document.addEventListener('click',function(e){
var a=e.target.closest('a[data-buy="Free bonus cards"],a[href="/free/"]');
if(a&&!d.open){e.preventDefault();fallback=a.href;i=0;show();msg.textContent='';d.showModal();f.email.focus();if(window.gtag)gtag('event','free_offer_shown',{content_type:'after_free',content_id:location.pathname});return;}
var sc=e.target.closest('a.single,.pcgrid.five .pc a.btn,a.btn[data-value="19"]');
if(sc&&sc.closest('dialog'))sc=null;
if(sc&&!d.open){e.preventDefault();single=sc.href;deckMode(true);i=1;show();d.showModal();if(window.gtag)gtag('event','free_offer_shown',{content_type:'before_single',content_id:location.pathname});return;}
if(e.target.closest('#offer [data-next]')){if(single){var u=single;single=null;d.close();location.href=u;return;}i++;if(i>=steps.length)d.close();else show();}});
var single=null,DK=d.querySelector('[data-step="deck"]'),dkE=DK.querySelector('.eyebrow'),dkH=DK.querySelector('h2'),dkL=DK.querySelector('.lead'),dkN=DK.querySelector('[data-next]'),dk0=[dkE.innerHTML,dkH.innerHTML,dkL.innerHTML,dkN.innerHTML];
function deckMode(on){if(on){dkE.textContent='Before you check out';dkH.innerHTML='Want all 7 cards for <s class="strike sm">$199</s> $49?';dkL.textContent='The Deck has this card and four more, plus two bonus cards and a free daily prompt.';dkN.textContent='No thanks, just this card';}else{dkE.innerHTML=dk0[0];dkH.innerHTML=dk0[1];dkL.innerHTML=dk0[2];dkN.innerHTML=dk0[3];}}
d.addEventListener('close',function(){single=null;deckMode(false);});
f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button');b.disabled=true;msg.textContent='Sending...';
var ac=window.AbortController?new AbortController():null,slow=setTimeout(function(){msg.textContent='Still sending. One moment.';},5000),kill=setTimeout(function(){if(ac)ac.abort();},22000);function done(){clearTimeout(slow);clearTimeout(kill);}
fetch('__CHAT_URL__',{method:'POST',credentials:'omit',signal:ac?ac.signal:undefined,body:JSON.stringify({action:'free',email:f.email.value,website:f.website.value,page:location.pathname})}).then(function(r){return r.json();}).then(function(j){done();b.disabled=false;
if(j&&j.ok){msg.textContent='';if(window.gtag)gtag('event','generate_lead',{method:'free_cards_email',page:location.pathname});if(window.fbq)fbq('track','Lead',{content_name:'Free bonus cards'});i=1;show();}
else if(j&&j.error==='email'){msg.textContent='That email address does not look right. Please check it.';}
else{msg.innerHTML='We could not send it just now. <a href="'+fallback+'">Get the free cards here instead</a>.';}
}).catch(function(){done();b.disabled=false;msg.innerHTML='We could not send it just now. <a href="'+fallback+'">Get the free cards here instead</a>.';});});
})();
</script>"""
    return html.replace("__DECK__", urls["DECK"]).replace("__CARDS__", cards).replace("__CHAT_URL__", CHAT_URL).replace("__FREEURL__", urls["FREE"])


def chat():
    """Sarah, the site's AI assistant. Local intents first (lead capture, the tip, reviews, CRMs), then the script's
    AI answer, then the FAQ. Sale lines here are plain strings so the price-switch tasks can edit them."""
    html = """<button type="button" class="chatbtn" id="chatbtn" aria-controls="chatbox" aria-expanded="false"><span class="chatav"><svg class="chatglyph" viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#13203F" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-8 8H8l-5 3 1.5-4.5A8 8 0 1 1 21 12z"/></svg><img src="/assets/brand/sarah.jpg" alt="" width="52" height="52" referrerpolicy="no-referrer" onerror="this.remove()"><i></i><em>1</em></span><span class="chattx"><b>Chat with Sarah</b><small id="chatteaser">Hi! I have a Holiday sale tip for you.</small></span></button>
<section class="chatbox" id="chatbox" data-clarity-mask="true" hidden aria-label="Chat with Sarah, the AiDealDeck AI assistant">
<header><img class="chathead" src="/assets/brand/sarah.jpg" alt="" width="40" height="40" referrerpolicy="no-referrer" onerror="this.remove()"><div style="flex:1"><b>Sarah Hill</b><span>AI assistant for AiDealDeck</span></div><button type="button" class="cx" id="chatx" aria-label="Close chat">×</button></header>
<div class="chatlog" id="chatlog" aria-live="polite"></div>
<div class="chatcta"><a class="btn sm" href="https://buy.stripe.com/28E00j8WD1na6ur54ldQQ00" data-buy="The AI Agent Deck" data-value="49">Build your Deck: <s class="strike sm">$199</s> $49</a><a class="chatcta-2" href="/how-to/" data-daily="1">Free daily prompt</a></div>
<form id="chatform" autocomplete="off"><input id="chatq" type="text" maxlength="300" placeholder="Type your question" aria-label="Type your question"><button type="submit">Send</button></form>
<p class="chatfine">Sarah is an AI assistant, not a person. Your messages go to our AI provider (xAI) and are stored to answer you and improve our help. Do not share private or payment details. <a href="/privacy/">Privacy</a></p>
</section>
<script>
(function(){var URL_='__CHAT_URL__';var btn=document.getElementById('chatbtn'),box=document.getElementById('chatbox'),log=document.getElementById('chatlog'),form=document.getElementById('chatform'),inp=document.getElementById('chatq');
if(!btn||!box)return;var hist=[],faq=null,busy=false,greeted=false;
var TIP='Holiday sale: the full Deck is $49 through Jan 31.';
var FREE_LINE=' Want a free Ai prompt by email every day? Type your email and I will sign you up.';
function ev(n,p){if(window.gtag)gtag('event',n,p||{});}
function add(who,html,isText){var d=document.createElement('div');d.className='cm '+who;if(who==='s')html=String(html).replace(/\\bAI\\b(?![^<]*>)/g,'Ai');if(isText)d.textContent=html;else d.innerHTML=html;log.appendChild(d);log.scrollTop=log.scrollHeight;return d;}
function say(t,id){add('s',t,true);hist.push({role:'assistant',content:t});ev('chat_message',{content_type:'chat',content_id:id||'local'});}
function open_(){box.hidden=false;btn.setAttribute('aria-expanded','true');btn.hidden=true;if(!greeted){greeted=true;add('s','Hi, I am Sarah, the Ai assistant for AiDealDeck. '+TIP+' What can I help with?',true);(function(){var q=document.createElement('div');q.className='cq';[['What does it do?',0,'What does it really do, step by step?'],['What do I need?',0,'What do I need to use a card?'],['How much is it?',0,'How much does it cost?'],['Free daily prompt',1]].forEach(function(x){var b=document.createElement('button');b.type='button';b.textContent=x[0];b.addEventListener('click',function(){q.remove();if(x[1]){close_();var d=document.querySelector('[data-daily]');if(d)d.click();return;}add('u',x[0],true);hist.push({role:'user',content:x[0]});loadFaq().then(function(){var hit=null;(faq||[]).forEach(function(f){if(f.q===x[2])hit=f;});if(hit){add('s',hit.a);hist.push({role:'assistant',content:hit.a.replace(/<[^>]+>/g,'')});ev('chat_message',{content_type:'chat',content_id:'chip'});}else{inp.value=x[2];var f=document.getElementById('chatform');if(f.requestSubmit)f.requestSubmit();else f.dispatchEvent(new Event('submit',{cancelable:true}));}});});q.appendChild(b);});log.appendChild(q);})();var bd=btn.querySelector('.chatav em');if(bd)bd.remove();btn.classList.add('seen');ev('chat_open',{content_type:'chat',content_id:location.pathname});}if(!(window.matchMedia&&matchMedia('(hover:none)').matches))inp.focus();}
function close_(){box.hidden=true;btn.hidden=false;btn.setAttribute('aria-expanded','false');}
btn.addEventListener('click',open_);document.getElementById('chatx').addEventListener('click',close_);
var STOP={the:1,a:1,an:1,is:1,are:1,'do':1,does:1,i:1,to:1,it:1,of:1,and:1,or:1,my:1,me:1,you:1,your:1,what:1,how:1,can:1,'for':1,'in':1,on:1,'with':1,'this':1,that:1,be:1,have:1,'if':1,get:1,will:1,there:1,about:1,not:1,no:1,just:1,some:1,today:1,please:1,also:1,any:1,all:1,but:1,so:1,we:1,us:1,our:1,they:1,them:1,when:1,where:1,which:1,who:1,why:1,would:1,could:1,should:1,like:1,want:1,need:1,know:1,one:1,up:1,out:1,from:1,by:1,at:1,as:1,into:1,than:1,then:1,now:1,yet:1,still:1,even:1,really:1,very:1,much:1,more:1,most:1,ok:1,okay:1,hi:1,hello:1,hey:1,thanks:1,thank:1,am:1,was:1,were:1,did:1,has:1,had:1,its:1,im:1,ive:1,dont:1,cant:1,before:1,after:1};
function words(t){return (t||'').toLowerCase().replace(/<[^>]+>/g,' ').replace(/[^a-z0-9$ ]/g,' ').split(/ +/).filter(function(w){return w.length>1&&!STOP[w];});}
function fromFaq(q){var qs=words(q),best=null,bs=0;if(!faq)return null;var AL=[[/how much|price|pricing|cost|\\$/i,'How much does it cost?'],[/workers?|robots?|agents?/i,'What does each worker do?'],[/daily prompt|free prompt/i,'What is the free daily prompt?']],hit=null;AL.forEach(function(x){if(!hit&&x[0].test(q))faq.forEach(function(f){if(f.q===x[1])hit=f;});});if(hit&&qs.length<6)return hit;if(!qs.length)return null;
faq.forEach(function(f){var qw=words(f.q),kw=words(f.k),aw=words(f.a),s=0;qs.forEach(function(w){if(qw.indexOf(w)>-1)s+=3;if(kw.indexOf(w)>-1)s+=3;if(aw.indexOf(w)>-1)s+=1;});s=s/Math.sqrt(qs.length);if(s>bs){bs=s;best=f;}});
return bs>=2.6?best:null;}
function loadFaq(){if(faq)return Promise.resolve();return fetch('/faq.json').then(function(r){return r.json();}).then(function(j){faq=j;}).catch(function(){faq=[];});}
function fallback(q,wait){loadFaq().then(function(){var f=fromFaq(q);log.removeChild(wait);
if(f){add('s',f.a+' <a href="/faq/">More answers</a>');hist.push({role:'assistant',content:f.a.replace(/<[^>]+>/g,'')});ev('chat_message',{content_type:'chat',content_id:'faq'});}
else{add('s','I am not sure about that one. Email <a href="mailto:support@aidealdeck.com" data-lead="email">support@aidealdeck.com</a> or call <a href="tel:+14149466479" data-lead="call">(414) 946-6479</a> and the team will answer. If you would like a free Ai prompt by email every day, type your email here.');ev('view_search_results',{search_term:'MISS: chat: '+(window.ADD_SCRUB?ADD_SCRUB(q):q).slice(0,80)});ev('chat_message',{content_type:'chat',content_id:'miss'});}
busy=false;});}
var EMAIL_RE=/[^\\s@<>,;:"']+@[^\\s@<>,;:"']+\\.[a-z]{2,}/i;
var LEAD_RE=/\\b(remind|reminder|send (me|it|that|some|more|over)|email (me|it|that|this|them|over)|e-?mail me|more (info|information|details)|not ready|maybe later|think about it|think it over|follow ?up with me|keep me (posted|updated|in the loop)|newsletter|notify me|get back to me|contact me|reach out|sign me up|mailing list|put me on|save (this|it) for later|come back)\\b/i;
var DL_RE=/\\b(download|receipt|didn.?t (get|receive)|did not (get|receive)|never (got|received|came|arrived)|haven.?t (got|gotten|received)|spam|junk|bought|purchased|my order|paid|zip|file)\\b/i;
var TIP_RE=/\\b(the tip|your tip|a tip|what tip|which tip|holiday sale|black friday|cyber monday)\\b/i;
var REV_RE=/\\b(reviews?|testimonials?|ratings?|references?|anyone (else )?(use|used|using|tried|bought)|track record|legit|scam)\\b/i;
var CRM_RE=/\\b(follow ?up ?boss|fub|kv ?core|lofty|chime|boom ?town|sierra interactive|sierra|lion ?desk|wise agent|real ?geeks|cinc|brivity|hubspot|salesforce|top producer|ixact|realvolve|propertybase|kw command|cloze|placester|ylopo|market leader|bold ?trail|monday\\.com|pipedrive|zoho)\\b/i;
var CRMVS_RE=/\\bcrm\\b.*\\b(dashboard|report|reports|already|differ|different|difference|instead|versus|vs)\\b|\\b(dashboard|report|reports|already|differ|different|difference|instead|versus|vs)\\b.*\\bcrm\\b/i;
function sendFree(email,wait){var ac=window.AbortController?new AbortController():null,kill=setTimeout(function(){if(ac)ac.abort();},20000);
fetch(URL_,{method:'POST',credentials:'omit',signal:ac?ac.signal:undefined,body:JSON.stringify({action:'daily',email:email,website:'',page:location.pathname,source:'chat'})}).then(function(r){return r.json();}).then(function(j){clearTimeout(kill);log.removeChild(wait);
if(j&&j.ok){try{localStorage.setItem('addEm',String(email).toLowerCase());localStorage.setItem('dpDone','1');}catch(x){}say('Done. Your first free prompt is on its way to '+email+', and you get a new one each day. Check your inbox in a minute (and spam, just in case). Anything else I can help with?','lead');ev('generate_lead',{method:'chat_email',page:location.pathname});if(window.fbq)fbq('track','Lead',{content_name:'Daily prompt (chat)'});}
else if(j&&j.error==='email'){say('That address does not look right. Can you type it again?','lead_retry');}
else{add('s','I could not send that just now. Tap the free-cards button on this page, or email <a href="mailto:support@aidealdeck.com" data-lead="email">support@aidealdeck.com</a> and the team will send them.');}
busy=false;}).catch(function(){clearTimeout(kill);log.removeChild(wait);add('s','I could not send that just now. Tap the free-cards button on this page, or email <a href="mailto:support@aidealdeck.com" data-lead="email">support@aidealdeck.com</a> and the team will send them.');busy=false;});}
function local(q){var m;
if(TIP_RE.test(q)&&!DL_RE.test(q))return TIP+FREE_LINE;
if(LEAD_RE.test(q)&&!DL_RE.test(q))return 'Happy to. What is your email? I will sign you up for the free daily prompt: one Ai prompt by email every day. One click unsubscribes.';
var parts=[];
if(CRMVS_RE.test(q))parts.push('Most CRM dashboards show activity: calls, emails, tasks. The KPI Tracker shows conversion. It counts lead, appointment set, appointment held, signed, under contract and closed, with the real percentage at each step. Then it works out the one weekly number to hit for the goal you type in, and shows which lead sources turn into closings. If Claude can read your CRM or a spreadsheet export from it, the numbers come across without retyping.');
else if((m=CRM_RE.exec(q)))parts.push('Yes, you keep '+m[0]+'. If Claude has a connector for it, Claude reads it directly. If not, you export a spreadsheet from '+m[0]+' and Claude works from that. Every card comes with its own workbook too.');
if(REV_RE.test(q))parts.push('We are new (launched November 2026), so reviews are just coming in. The first ones will show on the homepage as buyers send them, with their OK. Until then you can judge the work for free: play with the live dashboard demo at aidealdeck.com/demo and sign up for the free daily prompt.');
if(parts.length)return parts.join(' ')+FREE_LINE;
return null;}
form.addEventListener('submit',function(e){e.preventDefault();var q=inp.value.trim();if(!q||busy)return;busy=true;inp.value='';add('u',q,true);hist.push({role:'user',content:q});
var em=EMAIL_RE.exec(q);if(em&&!DL_RE.test(q)){var w0=add('s','One moment...',true);sendFree(em[0],w0);return;}
var loc=local(q);if(loc){say(loc,'local');busy=false;return;}
var wait=add('s','...',true);
var done=false,slow=setTimeout(function(){if(!done)wait.textContent='One moment, still thinking...';},5000),t=setTimeout(function(){if(!done){done=true;clearTimeout(slow);fallback(q,wait);}},14000);
fetch(URL_,{method:'POST',credentials:'omit',body:JSON.stringify({action:'chat',q:q,history:hist.slice(-7,-1),page:location.pathname})}).then(function(r){return r.json();}).then(function(j){if(done)return;done=true;clearTimeout(t);clearTimeout(slow);if(j&&j.ok&&j.answer){wait.textContent=j.answer;hist.push({role:'assistant',content:j.answer});ev('chat_message',{content_type:'chat',content_id:'ai'});busy=false;}else{fallback(q,wait);}}).catch(function(){if(done)return;done=true;clearTimeout(t);clearTimeout(slow);fallback(q,wait);});});
})();
</script><script>document.querySelectorAll('video[poster]').forEach(function(v){v.controls=false;v.removeAttribute('controls');v.style.cursor='pointer';v.addEventListener('click',function(ev){if(!v.controls){ev.preventDefault();v.controls=true;var p=v.play();if(p&&p.catch)p.catch(function(){});if(window.gtag)gtag('event','video_play',{page:location.pathname,video:(v.currentSrc||'').split('/').pop()});}});});(function(){var cur=null,ph=null,bd=null;function shrink(){if(!cur)return;try{cur.pause();}catch(x){}cur.classList.remove('vbig');if(ph&&ph.parentNode)ph.parentNode.removeChild(ph);if(bd&&bd.parentNode)bd.parentNode.removeChild(bd);cur=ph=bd=null;}function grow(v){if(cur===v)return;shrink();if(window.innerWidth<700||location.pathname==='/')return;ph=document.createElement('div');ph.className='vph';ph.style.height=v.offsetHeight+'px';ph.style.width=v.offsetWidth+'px';var cs=getComputedStyle(v);ph.style.margin=cs.margin;v.parentNode.insertBefore(ph,v);bd=document.createElement('div');bd.className='vbd';bd.addEventListener('click',shrink);document.body.appendChild(bd);v.classList.add('vbig');cur=v;}document.querySelectorAll('video[poster]').forEach(function(v){v.addEventListener('play',function(){grow(v);});v.addEventListener('ended',shrink);});document.addEventListener('keydown',function(e){if(e.key==='Escape')shrink();});})();(function(){if(location.pathname!=='/')return;document.querySelectorAll('video[poster*="kpi-tracker-setup"]').forEach(function(v){var par=v.parentNode;if(getComputedStyle(par).position==='static')par.style.position='relative';var b=document.createElement('span');b.setAttribute('aria-hidden','true');b.style.cssText='position:absolute;transform:translate(-100%,-100%);pointer-events:none;z-index:2;display:none;text-align:center;font:700 12px/1 Space Grotesk,sans-serif;letter-spacing:.12em;color:#D4AF5A';b.innerHTML='<span style="display:block;position:relative;width:13%;min-width:40px;max-width:88px;aspect-ratio:1;box-sizing:border-box;border:4px solid #D4AF5A;border-radius:50%;background:rgba(14,23,48,.88);box-shadow:0 8px 24px rgba(0,0,0,.5)"><span style="position:absolute;left:54%;top:50%;transform:translate(-50%,-50%);border-style:solid;border-width:.9em 0 .9em 1.5em;border-color:transparent transparent transparent #D4AF5A;font-size:14px"></span></span><span style="display:block;margin-top:7px">PLAY</span>';par.appendChild(b);var ring=b.firstChild,done=false;function place(){if(done||!v.offsetWidth||!v.paused){b.style.display='none';return;}var w=Math.max(40,Math.min(88,v.offsetWidth*.092));ring.style.width=w+'px';ring.firstChild.style.fontSize=(w*.19)+'px';b.style.left=(v.offsetLeft+v.offsetWidth*.955)+'px';b.style.top=(v.offsetTop+v.offsetHeight*.955)+'px';b.style.display='block';}v.addEventListener('play',function(){done=true;place();},true);v.addEventListener('click',function(){done=true;place();},true);window.addEventListener('resize',place);window.addEventListener('load',place);place();setTimeout(place,1500);});})();</script><script>document.addEventListener('click',function(ev){var a=ev.target.closest('a.sg-mail');if(!a)return;try{navigator.clipboard.writeText('support@aidealdeck.com').then(function(){a.textContent='Copied: support@aidealdeck.com';});}catch(x){}});</script><script>(function(){document.querySelectorAll('form.sgform').forEach(function(f){var m=f.parentNode.querySelector('.sgmsg');var ta=f.idea;function grow(){ta.style.height='auto';ta.style.height=(ta.scrollHeight+4)+'px';}ta.addEventListener('input',grow);f.addEventListener('submit',function(ev){ev.preventDefault();var idea=f.idea.value.trim();if(idea.length<4){m.textContent='Type your idea first.';f.idea.focus();return;}var em=f.email.value.trim();if(!(f.getAttribute('data-optemail')&&!em)&&!/^[^@\\s]+@[^@\\s]+\\.[a-z]{2,}$/i.test(em)){m.textContent=f.getAttribute('data-optemail')?'That email does not look right. Fix it or leave it empty.':'Type your email, then press Send.';f.email.focus();return;}var b=f.querySelector('button');b.disabled=true;m.textContent='Sending...';fetch('__CHAT_URL__',{method:'POST',credentials:'omit',body:JSON.stringify({action:'suggest',idea:idea,email:f.email.value.trim(),website:f.website.value,page:location.pathname})}).then(function(r){return r.json();}).then(function(j){b.disabled=false;if(j&&j.ok){m.textContent='Got it. Thank you.';f.idea.value='';f.email.value='';grow();if(window.gtag)gtag('event','card_idea',{page:location.pathname});}else{m.textContent='That did not send. Email support@aidealdeck.com.';}}).catch(function(){b.disabled=false;m.textContent='That did not send. Email support@aidealdeck.com.';});});});})();
</script>"""
    return html.replace("__CHAT_URL__", CHAT_URL)


def pick():
    """Pick a card: a first-visit pop-up. Type an email, the deck shuffles, tap a card, win a prize (5/10/15/20% off)."""
    cards = "".join('<button type="button" class="pk-card" aria-label="Card %d"><span class="pk-in"><span class="pk-back"><img src="/assets/brand/mark-gold.svg" alt="" width="54" height="54"></span><span class="pk-front"></span></span></button>' % (i + 1) for i in range(4))
    return PICK_HTML.replace("__CARDS__", cards).replace("__CHAT_URL__", CHAT_URL)


PICK_HTML = r"""<dialog id="pick" aria-label="Pick a card">
<button type="button" class="px" aria-label="Close">&times;</button>
<div data-p="play">
<div class="eyebrow">Free to play</div>
<h3 id="pk-h">Pick a card. Win a prize.</h3>
<p class="pk-sub" id="pk-sub">Every card wins. Type your email and we shuffle.</p>
<div class="pk-row" id="pk-row">__CARDS__</div>
<p class="pk-need" id="pick-msg" role="status" hidden></p>
<form id="pick-form" novalidate><input type="email" name="email" inputmode="email" placeholder="Your email" autocomplete="email" aria-label="Your email"><button class="btn block" type="submit">Shuffle the deck</button></form>
<p class="fine">Prizes: 5%, 10%, 15% or 20% off. One prize per email. We email your prize, then one free Ai prompt a day. Unsubscribe in one click.</p>
</div>
<div data-p="won" hidden>
<div class="eyebrow" id="pk-eye">You won</div>
<h3 id="pk-won"></h3>
<p class="pk-sub" id="pk-until"></p>
<a class="btn block" id="pk-go" href="#"></a>
<a class="btn block" id="pk-deck" href="#" data-buy="The AI Agent Deck" hidden></a>
<button type="button" class="pk-no" id="pk-no">No thanks</button>
<p class="fine" id="pk-fine"></p>
</div>
</dialog>
<script>
(function(){var d=document.getElementById('pick');if(!d||!d.showModal)return;var API='__CHAT_URL__',FREE='__FREE__',LS=null;try{LS=window.localStorage;}catch(e){}
function get(k){try{return LS&&LS.getItem(k);}catch(e){return null;}}function set(k,v){try{LS&&LS.setItem(k,v);}catch(e){}}function del(k){try{LS&&LS.removeItem(k);}catch(e){}}
function step(n){d.querySelectorAll('[data-p]').forEach(function(s){s.hidden=s.getAttribute('data-p')!==n;});}
function post(b){return fetch(API,{method:'POST',credentials:'omit',body:JSON.stringify(b)}).then(function(r){return r.json();});}
function apply(j){if(!j||!j.code)return;var G='https://shop.aidealdeck.com/l/',SG={'28E00j8WD1na6ur54ldQQ00':'the-ai-agent-deck','eVq28rfl17Ly6ur7ctdQQ01':'the-ai-agent-deck','7sYdR9c8P2ref0X40hdQQ02':'real-estate-kpi-tracker','4gM6oH0q78PCaKH2WddQQ03':'real-estate-kpi-tracker','aFa6oHb4L9TG6ur7ctdQQ04':'listing-exposure-playbook','14A28r1ub5Dq9GDaoFdQQ05':'listing-exposure-playbook','fZu8wP5Kre9W9GD40hdQQ06':'lead-for-life-system','28EcN55Krd5Sf0XcwNdQQ07':'lead-for-life-system','dRm3cvb4LaXK7yvfIZdQQ08':'agent-commission-gci-ledger','aFa14n7Sz0j6f0XcwNdQQ09':'agent-commission-gci-ledger','cNi3cv6OvaXKg51cwNdQQ0a':'real-estate-va-playbook','eVq5kDc8PaXKdWT7ctdQQ0b':'real-estate-va-playbook'};document.querySelectorAll('a[href^="https://buy.stripe.com/"]').forEach(function(a){var h=a.getAttribute('href'),k=h.split('?')[0].split('/').pop();if(SG[k]){a.setAttribute('data-st',h);a.setAttribute('href',G+SG[k]+'?wanted=true');}});document.querySelectorAll('a[href*="shop.aidealdeck.com/l/"]').forEach(function(a){var h=a.getAttribute('href');if(h.indexOf('?wanted=true')>0&&h.indexOf('/'+j.code)<0)a.setAttribute('href',h.replace('?wanted=true','/'+j.code+'?wanted=true'));});
if(!document.getElementById('pk-bar')){var b=document.createElement('div');b.id='pk-bar';b.setAttribute('role','button');b.tabIndex=0;b.textContent='Your prize: '+(j.label||j.pct+'% off')+' with code '+j.code+'. Already added to every buy button. Good until '+j.until+'.';b.onclick=function(){won(j,true);if(!d.open)d.showModal();};document.body.insertBefore(b,document.body.firstChild);}}
function unapply(){var b=document.getElementById('pk-bar');if(b)b.remove();document.querySelectorAll('a[data-st]').forEach(function(a){a.setAttribute('href',a.getAttribute('data-st'));a.removeAttribute('data-st');});document.querySelectorAll('a[href*="shop.aidealdeck.com/l/"]').forEach(function(a){a.setAttribute('href',a.getAttribute('href').replace(/\/WIN[0-9A-Z]+\?wanted=true/,'?wanted=true'));});}
function keep(j){if(j&&j.code)set('pkPrize',JSON.stringify({pct:j.pct,label:j.label,code:j.code,until:j.until,tok:j.tok,exp:j.exp||0}));}
function deck(){var a=document.querySelector('a[data-buy="The AI Agent Deck"][href*="wanted=true"]');return a?a.getAttribute('href'):'https://buy.stripe.com/28E00j8WD1na6ur54ldQQ00';}
function won(j,quiet){var w=document.getElementById('pk-won'),u=document.getElementById('pk-until'),g=document.getElementById('pk-go'),f=document.getElementById('pk-fine'),e=document.getElementById('pk-eye');
e.textContent=quiet?'Your prize':j.again?'You already picked':'You won';
if(j.pct>0&&j.code){apply(j);w.textContent=(j.label||j.pct+'% off')+' anything';u.textContent='Good until '+j.until+'.';g.textContent='Use it on the Deck';g.href=deck();f.textContent='Your code is '+j.code+'. It is already added to every buy button here, so you do not need to type it.'+(j.again||quiet?'':' Your free daily Ai prompt starts tomorrow.');}
else if(j.pct>0){w.textContent='Your prize has ended';u.textContent='It was good until '+j.until+'.';g.textContent='Keep looking';g.href='#';f.textContent='';}
else{w.textContent='Free daily prompt';u.textContent='One Ai prompt by email each day.';g.textContent='Keep looking';g.href='#';f.textContent='Your first one comes tomorrow.';}
g.hidden=!(j.pct>0);
var k=document.getElementById('pk-deck'),da=document.querySelector('a[data-buy="The AI Agent Deck"][data-value]'),pv=da?da.getAttribute('data-value'):'';if(j.pct>0&&j.code){k.hidden=true;}else{k.hidden=false;k.href=deck();k.textContent='Get the full Deck'+(pv?': $'+pv:'');}
step('won');}
var res=null,picked=null,row=document.getElementById('pk-row'),h=document.getElementById('pk-h'),f=document.getElementById('pick-form'),msg=document.getElementById('pick-msg');
function reveal(){if(!res||!picked)return;picked.querySelector('.pk-front').textContent=(res.label||(res.pct>0?res.pct+'% off':'Daily prompt')).toUpperCase();row.classList.add('done');picked.classList.add('flip');if(window.gtag)gtag('event','pick_won',{value:res.pct,content_id:location.pathname});setTimeout(function(){won(res);},1300);}
var sub=document.getElementById('pk-sub');function need(t){msg.textContent=t;msg.hidden=false;f.email.classList.remove('pk-shake');void f.email.offsetWidth;f.email.classList.add('pk-shake');f.email.classList.add('pk-hot');try{f.email.focus();}catch(x){}}f.email.addEventListener('input',function(){f.email.classList.remove('pk-hot');msg.hidden=true;});
row.addEventListener('click',function(e){var c=e.target.closest('.pk-card');if(!c||picked)return;if(!res||!row.classList.contains('ready')){if(!res){[].forEach.call(row.querySelectorAll('.sel'),function(x){x.classList.remove('sel');});c.classList.add('sel');need('Almost there! Type your email here, then we shuffle.');}return;}picked=c;h.textContent='Good pick...';if(window.gtag)gtag('event','pick_tap',{content_id:location.pathname});reveal();});
f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button');if(!/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(f.email.value.trim())){need(f.email.value.trim()?'That email address does not look right. Please check it.':'Type your email first. Then we shuffle.');return;}b.disabled=true;msg.textContent='';
post({action:'pick',email:f.email.value,page:location.pathname}).then(function(j){b.disabled=false;
if(j&&j.ok){res=j;set('pkTok',j.tok);if(!j.again)j.exp=Date.now()+1728e5;keep(j);if(window.gtag)gtag('event','generate_lead',{method:'pick_card',page:location.pathname});if(window.fbq)fbq('track','Lead',{content_name:'Pick a card'});
if(j.again){won(j);return;}f.hidden=true;msg.hidden=true;sub.textContent='';h.textContent='Shuffling...';[].forEach.call(row.querySelectorAll('.sel'),function(x){x.classList.remove('sel');});row.classList.remove('idle');row.classList.add('shuffle');setTimeout(function(){row.classList.remove('shuffle');row.classList.add('ready');h.textContent='Pick one';},2600);}
else if(j&&j.error==='email'){msg.hidden=false;msg.textContent='That email address does not look right. Please check it.';}
else{msg.hidden=false;msg.innerHTML='We could not shuffle just now. <a href="/tips/#daily">Get the free daily prompt here instead</a>.';}
}).catch(function(){b.disabled=false;msg.hidden=false;msg.innerHTML='We could not shuffle just now. <a href="/tips/#daily">Get the free daily prompt here instead</a>.';});});
d.addEventListener('click',function(e){if(e.target.id==='pk-no'){d.close();if(window.ADD_offerFrom)window.ADD_offerFrom(2);return;}if(e.target.closest('.px')||(e.target.id==='pk-go'&&e.target.getAttribute('href')==='#')){e.preventDefault();d.close();}});
var m=/[?&]prize=([0-9a-f]{20})/.exec(location.search),tok=m?m[1]:get('pkTok');
var saved=null;try{saved=JSON.parse(get('pkPrize')||'null');}catch(e){}
if(saved&&saved.code&&(!m||saved.tok===m[1])&&(!saved.exp||saved.exp>Date.now()))apply(saved);else if(saved&&saved.exp&&saved.exp<=Date.now()){del('pkPrize');saved=null;}
if(tok){if(m)set('pkTok',tok);post({action:'pick',tok:tok}).then(function(j){if(j&&j.ok&&j.code){if(saved&&saved.exp)j.exp=saved.exp;keep(j);apply(j);}else if(j&&(j.none||j.expired)){del('pkTok');del('pkPrize');unapply();}}).catch(function(){});return;}
var seen=get('pkSeen')||'',sp=seen.split('|'),sn=seen==='1'?1:(+sp[0]||0),st=+sp[1]||0;if((saved&&saved.code)||sn>=3||(sn>0&&Date.now()-st<72e6))return;
var shown=false,fire=function(){if(window.ADD_quiet||document.querySelector('dialog[open]'))return;set('pkSeen',(sn+1)+'|'+Date.now());try{sessionStorage.setItem('nudge','1');}catch(e){}var nn=document.getElementById('nudge');if(nn)nn.style.display='none';step('play');d.showModal();row.classList.add('idle');if(window.gtag)gtag('event','pick_shown',{content_id:location.pathname});};
function go(){if(shown)return;if([].some.call(document.querySelectorAll('video'),function(v){return !v.paused&&!v.ended;}))return;shown=true;window.removeEventListener('scroll',onS);document.removeEventListener('mouseout',onX);fire();}
var PH=window.innerWidth<=760;function onS(){var e=document.documentElement;if(PH?e.scrollTop>window.innerHeight*0.9:(e.scrollTop+window.innerHeight)/e.scrollHeight>0.35)go();}
function onX(e){if(!e.relatedTarget&&e.clientY<=0)go();}
window.addEventListener('scroll',onS,{passive:true});document.addEventListener('mouseout',onX);setTimeout(go,location.pathname==='/'?300:(PH?30000:700));
})();
</script><script>(function(){var f=document.getElementById('linkme');if(!f)return;var m=document.getElementById('linkme-msg');function offer(){var o=document.createElement('div');o.id='dyoffer';o.style.cssText='margin-top:18px;padding-top:4px;text-align:center';o.innerHTML='<div data-o="deck"><div style="display:inline-flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:50%;background:#2e7d4f;color:#fff;margin:4px auto 8px"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div><h3 style="margin:0 0 4px;font-size:26px;color:#fff">You are good to go!</h3><p style="margin:0 0 18px;color:#c9d3ee">Today\'s prompt is on its way. Check your email.</p><div style="border-top:1px solid rgba(255,255,255,.14);padding-top:18px"><div class="tod-k">Want Claude to do more of the work?</div><h3 style="margin:6px 0 6px;font-size:24px;color:#fff">Get all 7 cards in the Deck for <s class="strike sm">$199</s> $49</h3><p style="margin:0 0 16px;color:#c9d3ee">Your numbers, listings, leads, money and assistant. Plus 2 bonus cards.</p><a class="btn" href="{{DECK}}" data-buy="The AI Agent Deck" data-value="49">Build your Deck: $49</a><button type="button" data-o-next="card" style="display:block;margin:16px auto 0;background:none;border:0;font:inherit;font-size:15px;color:#c9d3ee;text-decoration:underline;cursor:pointer">No thanks</button><p class="fine" style="margin:10px 0 0;color:#c9d3ee">$49 through Jan 31.</p></div></div><div data-o="card" hidden><div class="tod-k">Just need one thing?</div><h3 style="margin:6px 0 4px;font-size:24px;color:#fff">Pick one card for <s class="strike sm">$49</s> $19</h3><p style="margin:0;color:#c9d3ee">Pick the one that helps you most.</p><div style="max-width:480px;margin:6px auto 0"><a href="{{KPI}}" data-buy="Real Estate KPI Tracker" data-value="19" style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:13px 16px;border:2px solid #D4AF5A;border-radius:12px;color:#fff;text-decoration:none;font-weight:700;text-align:left;margin-top:10px">KPI Tracker <i style="font-style:normal;white-space:nowrap;color:#E8C978">Get this card: $19</i></a><a href="{{LISTING}}" data-buy="Listing Exposure Playbook" data-value="19" style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:13px 16px;border:2px solid #D4AF5A;border-radius:12px;color:#fff;text-decoration:none;font-weight:700;text-align:left;margin-top:10px">Listing Exposure Playbook <i style="font-style:normal;white-space:nowrap;color:#E8C978">Get this card: $19</i></a><a href="{{LEAD}}" data-buy="Lead-for-Life System" data-value="19" style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:13px 16px;border:2px solid #D4AF5A;border-radius:12px;color:#fff;text-decoration:none;font-weight:700;text-align:left;margin-top:10px">Lead-for-Life System <i style="font-style:normal;white-space:nowrap;color:#E8C978">Get this card: $19</i></a><a href="{{GCI}}" data-buy="Commission &amp; GCI Ledger" data-value="19" style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:13px 16px;border:2px solid #D4AF5A;border-radius:12px;color:#fff;text-decoration:none;font-weight:700;text-align:left;margin-top:10px">Commission &amp; GCI Ledger <i style="font-style:normal;white-space:nowrap;color:#E8C978">Get this card: $19</i></a><a href="{{VA}}" data-buy="VA Playbook &amp; Scorecard" data-value="19" style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:13px 16px;border:2px solid #D4AF5A;border-radius:12px;color:#fff;text-decoration:none;font-weight:700;text-align:left;margin-top:10px">VA Playbook &amp; Scorecard <i style="font-style:normal;white-space:nowrap;color:#E8C978">Get this card: $19</i></a></div><button type="button" data-o-next="done" style="display:block;margin:16px auto 0;background:none;border:0;font:inherit;font-size:15px;color:#c9d3ee;text-decoration:underline;cursor:pointer">No thanks, I am all set</button><p class="fine" style="margin:10px 0 0;color:#c9d3ee">$19 through Jan 31.</p></div><div data-o="done" hidden><h3 style="margin:0 0 4px;font-size:24px;color:#fff">All set.</h3><p style="margin:0;color:#c9d3ee">Watch your inbox every morning.</p></div>';f.parentNode.replaceChild(o,f);var box=o.closest('.todbox')||o;var sub=box.querySelectorAll('#tod-h,#tod-d,.tod-k');[].forEach.call(sub,function(x){if(!o.contains(x))x.style.display='none';});o.addEventListener('click',function(e){var b=e.target.closest('[data-o-next]');if(!b)return;var s=b.getAttribute('data-o-next');[].forEach.call(o.querySelectorAll('[data-o]'),function(x){x.hidden=x.getAttribute('data-o')!==s;});if(window.gtag)gtag('event','daily_offer_step',{content_type:s});});try{box.scrollIntoView({behavior:'smooth',block:'start'});}catch(x){}if(window.gtag)gtag('event','daily_offer_shown',{content_id:location.pathname});}f.addEventListener('submit',function(e){e.preventDefault();var v=f.email.value.trim();if(!/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(v)){m.textContent='Type your email, then press Send.';f.email.focus();return;}var b=f.querySelector('button');b.disabled=true;m.textContent='Sending...';fetch('__CHAT_URL__',{method:'POST',credentials:'omit',body:JSON.stringify({action:'daily',email:v,website:f.website.value,page:location.pathname})}).then(function(r){return r.json();}).then(function(j){b.disabled=false;if(j&&j.ok){m.textContent='You are in. Check your email for today\'s prompt.';f.email.value='';try{localStorage.setItem('dpDone','1');}catch(x){}if(window.gtag)gtag('event','generate_lead',{method:'daily_prompt',page:location.pathname});if(window.fbq)fbq('track','Lead',{content_name:'Daily prompt'});offer();}else{m.textContent=(j&&j.error==='email')?'That email address does not look right.':'We could not send it just now. Please try again.';}}).catch(function(){b.disabled=false;m.textContent='We could not send it just now. Please try again.';});});})();</script>
"""


def offer_after():
    """Shown after a daily-prompt pop-up sign-up (step deck) or after 'No thanks' in Pick a card (step card):
    the Deck at $49, then one card at $19. Defines window.ADD_offerFrom(1|2)."""
    cards = [('KPI', 'KPI Tracker', 'Real Estate KPI Tracker'), ('LISTING', 'Listing Exposure Playbook', 'Listing Exposure Playbook'),
             ('LEAD', 'Lead-for-Life System', 'Lead-for-Life System'), ('GCI', 'Commission &amp; GCI Ledger', 'Commission &amp; GCI Ledger'),
             ('VA', 'VA Playbook &amp; Scorecard', 'VA Playbook &amp; Scorecard')]
    cl = ''.join('<a href="{{%s}}" data-buy="%s" data-value="19" style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:13px 16px;border:2px solid #D4AF5A;border-radius:12px;color:var(--navy);text-decoration:none;font-weight:700;text-align:left;margin-top:10px">%s <i style="font-style:normal;white-space:nowrap;color:#9a7b2f">Get this card: $19</i></a>' % (k, b, n) for k, n, b in cards)
    skip = 'style="display:block;margin:16px auto 0;background:none;border:0;font:inherit;font-size:15px;color:#5b6475;text-decoration:underline;cursor:pointer"'
    return ('<dialog id="offer2" aria-label="Your next step" style="border:0;border-radius:18px;padding:30px 26px;max-width:520px;width:calc(100% - 32px);color:var(--navy);text-align:center;box-shadow:0 30px 80px rgba(0,0,0,.5)">'
            '<form method="dialog"><button class="x" aria-label="Close" style="position:absolute;top:10px;right:14px;background:none;border:0;font-size:28px;cursor:pointer;color:inherit">×</button></form>'
            '<div data-o2="deck"><div id="o2-ok" style="display:inline-flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:50%;background:#2e7d4f;color:#fff;margin:0 auto 8px"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>'
            '<h2 class="h2" id="o2-h" style="font-size:26px;margin:0 0 4px">You are good to go!</h2><p id="o2-p" style="margin:0 0 18px">Today\'s prompt is on its way. Check your email.</p>'
            '<div class="eyebrow">Want Claude to do more of the work?</div><h3 style="margin:6px 0 6px;font-size:23px">Get all 7 cards in the Deck for <s class="strike sm">$199</s> $49</h3>'
            '<p style="margin:0 0 16px">Your numbers, listings, leads, money and assistant. Plus 2 bonus cards.</p>'
            '<a class="btn block" href="{{DECK}}" data-buy="The AI Agent Deck" data-value="49">Build your Deck: $49</a>'
            '<button type="button" data-o2-next="card" ' + skip + '>No thanks</button>'
            '<p class="fine" style="margin:10px 0 0">$49 through Jan 31.</p></div>'
            '<div data-o2="card" hidden><div class="eyebrow">Just need one thing?</div><h3 style="margin:6px 0 4px;font-size:23px">Pick one card for <s class="strike sm">$49</s> $19</h3><p style="margin:0">Pick the one that helps you most.</p>'
            + cl + '<button type="button" data-o2-next="close" ' + skip + '>No thanks, I am all set</button>'
            '<p class="fine" style="margin:10px 0 0">$19 through Jan 31.</p></div></dialog>'
            "<script>(function(){var d=document.getElementById('offer2');if(!d||!d.showModal)return;"
            "function step(s){[].forEach.call(d.querySelectorAll('[data-o2]'),function(x){x.hidden=x.getAttribute('data-o2')!==s;});}"
            "window.ADD_offerFrom=function(n){if(window.ADD_quiet&&n===2)return;step(n===2?'card':'deck');var t=setInterval(function(){if(document.querySelector('dialog[open]'))return;clearInterval(t);d.showModal();if(window.gtag)gtag('event','daily_offer_shown',{content_type:n===2?'card':'deck',content_id:location.pathname});},150);};"
            "d.addEventListener('click',function(e){var b=e.target.closest('[data-o2-next]');if(!b)return;var s=b.getAttribute('data-o2-next');if(s==='close'){d.close();return;}step(s);if(window.gtag)gtag('event','daily_offer_step',{content_type:s});});})();</script>")
