#!/usr/bin/env python3
"""New site (Dec 24, 2026). The pages in docs/ ARE the source: edit them directly.
This only refreshes the shared data files: Sarah's rules and facts, the question list and the daily prompts.
Run it after changing sarah_rules.txt, faq_data.py or daily_prompts.json."""
import json, os, re, shutil
import faq_data
R = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(R, "docs")
ai = lambda t: re.sub(r"\bAI\b", "Ai", t)
call = json.load(open(os.path.join(D, "sarah-rules.json")))["on_a_call_read_this_first"]
rules = open(os.path.join(R, "sarah_rules.txt")).read().strip()
w = lambda n, o: open(os.path.join(D, n), "w").write(json.dumps(o))
w("sarah-rules.json", {"on_a_call_read_this_first": call, "house_rules": ai(rules)})
w("sarah-facts.json", {"facts": [{"q": ai(q), "a": ai(re.sub(r"<[^>]+>", "", a))} for q, a, k, _c in faq_data.flat()]})
w("faq.json", [{"q": q, "a": a, "k": k} for q, a, k, _c in faq_data.flat()])
shutil.copyfile(os.path.join(R, "daily_prompts.json"), os.path.join(D, "daily-prompts.json"))
# The copy page (docs/prompt/) carries the same list inside it, so an email's "Copy this prompt" link always opens the right one.
pp = os.path.join(D, "prompt", "index.html"); h = open(pp).read(); k = h.index("[[", h.rfind("<script", 0, h.index("var t=D[n-1]")))
_old, e = json.JSONDecoder().raw_decode(h, k)
open(pp, "w").write(h[:k] + json.dumps(json.load(open(os.path.join(R, "daily_prompts.json"))), ensure_ascii=False).replace("</", "<\\/") + h[e:])
print("data files refreshed; only the prompt list inside docs/prompt/ was touched")
