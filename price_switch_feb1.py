#!/usr/bin/env python3
"""Feb 1, 2027: Deck $199, single cards $49. Run once: python3 price_switch_feb1.py  (add --check to only look for leftovers)."""
import glob, os, re, subprocess, sys
R = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(R, "docs")
LINK = {"28E00j8WD1na6ur54ldQQ00": "eVq28rfl17Ly6ur7ctdQQ01", "7sYdR9c8P2ref0X40hdQQ02": "4gM6oH0q78PCaKH2WddQQ03", "aFa6oHb4L9TG6ur7ctdQQ04": "14A28r1ub5Dq9GDaoFdQQ05",
        "fZu8wP5Kre9W9GD40hdQQ06": "28EcN55Krd5Sf0XcwNdQQ07", "dRm3cvb4LaXK7yvfIZdQQ08": "aFa14n7Sz0j6f0XcwNdQQ09", "cNi3cv6OvaXKg51cwNdQQ0a": "eVq5kDc8PaXKdWT7ctdQQ0b"}
PHRASES = [  # exact sale wording first
    ("The Deck is $49 one time through January 31, 2027. It goes to $199 on February 1. Any single card is $19 during the sale.", "The Deck is $199, one time. Any single card is $49."),
    ("If you want three, the Deck costs less", "If you want all five, the Deck costs less"), ("Through Jan 31. Claude helps", "Claude helps"), ("at $199 (the price from Feb 1)", "at $199"),
    ("$49 one time through Jan 31.", "$199 one time."), ("One payment of $49 through Jan 31.", "One payment of $199."), ("One payment. $49 through Jan 31.", "One payment. $199."),
    ("Goes to $199 on Feb 1.", ""), ("One payment. </p>", "One payment.</p>"), ('<span class="save">Sale price through Jan 31</span>', ""), ("Through Jan 31. Single cards are $19.", "Single cards are $49."),
    ("All 7 Ai workers are $49, one time. That price ends January 31, then it's $199. Just want one? Any card is $19.", "All 7 Ai workers are $199, one time. Just want one? Any card is $49."),
    (" while the price is $49?", "?"), ("$49 one time through January 31, 2027, then $199. Single cards are $19.", "$199 one time. Single cards are $49."),
    ("DECK,'The AI Agent Deck',49]", "DECK,'The AI Agent Deck',199]"), ("'The AI Agent Deck',49]", "'The AI Agent Deck',199]")]
FILES = [f for f in glob.glob(D + "/**/*", recursive=True) if f.endswith((".html", ".js", ".txt")) and "/dl/" not in f] + [R + "/sarah_rules.txt", R + "/faq_data.py"]
LEFT = re.compile(r"three single cards|jan(?:uary)? 31|feb(?:ruary)? 1\b|holiday sale|sale price through|\$19\b|" + "|".join(LINK), re.I)
def swap(t, f):
    for a, b in PHRASES: t = t.replace(a, b)
    for a, b in LINK.items(): t = t.replace(a, b)
    if not f.endswith((".py", "sarah_rules.txt")):
        t = re.sub(r"\$49(?!\d)", "$199", t); t = re.sub(r"\$19(?!\d)", "$49", t); t = re.sub(r'data-value="49"', 'data-value="199"', t); t = re.sub(r'data-value="19"', 'data-value="49"', t)
        t = re.sub(r'"price": ?"49(?:\.00)?"', '"price": "199"', t); t = re.sub(r'"price": ?"19(?:\.00)?"', '"price": "49"', t); t = re.sub(r',? ?"priceValidUntil": ?"2027-01-31"', "", t)
        t = t.replace("c[0],19]", "c[0],49]")
        t = re.sub(r"\?v=1224\w", "?v=0201", t)
    return t
if "--check" not in sys.argv:
    assert "eVq28rfl17Ly6ur7ctdQQ01" not in open(D + "/index.html").read(), "already switched"
    for f in FILES:
        s = open(f).read(); n = swap(s, f)
        if n != s: open(f, "w").write(n)
    print("switched. NOW FIX faq_data.py and sarah_rules.txt BY HAND (prices, sale dates), run python3 build.py, then run this again with --check")
for f in FILES + [D + "/faq.json", D + "/sarah-facts.json", D + "/sarah-rules.json"]:
    for m in LEFT.finditer(open(f).read()):
        s = open(f).read(); print("LEFT", os.path.relpath(f, R), "...", s[max(0, m.start() - 70):m.end() + 50].replace("\n", " "))
