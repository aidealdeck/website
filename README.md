# Ai Deal Deck site: READ THIS FIRST (Dec 24, 2026). This section wins over everything below it and over older task prompts.

Kyle replaced the whole site on Dec 24, 2026. The old site is on the branch `old-site-2026-12-23` and its source is in `_old/` (do not build from it).

1. The pages in `docs/` ARE the source. Edit them directly. Home, `/go/`, `/how-to/` and its 10 posts, legal pages, and buyer pages (thanks, start, get-ready, my-deck, feedback, claim, prompt, tester, unsubscribe). `docs/assets/add.css`, `add.js`, `pick.js`, `live.js` are shared by every page: after changing one, raise its `?v=` on every page.
2. `python3 build.py` only refreshes Sarah's rules and facts, the question list and the daily prompts from `sarah_rules.txt`, `faq_data.py`, `daily_prompts.json`. It never touches pages.
3. Old addresses (`/demo/`, `/cards/...`, `/faq/`, `/tips/`, `/free/`, `/team/`, `/setup/` and more) are small forwarding pages. Keep them: emails and ads still use them.
4. Sarah on the site: quick answers live in `docs/assets/add.js` (FAST, CARDS). Anything else goes to the Apps Script chat, which reads `sarah-rules.json` and `sarah-facts.json`.
0. (Dec 24) `docs/` is the ONLY source; the old generator is switched off. Robot org chart "Meet your Ai team" is on the home page (#fixes) and /go (#team): same block in both files, robots are one SVG sprite, each robot opens its `d-...` dialog. /go uses the full site footer and its logo links home. Every pick-a-card prize is a discount; never a free prompt (Kyle). The cookie bar lifts the corner buttons with `--ckh`.
0b. (Dec 24) Buyer downloads have the new look too (white, blue, robots). Built from the files buyers already had: words, formulas and license IDs unchanged. The setup file now tells Claude to build a bright white dashboard. Order emails use Script Properties ZIP_<KEY>; the old files are in ZIP_OLD_<KEY> (Stripe.gs `aNewLookZips`).
0c. (Dec 24, Kyle) The product must NEVER attach to a buyer's MLS by itself. Public pages first. If a job needs the MLS, Claude stops, says many MLSs ban Ai tools, and asks the buyer; it goes on only after a clear yes, for that one job. Scheduled tasks never open an MLS. Same wording in every SETUP INSTRUCTIONS file, Setup Pack, the terms, the home FAQ and Sarah.
0d. (Dec 27, Kyle: easier to read) `#compare` is now three cards, not a chart; phones show the Deck card first. Older note: Comparison chart is `#compare` on the home page (do it yourself / Ai Deal Deck / hire someone). Keep the price source in the small note: it backs up "Often thousands". Every buy spot says a paid Claude plan is needed and that buying means agreeing to the Terms; footers have Terms, Privacy, Refunds and Cookie settings (`#cklink`, the privacy page promises it). No accept-terms box at checkout (Kyle).
0e. (Dec 25, Kyle) Free daily prompts: 180 in `daily_prompts.json`. Add new ones only at the END, so every subscriber keeps their place. Buyers get their own prompts first (118 by card, private `buyer-prompts.json` in the product folder on Drive; Setup.gs `bp...` picks). Their Copy button opens `/prompt/#b=...`; the page shows it only if its fingerprint (first 20 of sha256 of title, why, prompt joined by line breaks) is in the `OK` list in `docs/prompt/index.html`. New buyer prompt = add its fingerprint there too. On `/go/` the $49 opens checkout. The headline does NOT (Dec 27, Kyle): it jumps to `#team`. Never link the headline to checkout again: curious taps were opening Stripe. Visitors from the free-prompt ad (`utm_content=free_prompt` and `#daily`) do not get the pick-a-card pop-up.
0f. (Dec 25, Kyle) Email rules, code in Setup.gs `grow...`, switch GROW_ON (growOn / growOff). (1) The $30 "rest of the Deck" offer is in the order email and goes again on day 3, ONLY to people who bought exactly ONE card. Never to Deck buyers or anyone else. It is always on; GROW_ON only controls (2). (2) Free daily-prompt people with no link tap in 30 days get one prompt a week; buyers always stay daily. Email links carry `e=<unsubscribe id>`; `live.js` removes it from the address and sends action `seen`. (3) Daily send limit is no longer fixed at 100: it starts at 1,500 and lowers itself if Google refuses, always keeping 30 for orders. (4) Stripe does not hand us the email of someone who leaves checkout (0 of 58 on Dec 25), so our own cart reminders only reach people who typed their email on the site. Dec 25: Kyle accepted Stripe's promotional email terms. Once the Stripe key has "Payment Links: Write", `aOptIn` (Stripe.gs) turns on the opt-in box on every checkout link by itself, and `stripeCarts_` gives people who ticked it the cart reminders. Those people get cart reminders only, never the daily prompt.
0g. (Dec 25, Kyle: make phones quicker) Speed rules, keep them: Google, Meta and Clarity load AFTER the page (`tagJS` list in `live.js`: first touch or scroll, or 2 seconds after load). Never add a script tag for a tracker to a page. Every image needs real alt text, never `alt=""`. Tap targets on phones are 44px or taller (end of `add.css`).
0h. (Dec 27, Kyle) Refunds: anyone who asks within 7 days gets their money back, no reason needed, by the short form or an email. Limits: one refund per person, files not shared, no open chargeback. Same wording on /refund/, the Terms (section 5), the FAQs, Sarah's rules and her quick answer. Do not bring back "refunds are not automatic" or "our team reviews it". The privacy page says we email people who start an order and do not finish.
0i. (Dec 27, Kyle) After someone sends the free-prompt form, one pop-up offers all 7 cards for $49 with one button to checkout (`offer()` in add.js; not on /my-deck/). Then we follow up until they buy: cart reminders if they tapped the button, offer emails if they did not (Setup.gs `offer...`, switch OFFER_ON, turned on Dec 27 2026 with Kyle's yes). Buyers and unsubscribers never get them.
0j. (Dec 27, Kyle: less taps) A won discount goes on every checkout link by itself (`prefilled_promo_code`); nobody types a code. The prize email links straight to checkout with the code on it.
0k. (Dec 27) Logo SVGs must not use `<mask>`: iPhones ignore it inside an <img> and the "Ai" disappears. Plain shapes only.
0l. (Dec 27, Kyle) Every pick-a-card prize has its own Stripe checkout link with the right price from the start (script `aPrizeLinks`, saved in PRIZE_LINKS; the `pick` answer carries them as `links`; the promo code is only the backup). They stop on Feb 1 by themselves. One-card buyers who answer /feedback/?for=one get the rest of the cards for $25 (normally $30); the page shows the price only after the script finds their one-card order.
0o. (Dec 27, Kyle) Share link: the sharer gets $10 for each friend who buys with it (was a free card); a friend who buys ONE card gets a second one free. Deck buyers NEVER get a free card, now or later: the Deck already has all 7. Paid after the friend's 7-day guarantee. The script emails Kyle "SEND $10"; a person sends it.
0n. (Dec 27, Kyle) Deck buyers who answer /feedback/?for=deck get $10 back on the card they paid with, one per buyer, good or bad answers alike. The script emails Kyle "SEND $10 BACK"; a person refunds it in Stripe. When a review from a rewarded buyer is shown on the site, say next to the reviews that buyers get a thank-you for answering.
0m. (Dec 27, Kyle) "How it works" keeps its Get the Deck button on phones.
0p. (Jan 1, 2027, Kyle) The site speaks to beginners. Headline on the home page and `/go/`: "Implement Ai into your real estate business today" (Kyle likes it; never put a price in the website headline, the button says it). The ad headline is "New to Ai? Start here for $49". Line under the site headline, Kyle's words: "Not sure where to start with Ai for your real estate business? Start building Ai agents, all for just $49 with AiDealDeck. Everything you need to begin, just copy and paste." Keep both. On Feb 1 the script changes the $49 in them; reread them that day ("just $199").
5. Pop-up: "Pick a card", 5 seconds after the page opens (`docs/assets/pick.js`), on every page that has it EXCEPT `/go/`. On `/go/` it never opens by itself (Kyle, Dec 27); it only opens there if someone asks Sarah for a discount. On phones the cards hide while the email box is in use so the keyboard never covers it (`.kb`). The prizes are a secret (Kyle, Dec 27): never show the amounts on the site, in the FAQs or from Sarah before someone picks. The cards shuffle the moment they tap and keep going until our script answers. The headline is "Implement Ai into your real estate business today". The buttons say "Get the Deck: $49". Keep both (Kyle).
6. FEB 1, 2027 PRICE SWITCH, replaces the old site steps: run `python3 price_switch_feb1.py`; then by hand fix prices and sale lines in `faq_data.py` and `sarah_rules.txt` (the Deck costs less than FIVE single cards at $199 / $49, not three); run `python3 build.py`; run `python3 price_switch_feb1.py --check` until only harmless lines are left (a "February 1" date in a post, for example); commit "Feb 1: prices 199 / 49" and push. Also: the $25 and $30 "rest of the cards" offers end that day (script `restOn_`, `rest25_`, `prizeLinksEnd_`; /feedback/ and /start/ switch their own words); take the $25 out of the feedback answer in `faq_data.py`, take the $30 out of the "Can I upgrade to the Deck?" answer and the $30 block out of docs/thanks/. No posters need re-rendering: no video or picture on the new site shows a price.

---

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

### Added Nov 28 evening (read this on Dec 1)
- **Five card videos were replaced on Nov 28, 9 PM** (robot style, 24 seconds, with example screens). Their thumbnails use `?v=10`: on Dec 1 change `?v=10` to `?v=12` as well as `?v=9` and `?v=1`. Their Dec 1 thumbnails are already in `assets/video/dec1/`. The new videos show no price inside the video.
- **Video thumbnails have the sale price drawn into the picture.** Ready-made Dec 1 versions ($199 / $49, no sale line) are in `assets/video/dec1/`. On Dec 1: copy every file in `assets/video/dec1/` over the file of the same name in `assets/video/`, then change every `?v=9` and `?v=1` after a `.jpg` in `src/`, `extras.py` and `build.py` to `?v=12` so browsers reload them. Sources are in `_src/posters/` (1280x720 HTML pages).
- **Second countdown script** in `src/_foot.html` (the one that builds `#dealbar` and `.mcd`, right after the `data-left` script). It removes itself after midnight, but delete it with the first one. CSS for `#dealbar` and `.mcd` in `assets/site.css` can stay.
- **New pages and sections with prices:** `src/go.html` (short ad page), `src/team.html`, `src/tips.html`, `src/about.html`, the three-column compare (`id="scratch"`) on `src/index.html` and `src/howto-index.html`, the demo (`src/demo.html`, two buy rows), `shop_section()` and `VIDEO2` in `build.py`, the chat row `.chatcta` and the mobile bar `Build your Deck: $49` in `extras.py`.
- **Deck buttons now read** `Build your Deck: <s class="strike sm">$199</s> $49` (or just `Build your Deck` next to a big price). On Dec 1 they become `Build your Deck: $199`.
- **"7 cards"** is the count everywhere (5 worker cards + 2 bonus cards). Keep it.
- Do not bring back: "Click. Pay. Card lands in your email", any setup time, "closings booked", the file-preview pop-up.

## Nov 28 night: full-site pass (for whoever edits next)
- Phone home hero: order is headline, sub, Build your Deck button, video, two chips. The phone video picture is `assets/video/start-to-finish-phone.jpg` (source `_src/posters/poster-phone.html`). It has NO price on it, so Dec 1 needs no change there.
- Desktop hero picture `start-to-finish-poster.jpg` and `start-to-finish.jpg` now say "Build your Deck" (source `_src/posters/poster.html`); the Dec 1 copies in `assets/video/dec1/` were re-made to match ($199, no strike).
- Dates ("Nov 30", "Dec 1") and set phrases (word-for-word, Lead-for-Life, ...) are kept on one line by a small script in `_foot.html` (ADD_glue) that runs in the browser. The built pages in docs/ keep PLAIN text, so every price-switch search for "Nov 30", "Dec 1" or "Jan 31" still works. Do not move this into build.py.
- `_foot.html` has three text scripts: sentence keeper (ADD_sb), last-line glue (__nowidow, now also short lines and headings), and the "Ai inside capitals" fixer (ADD_aik). `.start3>div>span` is the number circle: do not go back to `.start3 span`.
- Rating rows on /feedback/ are `<div class="fblbl">`, not `<label>`: a label made the first button react to every hover and tap.
- /tmp scan scripts were used for this pass: overflow, one-word last lines, wrapped buttons, hero balance, banned words at 360 to 1920 px.

## For the ads chat: what Dec 1 needs (the price-switch tasks never touch ads)
- Ad text was rewritten Nov 28 at 11 PM. Meta (3 running Deck ads): "Put Ai to work in your real estate business. 7 ready-made cards for $49. Black Friday price ends Nov 30. ..." with headline "7 Ai cards for real estate pros: $49 through Nov 30". Google search ad: headlines "The Ai Agent Deck: $49" and "Black Friday: $49 Thru Nov 30", description "Black Friday launch price: $49 through Nov 30. It goes to $199 on Dec 1.", callout "$49 Through Nov 30". Google picture ad: description ends "$49 through Nov 30."
- On Dec 1 each of those needs $199 (cards $49) and no Black Friday or Nov 30 wording. Edit the running ads; do not rebuild them.
- Google picture ad pictures: the Dec 1 versions ($199, no crossed-out price) are ready in `_gads/dec1-landscape.jpg`, `dec1-square.jpg`, `dec1-portrait.jpg`. Upload them and untick the three "-ai.jpg" ones.
- Meta ads end Dec 1 12:00 AM and the Google campaigns end Nov 30, so each also needs a new end date, with Kyle's yes, before it can run at the new price.

## Dec 1 price switch: late notes (Nov 28, 11:45 PM). These win over anything above.
- Thumbnail version numbers are now mixed (`?v=1`, `?v=2`, `?v=9`, `?v=10`, `?v=11`). On Dec 1, after copying `assets/video/dec1/*` over `assets/video/`, set EVERY number that follows `.jpg?v=` in `src/`, `extras.py` and `build.py` to `20`. `start-to-finish-phone.jpg` has no price in it and has no Dec 1 copy: leave the picture, the new number is harmless.
- `src/_foot.html` now also holds helper scripts that must STAY: the sentence keeper (`ADD_sb`), the last-line glue (`__nowidow`), the "Ai in capitals" fixer (`ADD_aik`), the date and phrase glue (`ADD_glue`) and the phone-poster swap. Only the two countdown scripts (the `data-left` one and the one that builds `#dealbar` / `.mcd`) and the "saleover" banner go.
- Dates in `src/` and in the built pages are plain text ("Nov 30", "Dec 1"). Keep it that way: never write a date with `&nbsp;`.
- The how-to guides' buy buttons now read "Get this card: $49 struck, $19" and become "Get this card: $49".
- `src/start.html`, `src/feedback.html` and `src/unsubscribe.html` carry no price: do not touch them.
- Ads are not part of the site switch. See "For the ads chat: what Dec 1 needs" above.

## Nov 29: sale extended to Dec 6 (Kyle). These win over every note above.
- The Black Friday prices ($49 Deck, $19 cards) now run through Dec 6, 2026. Regular prices start Dec 7. Every "Nov 30" on the site became "Dec 6" and every "Dec 1" became "Dec 7"; the countdown ends Dec 7 12:00 AM Central. The sale is called "Black Friday" all week (the Cyber Monday name switch in `_head.html` is turned off).
- The old "Dec 1 price switch" scheduled task is switched OFF. A new switch for Dec 7 must search for "Dec 6" and "Dec 7", not "Nov 30" and "Dec 1". The `assets/video/dec1/` pictures are still the plain-price thumbnails to copy in.
- Thumbnails were re-made with "through Dec 6"; every `.jpg?v=` is 21.
- Pop-up on phones (760px and under): the pick-a-card game now waits 30 seconds or until the visitor scrolls past the first screen. Desktop is unchanged.

## Dec 7 price switch: how to read the notes above (written Nov 29). This wins over everything above.
- The switch now happens Dec 7, 2026 at 12:00 AM Central. Every instruction above that says "Dec 1" (as the day of the switch) means Dec 7.
- In every search list above, read "Nov 30" as "Dec 6", "November 30" as "December 6", "Dec 1" as "Dec 7", "2026-11-30" as "2026-12-06". The site holds no "Nov 30" any more.
- Sale wording to remove on Dec 7: "Black Friday", "through Dec 6", "Dec 6", "ends Dec 6", "It goes to $199 on Dec 7", "Goes to $49 on Dec 7", "From Dec 7", "starting Dec 7", the countdown (`Date.UTC(2026,11,7,6,0,0)` in `src/_foot.html` and `SALE_ENDS = "2026-12-06"` in `extras.py`).
- The Cyber Monday switch in `src/_head.html` is already neutralised (`if(false)`); delete that script.
- Thumbnails: copy `assets/video/dec1/*` over `assets/video/`, then set EVERY number after `.jpg?v=` in `src/`, `extras.py` and `build.py` to 30 (they are 21 now).
- `src/unsubscribe.html` got one-tap reasons on Nov 29. It has no price: do not touch it.
- Commit message must still start with "Dec 1: regular prices" (the Dec 20 and Feb 1 tasks look for it). Use: `Dec 1: regular prices $199 / $49 (switched Dec 7)`.
- The email script (Apps Script, version 81) switches its own prices and sale lines by date; it was moved to Dec 6 / Dec 7 on Nov 29. Nothing to do there.
- Ads on Dec 7: Meta 'BF 2026 — A Deck (landing page views)' ad set ends Dec 7 12:00 AM; its two ads say "Black Friday price ends Dec 6" and "$49 through Dec 6". Google Search and Pictures campaigns end Dec 6; the search ad says "Black Friday: $49 Thru Dec 6" and "through Dec 6. It goes to $199 on Dec 7."; the picture ad says "$49 through Dec 6." The Meta purchase campaign is off (Kyle, Nov 29). Meta audience is real estate job titles (Kyle, Nov 29): do not widen it.
- Home hero and `src/go.html` each have a line with id `gasline` ("Pay $49 once. About one tank of gas. Yours to keep.", Kyle, Nov 29). DELETE that whole div on Dec 7: it is only true at $49. It may come back with the Dec 20 sale.
- Six real-setup videos went live Nov 29 (`assets/video/*-setup.mp4`, posters `*-setup.jpg`). They show no price: no change on Dec 7.

- Nov 29, 8 PM: the home page proof video (dashboard-demo.mp4, 53 seconds) uses the cover `assets/video/kpi-tracker-53.jpg` (the KPI Tracker cover with "53 SECONDS"). Its Dec 7 copy is `assets/video/dec1/kpi-tracker-53.jpg`, so the copy step covers it. All home page videos play in place (no enlarge); the /go/ video too.

- Nov 30, 9 AM: /go/ on phones has a proof line under the buy button (`#proofline`, phones only) and a bottom buy bar (`#mbar`, buy button only, hidden while a buy button is on screen; script added in build.py for go/index.html). The bar text 'Build your Deck: $49' comes from `extras.nudge`, so the Dec 7 price switch must change it there as on other pages.
