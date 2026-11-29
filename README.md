# Ai Deal Deck site

Source in `src/`, built pages in `docs/` (served by GitHub Pages at aidealdeck.com). Rebuild with `python3 build.py`.

## Dec 1 price switch: inventory (written Nov 28, 4:15 PM, after the wording changes)

The sale wording changed on Nov 28. Whoever runs the Dec 1 switch must search for ALL of these in `src/*.html`, `src/_head.html`, `src/_foot.html`, `extras.py`, `build.py`, `faq_data.py`, `sarah_rules.txt`, then rebuild and grep `docs/` for leftovers. Counts are as of Nov 28.

| Find | Count | Becomes on Dec 1 |
|---|---|---|
| `<s class="strike sm">$199</s> $49` (Deck buttons) | 23 | `$199` |
| `<s class="strike sm">$49</s> $19` (card buttons) | 21 | `$49` |
| `<s>$199</s> $49`, `<s>$49</s> $19`, `<s>$199</s></small><b>$49</b>` (fan badge, shop cards, alt-buy, deck band `pc-big`) | several | plain new price |
| `data-value="49"` on Deck links / `data-value="19"` on card links | 33 / 22 | `199` / `49` |
| `Black Friday` (27), `Cyber Monday` (2), `launch price` | | remove the sale line, or "Price: $199" |
| `Nov 30` (27), `November 30` (3) | | remove |
| `The price goes to $199 on Dec 1.` / `Goes to $49 on Dec 1.` / `From Dec 1: $49 a card, $199 for the Deck.` / `Then $199.` / `Then $49 a card, $199 for the Deck.` | | remove |
| `You save $150` | 2 | remove |
| `Start with one card for $19, or get all five plus both bonus cards for $49.` (build.py) | 1 | $49 / $199 |
| `One card alone is $19, so the Deck is five cards for the price of about two and a half` (build.py) | 1 | rewrite with $49 / $199 |
| `Get all seven now at the $49 Black Friday launch price.` (build.py stack) | 1 | `Get all seven for $199.` |
| `var TIP='Through Nov 30 the full Deck is $49, not $199.'` (extras.py chat) | 1 | new tip, no sale |
| Chat lines "before the sale ends" (extras.py) | 2 | remove |
| topnote `<span data-sale>Black Friday</span>: $49. <b data-left>Ends Nov 30.</b>` (index, build.py x2) | 3 | empty |
| `data-sale` script in `_head.html` (Cyber Monday on Nov 30) and `data-left` countdown in `_foot.html` | 2 | harmless after Dec 1; may be removed |
| FAQ "How much does it cost?" (faq_data.py) | 1 | "The AI Agent Deck is $199 and each single card is $49." |
| Comparison buttons: `Do it yourself:`, `Save the time:` with struck prices (index, howto-index) | 3 | plain `$199` |
| `Get it: <s class="strike sm">$49</s> $19` on the five worker cards (index) and `$49→$19` on /prompt/ | 6 | `$49` |
| Email script (Setup.gs): prices and the sale line switch by date on their own; check `deckBtn_` and the SELL block after midnight. |

Rules that still hold on Dec 1: write Ai not AI (the builder does it), no "regular price", no "was/regularly", no setup time, nothing cut off, short last rows centered. The Christmas and New Year's sale (Dec 20 to Jan 31) puts $49 / $19 back.

- Dec 1: `assets/video/start-to-finish-poster.jpg` (home hero video thumbnail) shows "$199 $49" and "Black Friday price through Nov 30". Re-render from /home/claude/video/poster/poster.html with the new price.

- Dec 1: every video thumbnail in `assets/video/*.jpg` is a designed poster with the price on it ("Get this card: $49 $19", "Build your Deck: $199 $49", "Black Friday price through Nov 30"). Sources: /home/claude/video/poster/p_<name>.html. Re-render all with the new prices and bump ?v= on the poster links.

- Dec 4: the pick-a-card codes WIN10H6RZ2, WIN15T4KP7, WIN20M8XQ3 and the survey code THANKSB7Q4 end on Gumroad on Dec 4. Renew them (or make new ones and update PICK_CODES and the THANKS code in the Apps Script) before then. WIN5P7KD2 (5%) has no end date. The chat box has a "Build your Deck: $199 $49" button (extras.py chat()) that needs the Dec 1 price.
