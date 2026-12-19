import os
#!/usr/bin/env python3
"""Builds the static AiDealDeck site from src/ into public/."""
import json, os, re, shutil
import extras
import faq_data

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = os.path.join(ROOT, "src"), os.path.join(ROOT, "docs")
import datetime
BUILD_DATE = datetime.date.today().isoformat()
SHOP = "https://shop.aidealdeck.com/l/"
STRIPE_DECK = "https://buy.stripe.com/28E00j8WD1na6ur54ldQQ00"  # Dec 19: the Deck sells on Stripe
# Dec 19: single cards move to Stripe one by one, as soon as their zip is in the email script (STRIPE_CARDS in Stripe.gs).
STRIPE_CARD = {
    "KPI": "https://buy.stripe.com/7sYdR9c8P2ref0X40hdQQ02",
    "LISTING": "https://buy.stripe.com/aFa6oHb4L9TG6ur7ctdQQ04",
    "LEAD": "https://buy.stripe.com/fZu8wP5Kre9W9GD40hdQQ06",
    "GCI": "https://buy.stripe.com/dRm3cvb4LaXK7yvfIZdQQ08",
    "VA": "https://buy.stripe.com/cNi3cv6OvaXKg51cwNdQQ0a",
}
STRIPE_READY = {"KPI", "LISTING", "LEAD", "GCI", "VA"}
GUM = {
    "KPI": SHOP + "real-estate-kpi-tracker?wanted=true",
    "LISTING": SHOP + "listing-exposure-playbook?wanted=true",
    "LEAD": SHOP + "lead-for-life-system?wanted=true",
    "GCI": SHOP + "agent-commission-gci-ledger?wanted=true",
    "VA": SHOP + "real-estate-va-playbook?wanted=true",
}
URLS = {
    "DECK": STRIPE_DECK,
    **{k: (STRIPE_CARD[k] if k in STRIPE_READY else GUM[k]) for k in GUM},
    "FREE": SHOP + "free-ai-agent-deck-bonuses?wanted=true",
}

DECK_SVG = '<svg width="{s}" height="{s}" viewBox="0 0 64 64" aria-hidden="true" data-w="{w}"><g transform="translate(0.0 0.0) scale(1.0)"><defs><mask id="k0" maskUnits="userSpaceOnUse" x="-20" y="-20" width="104" height="104"><rect x="-20" y="-20" width="104" height="104" fill="#fff"/><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(30 32 52)" fill="#000" stroke="#000" stroke-width="2.6"/><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(-15 32 52)" fill="#000" stroke="#000" stroke-width="2.6"/><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(15 32 52)" fill="#000" stroke="#000" stroke-width="2.6"/><rect x="24" y="23" width="16" height="27" rx="2.5" fill="#000" stroke="#000" stroke-width="5.2"/></mask><mask id="k1" maskUnits="userSpaceOnUse" x="-20" y="-20" width="104" height="104"><rect x="-20" y="-20" width="104" height="104" fill="#fff"/><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(-15 32 52)" fill="#000" stroke="#000" stroke-width="2.6"/><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(15 32 52)" fill="#000" stroke="#000" stroke-width="2.6"/><rect x="24" y="23" width="16" height="27" rx="2.5" fill="#000" stroke="#000" stroke-width="5.2"/></mask><mask id="k2" maskUnits="userSpaceOnUse" x="-20" y="-20" width="104" height="104"><rect x="-20" y="-20" width="104" height="104" fill="#fff"/><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(15 32 52)" fill="#000" stroke="#000" stroke-width="2.6"/><rect x="24" y="23" width="16" height="27" rx="2.5" fill="#000" stroke="#000" stroke-width="5.2"/></mask><mask id="k3" maskUnits="userSpaceOnUse" x="-20" y="-20" width="104" height="104"><rect x="-20" y="-20" width="104" height="104" fill="#fff"/><rect x="24" y="23" width="16" height="27" rx="2.5" fill="#000" stroke="#000" stroke-width="5.2"/></mask></defs><g transform="translate(0 0.5)"><g fill="none" stroke="#D4AE5C" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M5 28 L32 6 L59 28"/><g mask="url(#k0)"><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(-30 32 52)"/></g><g mask="url(#k1)"><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(30 32 52)"/></g><g mask="url(#k2)"><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(-15 32 52)"/></g><g mask="url(#k3)"><rect x="24" y="25" width="16" height="25" rx="2.5" transform="rotate(15 32 52)"/></g><path d="M10 57 H54"/></g><path fill="#D4AE5C" fill-rule="evenodd" d="M26.5 21.7 H37.5 A3.8 3.8 0 0 1 41.3 25.5 V47.5 A3.8 3.8 0 0 1 37.5 51.3 H26.5 A3.8 3.8 0 0 1 22.7 47.5 V25.5 A3.8 3.8 0 0 1 26.5 21.7 Z M26.605 41.141 28.997 32.041H31.987L34.379 41.141H32.611L32.117 39.139H28.867L28.373 41.141ZM29.27 37.553H31.714L30.609 33.12H30.375Z M35.523 41.141V34.693H37.161V41.141Z M36.34 29.299999999999997 Q36.34 31.9 38.940000000000005 31.9 Q36.34 31.9 36.34 34.5 Q36.34 31.9 33.74 31.9 Q36.34 31.9 36.34 29.299999999999997 Z"/></g></g></svg>'
DIAMOND = '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="#D4AF5A" aria-hidden="true"><path d="M12 2l7 10-7 10-7-10z"/></svg>'

SNIP = {
    "CHECK": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#D4AF5A" stroke-width="2.2" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    "CHECKSM": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#8A6A1F" stroke-width="2.4" aria-hidden="true" style="flex:none;margin-top:1px"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    "ARROW": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "FLOWARROW": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#8A6A1F" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "DECKICON": DECK_SVG.format(s=40, w=1.3),
    "FAN": ('<div class="fan" role="img" aria-label="The AI Agent Deck: all 7 cards">'
            '<div class="c c1"></div><div class="c c2"></div>'
            '<div class="front">' + DECK_SVG.format(s=56, w=1.2) +
            '<div class="t">The AI<br>Agent Deck</div><div class="bar"></div><div class="s">All 7 cards</div></div>'
            '<div class="badge"><small><s>$199</s></small><b>$49</b></div></div>'),
    "BUYFINE": ('By buying, you agree to the <a href="/terms/">Terms</a>. Needs the Claude desktop app and a paid Claude plan '
                '(Claude Pro is currently $20/month), sold separately by Anthropic; heavier use may need a higher plan. Claude helps you set it up; it is do-it-yourself. 7-day money-back guarantee, <a href="/refund/">conditions apply</a>. Sales tax is added at checkout where it applies.'),
}

FAQ = [
    ('What does it really do, step by step?', "1. You buy a card. The download link is emailed to you. 2. You open Claude on your computer and paste in the card's prompt. 3. Claude asks you a few simple questions about your business. 4. Claude helps you build the tool: a tracker, a plan or a dashboard that is yours to keep. 5. You use it every week, and you can ask Claude to update it any time. Each card does one job: your numbers, your listings, your leads, your money or your assistant."),
    ("Are these physical cards?", "No. They are digital. Nothing is printed and nothing is mailed. You get a download link by email right after checkout."),
    ("Is it done for me?", "No. It's a do-it-yourself toolkit. You paste one prompt into Claude, answer simple questions, and approve what it sets up. Setup time is different for everyone. The Lead-for-Life System takes the longest to build your follow-up plan in your CRM and write your own emails."),
    ("I only have Google Sheets or Excel. Do I have to have Claude?", "Yes, you need both. Claude does the building: you paste the card into Claude and it sets up your tracker in Google Sheets or Excel. Without Claude the card cannot build anything."),
    ("What else do I need?", "The Claude desktop app and a paid Claude plan (Claude Pro is currently $20/month), sold separately by Anthropic. The more cards you run and the more often they update, the more of your Claude plan they use, so you may need a higher plan as you grow. Google Sheets or Excel. A CRM is optional; if Claude has a connector for it, Claude can read it directly."),
    ("Will it contact my leads for me?", "No. It drafts messages for you to review and send. It never texts, calls or emails anyone on its own."),
    ("Will it get me more deals?", "We don't promise more leads, listings, closings or income. It shows you your numbers and what needs you; results depend on your work."),
    ("Can I get a refund?", "Yes, with a 7-day money-back guarantee. If you tried it and it did not work for you, fill out the short form at aidealdeck.com/refund within 7 days of buying. You answer a few questions about what you tried, and you agree to delete the files and not share them. Our team reviews each request. If approved, you get your money back to the card you paid with. Refunds are not automatic, and an email that only says it did not work is not enough. If a file is missing or will not open, you do not need a refund: email us and we fix it."),
    ("Do I get a spreadsheet or a dashboard?", "Both are in the box and you choose. Every card comes with a workbook for Google Sheets or Excel. During setup Claude asks whether you want a live dashboard as your main view; if you say yes, Claude builds it for you inside Claude from your own numbers, and the workbook stays as the place your data lives. You can <a href=\"/demo/\">try a sample dashboard</a> before you buy."),
    ("Can I try it before I buy?", "Yes. Two cards are free: the <a href=\"/free/\">Listing Watchdog and Morning Brief</a>. There is also a <a href=\"/demo/\">live demo of the KPI dashboard</a> with sample data."),
    ("Can I talk to someone?", "Yes. Call " + extras.PHONE_DISPLAY + " any time; Sarah answers around the clock and can walk you through the cards. Or email support@aidealdeck.com."),
    ("Is this made by Anthropic?", "No. AiDealDeck is an independent product built to work with Claude. It is not made or endorsed by Anthropic."),
]

FAQ6 = [FAQ[i] for i in (0, 2, 4, 7, 9, 10)]  # the six buying questions shown on pages; the rest live on /faq/

SLUGS = {c["n"]: c["slug"] for c in extras.CARDS}

def faq_html():
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ6)
    return f'<div class="faq">{items}</div><p class="center" style="margin-top:22px"><a href="/faq/"><b>See all questions and answers</b></a></p>'

def card(m):
    num, tag, name, body, url, tilt = m.group(1).split("|")
    slug = SLUGS.get(num, "")
    more = f'<a class="more" href="/cards/{slug}/">What is inside</a>' if slug else ""
    pip = f'{num}{DIAMOND.format(s=16)}'
    return (f'<div class="pcard" style="transform:rotate({tilt})">'
            f'<div class="top"><div class="pip">{pip}</div><div class="tag">{tag}</div></div>'
            f'<h3>{name}</h3><div class="rule"></div><p>{body}</p>{more}'
            f'<a class="single" href="{url}" data-upsell="single" data-buy="{re.sub("&amp;", "&", name)}" data-value="19">Buy this card: <s>$49</s> $19</a>'
            f'<div class="pip bottom">{num}{DIAMOND.format(s=14)}</div></div>')


CARD_DEFS = [
    ("1", "Your numbers", "Real Estate KPI Tracker", "See where your leads drop off. Get one number to hit each week.", "KPI", "-2deg"),
    ("2", "Your listings", "Listing Exposure Playbook", "A 14-day plan for every new listing, with a report for the seller.", "LISTING", "1deg"),
    ("3", "Your new leads", "Lead-for-Life System", "Call every new lead fast. Follow a set plan until they book.", "LEAD", "-1deg"),
    ("4", "Your money", "Commission &amp; GCI Ledger", "Log every closing. See what you really kept this year.", "GCI", "2deg"),
    ("5", "Your assistant", "VA Playbook &amp; Scorecard", "A clear daily job for your assistant, with a score each week.", "VA", "-1deg"),
]

class _M:
    def __init__(self, s): self.s = s
    def group(self, i): return self.s

VIDEO = '''<section id="how" class="sand">
<div class="wrap">
<div class="center"><div class="eyebrow">Watch &middot; 40 seconds</div><h2 class="h2">How does AiDealDeck work?</h2></div>
<video controls playsinline preload="none" poster="/assets/video/start-to-finish.jpg?v=23" style="display:block;width:100%;max-width:960px;aspect-ratio:16/9;margin:28px auto 0;border-radius:16px;border:1px solid rgba(212,175,90,.55);background:#0E1730"><source src="/assets/video/start-to-finish.mp4?v=6" type="video/mp4"></video>
<p class="center" style="margin:28px 0 0"><a class="btn" href="https://buy.stripe.com/28E00j8WD1na6ur54ldQQ00" data-buy="The AI Agent Deck" data-value="49">Build your Deck: <s class="strike sm">$199</s> $49</a></p>
<p class="center" style="margin-top:18px;color:var(--muted)">More cards, more decks and the Jokers are coming. <a href="/waitlist/" data-lead="waitlist"><b>Put me on the waitlist</b></a> and we will tell you first.</p>
</div>
</section>'''

VIDEO2 = '''<section class="dark" id="magic">
<div class="wrap">
<div class="center"><div class="eyebrow">Watch &middot; 34 seconds</div><h2 class="h2">Watch your cards come to life</h2></div>
<video controls playsinline preload="none" poster="/assets/video/cards-go-to-work.jpg?v=22" style="display:block;width:100%;max-width:960px;aspect-ratio:16/9;margin:28px auto 0;border-radius:16px;border:1px solid rgba(212,175,90,.55);background:#0E1730"><source src="/assets/video/cards-go-to-work.mp4?v=2" type="video/mp4"></video>
<p class="center" style="margin:28px 0 0"><a class="btn" href="https://buy.stripe.com/28E00j8WD1na6ur54ldQQ00" data-buy="The AI Agent Deck" data-value="49">Build your Deck: <s class="strike sm">$199</s> $49</a></p>
</div>
</section>'''

def cardgrid_html():
    cards = "".join(card(_M("|".join([n, tag, name, body, URLS[key], tilt]))) for n, tag, name, body, key, tilt in CARD_DEFS)
    deck = ('<div class="pcard deck">' + SNIP["DECKICON"] +
            '<h3>The full deck: all five cards, two bonus cards and a free daily prompt.</h3>'
            f'<a class="btn block" href="{URLS["DECK"]}" data-buy="The AI Agent Deck" data-value="49">Build your Deck: <s class="strike sm">$199</s> $49</a></div>')
    fine = ('<p class="center fine" style="margin-top:20px"><span data-sale>Holiday sale</span> through Jan 31.</p>')
    allin = ('<label class="allin"><input type="checkbox" data-allin> <span><b>Make it the full Deck: all 7 cards for $49</b>'
             '<small>Five single cards would be $95. Tick this and every card below takes you to the $49 Deck instead.</small></span></label>')
    js = ('<script>(function(){document.querySelectorAll("[data-allin]").forEach(function(cb){var box=cb.closest("section")||document;'
          'cb.addEventListener("change",function(){box.querySelectorAll("a.single").forEach(function(a){'
          'if(!a.dataset.h0){a.dataset.h0=a.getAttribute("href");a.dataset.b0=a.dataset.buy;a.dataset.t0=a.innerHTML;}'
          'if(cb.checked){a.setAttribute("href","'+STRIPE_DECK+'");a.dataset.buy="The AI Agent Deck";a.dataset.value="49";a.innerHTML="Get all 7 cards: $49";a.classList.add("deckd");}'
          'else{a.setAttribute("href",a.dataset.h0);a.dataset.buy=a.dataset.b0;a.dataset.value="19";a.innerHTML=a.dataset.t0;a.classList.remove("deckd");}});});});})();</script>')
    return f'<div class="cards" id="cards">{cards}{deck}</div>{fine}'

def shop_section(here=None):
    """Pick your cards, in the same navy robot-card style as the home page (lines 40-48 of src/index.html)."""
    src = open(os.path.join(ROOT, "src", "index.html")).read()
    i = src.index('<div class="pcgrid five">'); j = src.index('<p class="center fine" style="margin:22px 0 0">', i)
    blk = src[i:j]
    for k, v in URLS.items():
        blk = blk.replace("{{" + k + "}}", v)
    for k, v in SNIP.items():
        blk = blk.replace("{{" + k + "}}", v)
    fine = ('<p class="center fine" style="margin-top:20px"><span data-sale>Holiday sale</span> through Jan 31.</p>')
    if here:
        # card pages: lead with the Deck, then the single cards, with this page's card marked
        k = blk.index('<p class="center wkplus" style="margin-top:40px">Or buy the whole Deck</p>')
        grid, deck = blk[:k], blk[k:].replace('<p class="center wkplus" style="margin-top:40px">Or buy the whole Deck</p>', '')
        parts = grid.split('<div class="pc">')
        parts = [parts[0]] + [('<div class="pc here"><span class="pc-here">You are here</span>' if ('href="/cards/' + here + '/"') in p_ else '<div class="pc">') + p_ for p_ in parts[1:]]
        grid = "".join(parts)
        assert grid.count('pc here') == 1, here
        return ('<section id="shop" class="white"><div class="wrap"><div class="center"><div class="eyebrow" style="color:var(--gold-dark)">Build your Deck</div>'
                '<h2 class="h2">Get all 7 cards, or add one at a time</h2></div>'
                '<p class="center wkplus" style="margin-top:30px">Best value: the whole Deck</p>' + deck +
                '<p class="center wkplus" style="margin-top:40px">Or buy one card</p>' + grid + fine + '</div></section>')
    return ('<section id="shop" class="white"><div class="wrap"><div class="center"><div class="eyebrow" style="color:var(--gold-dark)">Build your Deck</div>'
            '<h2 class="h2">Pick your cards</h2><p class="lead">Start with one card, or get all 7 in the Deck.</p></div>'
            '<p class="center wkplus" style="margin-top:34px">Buy one card</p>' + blk + fine + '</div></section>')

UPSELL = '''
<dialog id="offer" aria-labelledby="offer-h">
<form method="dialog"><button class="x" aria-label="Close">×</button></form>
<div data-step="deck">
<div class="eyebrow">Before you check out</div>
<h2 id="offer-h" class="h2" style="font-size:28px">Get the whole deck for <s class="strike sm">$199</s> $49?</h2>
<p class="lead" style="font-size:16px">All 5 worker cards plus the Listing Watchdog and Morning Brief bonus cards, and a free Ai prompt by email every day. One card alone is $19, so the Deck is 7 cards for the price of about two and a half.</p>
<a class="btn block" style="margin-top:20px" href="__DECK__" data-buy="The AI Agent Deck" data-value="49">Yes, get the full Deck: $49</a>
<button type="button" class="no" data-next>No thanks</button>
<p class="fine" style="margin-top:10px"><span data-sale>Holiday sale</span> through Jan 31.</p>
</div>
<div data-step="card" hidden>
<div class="eyebrow">One more option</div>
<h2 class="h2" style="font-size:28px">Add just the KPI Tracker for <s class="strike sm">$49</s> $19?</h2>
<p class="lead" style="font-size:16px">Card 1: see where your deals leak and the weekly number that gets you to your goal. It is a separate purchase from your free download.</p>
<a class="btn block" style="margin-top:20px" href="__KPI__" data-buy="Real Estate KPI Tracker" data-value="19">Yes, get the KPI Tracker: $19</a>
<button type="button" class="no" data-next>No thanks, just my free cards</button>
</div>
</dialog>
<script>
(function(){var d=document.getElementById('offer');if(!d||!d.showModal)return;var dest=null,steps=[],i=0;
function show(){d.querySelectorAll('[data-step]').forEach(function(s){s.hidden=s.getAttribute('data-step')!==steps[i]});}
document.addEventListener('click',function(e){var a=e.target.closest('a[data-upsell]');if(a){e.preventDefault();dest=a.href;steps=a.getAttribute('data-upsell')==='free'?['deck','card']:['deck'];i=0;show();d.showModal();return;}
if(e.target.closest('[data-next]')){i++;if(i>=steps.length){d.close();window.location.href=dest;}else show();}});
d.addEventListener('close',function(){i=0;});})();
</script>
'''

def stack_html():
    import re as _re
    _src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "index.html")).read()
    _bots = _re.findall(r'<svg class="bot".*?</svg>', _src, _re.S)[:7]
    def _inv(b):
        b = b.replace('class="bot" ', '').replace(' width="88" height="88"', '')
        return b.replace("#D4AF5A", "@G").replace("#13203F", "#D4AF5A").replace("#1B2A55", "#D4AF5A").replace("@G", "#13203F")
    cells = "".join('<i class="on"><span class="gp">' + str(i + 1) + '<em>&#9670;</em></span>' + (_inv(_bots[i]) if i < len(_bots) else "") + '<span class="gp b">' + str(i + 1) + '<em>&#9670;</em></span></i>' if i < 7 else "<i></i>" for i in range(52))
    return f'''<section class="darker">
<div class="wrap stack">
<div class="copy">
<div class="eyebrow gold">This is your starting hand</div>
<h2 class="h2">Start with seven cards. Add more later.</h2>
<p class="lead" style="margin-left:0">The Deck gives you seven cards today. When we make new cards, each one works with the cards you already have.</p>
<p class="lead" style="margin-left:0">Get all seven now for $49 in the Holiday sale.</p>
<a class="btn" style="margin-top:28px" href="{URLS["DECK"]}" data-buy="The AI Agent Deck" data-value="49">Build your Deck: <s class="strike sm">$199</s> $49</a>
<p style="margin-top:18px;color:#fff">Want to know when a new card comes out? <a href="/waitlist/" data-lead="waitlist" style="color:var(--gold);font-weight:700">Put me on the waitlist</a>.</p>
<p class="fine" style="margin-top:14px">Future cards are separate products, sold separately when released. No release dates are promised.</p>
</div>
<div class="board" role="img" aria-label="A 52-card deck with 7 cards filled in and 45 empty slots">
<div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap"><b style="color:#fff;font-size:17px">Your deck</b><span style="font-size:14px;color:var(--gold);font-weight:600">7 cards in your starting hand</span></div>
<div class="grid52">{cells}</div>
<div class="legend"><span><i style="width:12px;height:16px;background:var(--gold);border-radius:2px;display:inline-block"></i>In The AI Agent Deck</span><span><i style="width:12px;height:16px;border:1px dashed #4A5A88;border-radius:2px;display:inline-block"></i>Room to grow</span></div>
</div>
</div>
</section>'''

SHOT_DIR = os.path.join(ROOT, "assets", "shots")
SHOT_CAPTIONS = {
    "live": "Example of the live dashboard Claude builds from your KPI Tracker (sample data; yours may look different)",
    "kpi": "KPI Tracker spreadsheet dashboard (sample data)",
    "gci": "Commission & GCI Ledger (sample data)",
    "watch": "Listing Watchdog summary (sample data)",
}

def shot_file(key):
    if not os.path.isdir(SHOT_DIR):
        return None
    for f in sorted(os.listdir(SHOT_DIR)):
        if f.startswith(key + "."):
            return f
    return None

def shot_fig(key):
    f = shot_file(key)
    if not f:
        return ""
    cap = SHOT_CAPTIONS[key].replace("&", "&amp;")
    return f'<figure class="shot" style="margin:0"><img src="/assets/shots/{f}" alt="{cap}"><figcaption>{cap}</figcaption></figure>'

def shots_section():
    figs = "".join(shot_fig(k) for k in SHOT_CAPTIONS)
    if not figs:
        return ""  # no placeholders on the live site
    vid = '<video controls playsinline preload="none" poster="/assets/video/kpi-tracker-53.jpg?v=22" style="display:block;width:100%;max-width:960px;aspect-ratio:16/9;margin:28px auto 8px;border-radius:16px;border:1px solid rgba(212,175,90,.55);background:#0E1730"><source src="/assets/video/dashboard-demo.mp4?v=2" type="video/mp4"></video><p class="center btnrow" style="margin:18px 0 0"><a class="btn" href="' + URLS["KPI"] + '" data-buy="Real Estate KPI Tracker" data-value="19">Get the KPI Tracker: <s class="strike sm">$49</s> $19 ' + SNIP.get("ARROW", "") + '</a> <a class="btn" href="/demo/" style="background:transparent;color:var(--navy);border:2px solid var(--gold)">Try the live demo</a></p>' + '<p class="center" style="margin:14px 0 0"><a href="' + URLS["DECK"] + '" data-buy="The AI Agent Deck" data-value="49"><b>Or get all 7 cards in the Deck: <s class="strike sm">$199</s> $49</b></a></p>'
    stills = "".join(shot_fig(k) for k in SHOT_CAPTIONS if k != "live")
    stills = re.sub(r"(<figcaption>[^<]*?) \(sample data\)", r"\1", stills).replace("KPI Tracker spreadsheet dashboard</figcaption>", "KPI Tracker spreadsheet</figcaption>")
    return ('<section class="sand" id="action" style="padding-top:52px;padding-bottom:56px"><div class="wrap"><div class="center"><div class="eyebrow" style="color:var(--gold-dark)">Proof &middot; a real card at work</div><h2 class="h2">Do not take our word for it. Watch one run.</h2><p class="lead">This is the KPI Tracker card, one of the 7. A short screen recording.</p></div>'
            + vid +
            '<p class="center bridge"><a href="#buy"><span>Next: the price, and what you get</span><i aria-hidden="true">&#8595;</i></a></p>'
            '</div></section>')

def render(body):
    body = re.sub(r"\{\{CARD:(.+?)\}\}(?=\s*\n)", lambda m: card(m) if "{{" not in m.group(1) else m.group(0), body)
    for k, v in URLS.items():
        body = body.replace("{{" + k + "}}", v)
    body = re.sub(r"\{\{CARD:(.+?)\}\}", card, body)
    body = body.replace("{{CARDGRID}}", cardgrid_html()).replace("{{SHOP}}", shop_section())
    body = body.replace("{{VIDEO2}}", VIDEO2.replace("Watch &middot; 34 seconds", "Step 2 &middot; See it work &middot; 34 seconds") if "Step 1 &middot;" in body else VIDEO2).replace("{{VIDEO}}", VIDEO)
    body = body.replace("{{STACK}}", stack_html()).replace("{{SHOTS}}", shots_section()).replace("{{FAQ}}", faq_html())
    body = re.sub(r"\{\{SHOT:(\w+)\}\}", lambda m: (f'<div class="shots" style="grid-template-columns:1fr">{shot_fig(m.group(1))}</div>' if shot_fig(m.group(1)) else ""), body)
    for k, v in SNIP.items():
        body = body.replace("{{" + k + "}}", v)
    return body

def ai_case(page):
    """Nov 28: write Ai, not AI, in everything a visitor reads. Leaves tags, scripts, styles and tracking labels alone."""
    import re as _r
    parts = _r.split(r'(<script\b[\s\S]*?</script>|<style\b[\s\S]*?</style>|<[^>]+>)', page)
    for i, part in enumerate(parts):
        if i % 2 == 0:
            parts[i] = _r.sub(r'\bAI\b', 'Ai', part)
        elif part.startswith('<meta') and ('name="description"' in part or 'property="og:' in part or 'name="twitter:' in part):
            parts[i] = _r.sub(r'\bAI\b', 'Ai', part)
        elif part.startswith(('<img', '<video', '<input', '<a ', '<button')):
            parts[i] = _r.sub(r'((?:alt|aria-label|placeholder|title)="[^"]*")', lambda m: _r.sub(r'\bAI\b', 'Ai', m.group(1)), part)
    return ''.join(parts)

def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    head = open(os.path.join(SRC, "_head.html")).read()
    import hashlib
    head = head.replace("/assets/site.css\"", "/assets/site.css?v=" + hashlib.md5(open(os.path.join(ROOT, "assets", "site.css"), "rb").read()).hexdigest()[:8] + "\"")
    foot = open(os.path.join(SRC, "_foot.html")).read()
    pages = []
    for name in sorted(os.listdir(SRC)):
        if name.startswith("_") or not name.endswith(".html"):
            continue
        raw = open(os.path.join(SRC, name)).read()
        meta_m = re.match(r"<!--META (.*?) -->\n", raw, re.S)
        pages.append((json.loads(meta_m.group(1)), raw[meta_m.end():]))
    plain_faq = [(q, re.sub(r"<[^>]+>", "", a)) for q, a in FAQ6]
    for c in extras.CARDS:
        meta = {"out": f"cards/{c['slug']}/index.html", "path": f"/cards/{c['slug']}/",
                "title": f"{c['name']} for real estate pros | AiDealDeck".replace("&", "&amp;"),
                "desc": (c["short"] + " Holiday sale: $19 through Jan 31.").replace("&", "&amp;"),
                "topnote": "<span data-sale>Holiday sale</span>: $19. <b data-left>Ends Jan 31.</b>",
                "topbtn": "<a class=\"btn sm\" href=\"{{DECK}}\" data-buy=\"The AI Agent Deck\" data-value=\"49\">Build your Deck</a>",
                "pixel": "fbq('track','ViewContent',{content_name:'" + c["name"].replace("&", "and") + "',value:19,currency:'USD'});",
                "ld": [extras.card_ld(c, extras.SITE + f"/cards/{c['slug']}/"), extras.faq_ld(plain_faq)]}
        pages.append((meta, extras.card_page(c, URLS, SNIP, faq_html(), '<div class="nophone">' + shop_section(here=c["slug"]) + '</div>')))
    long_plain = [(q, re.sub(r"<[^>]+>", "", a)) for q, a, k, c in faq_data.flat()]
    pages.append(({"out": "faq/index.html", "path": "/faq/", "title": "Questions and answers | AiDealDeck",
                   "desc": "Straight answers about AiDealDeck: what the cards do, what you need, setup, price, refunds, privacy and what they do not do.",
                   "topnote": "<span data-sale>Holiday sale</span>: $49. <b data-left>Ends Jan 31.</b>",
                   "topbtn": "<a class=\"btn sm\" href=\"{{DECK}}\" data-buy=\"The AI Agent Deck\" data-value=\"49\">Build your Deck</a>",
                   "pixel": "", "ld": [extras.faq_ld(long_plain)]}, extras.faq_page(faq_data.FAQ_LONG)))
    LD = {
        "index.html": [extras.deck_ld(extras.SITE + "/"), extras.faq_ld(plain_faq),
                       extras.video_ld("How does AiDealDeck work?", "A 40-second look at how the AiDealDeck cards become AI workers that run on a schedule in a real estate business.", "start-to-finish", 39),
                       extras.video_ld("The KPI Tracker card", "A 24-second look at the KPI Tracker card and an example board with sample numbers.", "kpi-tracker", 24),
                       extras.video_ld("Watch the cards go to work", "A 28-second look at the five AiDealDeck cards.", "cards-go-to-work", 28)],
        "numbers/index.html": [extras.card_ld(extras.CARDS[0], extras.SITE + "/numbers/"), extras.faq_ld(plain_faq)],
        "tips/index.html": [extras.video_ld("How does AiDealDeck work?", "A 40-second look at how the AiDealDeck cards become Ai workers that run on a schedule in a real estate business.", "start-to-finish", 39),
                            extras.video_ld("See the KPI Tracker work", "A 53-second look at the Real Estate KPI Tracker: Claude sets it up, then shows where deals leak and the one number to hit each week.", "dashboard-demo", 53)],
    }
    SALES = lambda out: out not in ("terms/index.html", "privacy/index.html", "feedback/index.html", "start/index.html", "go/index.html", "unsubscribe/index.html", "my-deck/index.html", "thanks/index.html")
    sitemap = []
    for meta, body in pages:
        name = meta["out"]
        ld = extras.ld_script(meta.get("ld") or LD.get(name, []))
        h = (head.replace("{{TITLE}}", meta["title"]).replace("{{DESC}}", meta["desc"]).replace("{{PATH}}", meta["path"])
                 .replace("{{TOPNOTE}}", meta["topnote"]).replace("{{TOPBTN}}", meta["topbtn"] or '<a class="btn sm" href="' + URLS["DECK"] + '" data-buy="The AI Agent Deck" data-value="49">Build your Deck</a>').replace("{{PIXEL_EXTRA}}", meta["pixel"]).replace("{{LD}}", ld))
        if meta["path"] == "/": h = h.replace('<link rel="preconnect" href="https://fonts.googleapis.com">', '<link rel="preload" as="image" href="/assets/video/start-to-finish-phone.jpg?v=22" media="(max-width:900px)" fetchpriority="high">\n<link rel="preconnect" href="https://fonts.googleapis.com">', 1)
        tail = extras.nudge(URLS["FREE"], bar=False) + extras.chat()
        if name == "daily/index.html": tail = extras.chat()
        if name == "go/index.html":
            _gn = extras.nudge(URLS["FREE"]).replace("__DECK__", URLS["DECK"]).replace('<a href="/how-to/" data-daily="1" class="mfree">Free daily prompt</a>', "")
            tail = _gn + extras.chat() + "<script>(function(){var mb=document.getElementById('mbar');if(!mb||!('IntersectionObserver' in window))return;var on={};mb.style.display='none';var io=new IntersectionObserver(function(es){es.forEach(function(e){on[e.target.__i]=e.isIntersecting;});var any=false;for(var k in on)if(on[k])any=true;mb.style.display=any?'none':'';});[].forEach.call(document.querySelectorAll('.hero.golp a.btn[data-buy],#closer a.btn[data-buy]'),function(b,i){if(mb.contains(b))return;b.__i=i;io.observe(b);});})();</script>"
        if SALES(name):
            _kpi = name in ("cards/kpi-tracker/index.html", "demo/index.html")
            _band = "" if name == "free/index.html" else (extras.kpiband(URLS["KPI"], URLS["DECK"]) if _kpi else extras.leadband(URLS["FREE"], cards=(name == "how-to/index.html")))
            _nudge = extras.nudge(URLS["FREE"]).replace("__DECK__", URLS["DECK"])
            if _kpi:
                _nudge = re.sub(r'<a href="[^"]*" data-buy="Free bonus cards" data-value="0" class="mfree">2 free cards</a>', '<a href="' + URLS["KPI"] + '" data-buy="Real Estate KPI Tracker" data-value="19" class="mfree">KPI Tracker: $19</a>', _nudge)
            tail = (extras.reviews() if name == "index.html" else "") + _band + _nudge + extras.pick().replace("__FREE__", URLS["FREE"]) + extras.chat()
        if name not in ("go/index.html", "daily/index.html", "feedback/index.html", "unsubscribe/index.html", "my-deck/index.html", "start/index.html", "thanks/index.html"): tail += extras.offer_after()
        f = foot.replace("{{PHONE_TEL}}", extras.PHONE_TEL).replace("{{PHONE}}", extras.PHONE_DISPLAY)
        page = render(h + body + tail + f)
        def _lazy(m):
            tag = m.group(0)
            if 'loading=' in tag or 'facebook.com/tr' in tag: return tag
            dims = ''
            return tag[:-1] + dims + ' loading="lazy" decoding="async">'
        _hd, _sep, _rest = page.partition('</header>')
        page = _hd + _sep + re.sub(r'<img\b[^>]*>', _lazy, _rest) if _sep else page
        page = page.replace(' data-upsell="single"', '').replace(' data-upsell="free"', '')
        page = page.replace("{{DAILY_PROMPTS_JSON}}", json.dumps(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "daily_prompts.json"))), ensure_ascii=False).replace("</", "<\\/"))
        page = page.replace("{{SETUP_PROMPT_BOX}}", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "setup_prompt_box.html")).read())
        leftover = re.findall(r"\{\{[A-Z_:]+.*?\}\}", page)
        assert not leftover, f"{name}: unreplaced {leftover[:3]}"
        dest = os.path.join(OUT, name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if name in ("feedback/index.html", "start/index.html", "go/index.html", "unsubscribe/index.html", "numbers/index.html", "my-deck/index.html", "prompt/index.html", "daily/index.html", "tester/index.html", "thanks/index.html"): page = page.replace('content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"', 'content="noindex,follow"')
        open(dest, "w").write(ai_case(page))
        if name not in ("feedback/index.html", "start/index.html", "go/index.html", "unsubscribe/index.html", "numbers/index.html", "my-deck/index.html", "prompt/index.html", "daily/index.html", "tester/index.html", "thanks/index.html"): sitemap.append(meta["path"])
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    open(os.path.join(OUT, "CNAME"), "w").write("aidealdeck.com\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n\n# Ai search and answer engines are welcome. See /llms.txt for a plain-text summary.\n" + "".join("User-agent: %s\nAllow: /\n\n" % b for b in ("GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended", "CCBot")) + "Sitemap: https://aidealdeck.com/sitemap.xml\n")
    prio = lambda p: "1.0" if p == "/" else ("0.3" if p in ("/terms/", "/privacy/") else "0.8")
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>https://aidealdeck.com{p}</loc><lastmod>{BUILD_DATE}</lastmod><priority>{prio(p)}</priority></url>\n" for p in sorted(sitemap)) + "</urlset>\n")
    import json as _json
    shutil.copyfile(os.path.join(ROOT, "daily_prompts.json"), os.path.join(OUT, "daily-prompts.json"))
    open(os.path.join(OUT, "faq.json"), "w").write(_json.dumps([{"q": q, "a": a_, "k": k} for q, a_, k, _c in faq_data.flat()]))
    # One brain for Sarah (phone, email, chat). sarah_rules.txt is the single source of how she sells and talks.
    # The email script and the phone agent both read these two files, so a change here reaches all three.
    import re as _re
    _rules = open(os.path.join(ROOT, "sarah_rules.txt")).read().strip() if os.path.exists(os.path.join(ROOT, "sarah_rules.txt")) else ""
    _call = ("YOU ARE ON A PHONE CALL. These call rules come first and replace rules 5 and 6 of the house rules below, which are written for email. "
             "(1) Never say a web address out loud except aidealdeck dot com. Never read a longer link. Offer to email the link instead. "
             "(2) Turn one: the one card that fits and why, in a sentence or two, then one easy question. Do not use the closing line yet. "
             "(3) When they ask the price or show interest: give that card's price, then say or you can get the whole Deck, the full AI package, with its price. "
             "(4) Only after you have given both prices, close with: Just let me know how you would like to proceed, I am right here. Never put a question after it. Never say that line before both prices. "
             "(5) If they ask something you are not sure of, call get_facts before you answer. "
             "Everything else in the house rules applies on a call: talk to the one person, open softly, no flat no, never ask about money or other private details.")
    _ai = lambda t: _re.sub(r"\bAI\b", "Ai", t)
    open(os.path.join(OUT, "sarah-rules.json"), "w").write(_json.dumps({"on_a_call_read_this_first": _ai(_call), "house_rules": _ai(_rules)}))
    open(os.path.join(OUT, "sarah-facts.json"), "w").write(_json.dumps({"facts": [{"q": _ai(q), "a": _ai(_re.sub(r"<[^>]+>", "", a_))} for q, a_, k, _c in faq_data.flat()]}))
    # IndexNow key file: lets Bing and other search engines accept our "this page changed" pings.
    open(os.path.join(OUT, "e935e37b8d26a045d5adb4feab17fc3d.txt"), "w").write("e935e37b8d26a045d5adb4feab17fc3d")
    os.makedirs(os.path.join(OUT, "cards"), exist_ok=True)
    open(os.path.join(OUT, "cards", "index.html"), "w").write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Single cards | AiDealDeck</title><meta name="robots" content="noindex,follow"><link rel="canonical" href="https://aidealdeck.com/"><meta http-equiv="refresh" content="0; url=/#workers"><script>location.replace("/#workers")</script></head><body><p><a href="/#workers">See the cards</a></p></body></html>')
    open(os.path.join(OUT, "llms.txt"), "w").write(re.sub(r"\bAI\b", "Ai", extras.llms_txt(extras.CARDS, long_plain)))
    print("built:", sorted(os.path.relpath(os.path.join(d, f), OUT) for d, _, fs in os.walk(OUT) for f in fs))

if __name__ == "__main__":
    main()
