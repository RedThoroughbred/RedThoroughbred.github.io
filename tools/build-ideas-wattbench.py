#!/usr/bin/env python3
"""Writes wattbench/ideas.html ("Things you can do with WattBench") from IDEAS below.

The page shell (head, header, footer with the FNB58 line) is copied from
wattbench/recipes.html. Pictures are screens the site already shows, picked so
none carries the meter's serial number, a phone carrier or a 1.2-era screen
(see the docs audit of 2026-12-17). Where no clean picture exists, the frame
holds a line of text instead.

    python3 tools/build-ideas-wattbench.py && python3 tools/build-ai-docs.py tools/ai-docs-wattbench.json
"""
import html
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "wattbench"
BASE = "https://redthoroughbred.github.io/wattbench"
FILL = {
    "docs": BASE + "/llms-full.txt",
    "guide": BASE + "/guide.md",
    "recipes": BASE + "/recipes.md",
}
NOTICE = "DO NOT PURCHASE THE APP IF YOU DO NOT ALREADY HAVE THE FNB58 DEVICE."

CATS = [
    ("tests", "Guided tests", "the four tests, each ending in a report"),
    ("chargers", "Chargers and cables", "what a charger announces, and where the power goes"),
    ("watch", "Watch it without looking", "Lock Screen, Siri, Shortcuts and alerts"),
    ("two", "Two meters", "before and after, side by side (needs a second FNB58)"),
    ("record", "Recordings and reports", "long runs, markers, PDFs and files"),
    ("ai", "Your data, your AI", "WattBench has no AI inside; these hand your numbers to one you choose"),
]

# shot = assets/<path> · film = (mp4, poster) under assets/ · art = a line of text in an empty frame
IDEAS = [
    dict(cat="tests", id="bank-truth", title="Is my power bank really what the label says?",
         shot="guide/powerbank-report.jpg", cap="A test stopped early: the report says its figures are a lower bound",
         text="Power Bank Capacity drains the bank through a USB load and compares what came out with the label. 60–75 % of the label is normal for a healthy bank: turning the cell's voltage into USB's loses energy.",
         steps=["Tests → <b>Power Bank Capacity</b>; enter the rated mAh.",
                "Connect power bank → FNB58 → load, tap <b>Start</b>, then switch the load on.",
                "It stops by itself 30 s after the bank shuts off."],
         more="recipes.html#bank",
         prompt="Read {docs} (WattBench's docs). My power bank's label says [20,000 mAh]. WattBench measured [the Wh and the cell-equivalent mAh from the report] at [1 A]. Explain in plain words whether that's normal, what cell-equivalent means, and what else could explain a low result."),
    dict(cat="tests", id="phone-curve", title="How fast does my phone really charge?",
         shot="guide/fullscreen-10min.jpg", cap="Ten minutes of voltage, with the charger's marker",
         text="Device Charge splits a charge into Fast, Tapering and Trickle, and estimates what went into the battery.",
         steps=["Tests → <b>Device Charge</b>.",
                "Connect charger → FNB58 → cable → phone.",
                "It stops when the current stays under 100 mA for 2 minutes."],
         more="recipes.html#phone",
         prompt="Read {docs} (WattBench's docs). Here's my Device Charge result: [paste the Copy Summary, or the phase times and peak power]. Explain the fast, tapering and trickle phases, whether my charger or cable is the bottleneck, and what to try next."),
    dict(cat="tests", id="cable-shootout", title="Rank every cable in the drawer",
         shot="14-07-tests.jpg", cap="The four guided tests",
         text="Cable & Charger Check steps the load, fits a line through the readings and grades the resistance: Excellent up to 150 mΩ, Good up to 300, Fair up to 500, Poor above.",
         steps=["Tests → <b>Cable &amp; Charger Check</b>; name the cable.",
                "Connect charger → cable → FNB58 → load and follow the current steps.",
                "Sessions → <b>Edit</b> → select the checks → <b>Compare</b>."],
         more="recipes.html#cables",
         prompt="Read {recipes} (WattBench's test recipes). I'm about to test [8] USB cables with Cable & Charger Check. Make me a checklist: how to name each one, the order to test them in, and how to read the grades. Then tell me which result would make you throw a cable out."),
    dict(cat="tests", id="data-cable", title="Charge-only or data cable? A minute to know",
         art="D+ / D− at the charger … and through the cable?", cap="Data Cable Check: no load needed",
         text="Charge-only cables leave out the two data wires. WattBench reads the charger's D+ and D− signature straight from the charger, then through the cable: if it comes through, the cable has data wires.",
         steps=["Tests → <b>Data Cable Check</b>; name the cable, <b>Start</b>.",
                "Plug the FNB58 straight into the charger.",
                "Then plug it in through the cable."],
         more="guide.html#datacheck",
         prompt="Read {guide} (WattBench's user guide). The Data Cable Check said [its result] for my cable. Explain how the check works, when it can't tell (a charger with no signature), and whether I can trust that cable for [a phone backup to a computer]."),

    dict(cat="chargers", id="charger-badge", title="What is my charger announcing?",
         shot="guide/lines-card.jpg", cap="USB DATA LINES: this charger says Apple 2.4 A",
         text="Chargers use D+ and D− to say what they can do. WattBench names the patterns it knows (Standard USB, BC 1.2, Apple, Samsung, Quick Charge, USB PD) and shows no badge rather than guess.",
         steps=["Plug the FNB58 into the charger.",
                "Read the <b>USB DATA LINES</b> card on the Live tab.",
                "Compare chargers by their badge and D+ / D− volts."],
         more="guide.html#lines",
         prompt="Read {guide} (WattBench's user guide). My charger shows [the badge, and the D+ and D− voltages] on the USB DATA LINES card. Explain what it is announcing, what a phone may draw because of it, and what WattBench can't see (for example PD messages, which travel on a wire the meter doesn't report)."),
    dict(cat="chargers", id="charger-lineup", title="Which charger is the best one?",
         shot="guide/insights-histogram.jpg", cap="Insights: power distribution, and Voltage vs current saying No fit when the current barely changed",
         text="Run the same check on each charger with the same cable. Insights' Voltage vs current estimates the source resistance once the current has varied by at least 300 mA.",
         steps=["Cable &amp; Charger Check on each charger, same cable.",
                "Open each session's <b>Insights</b>.",
                "Compare them side by side."],
         more="recipes.html#chargers",
         prompt="Read {docs} (WattBench's docs). I ran Cable & Charger Check on [3] chargers with the same cable. Results: [paste each Copy Summary, or resistance and peak power]. Rank them, explain source resistance in plain words, and say which I should keep by the bed."),
    dict(cat="chargers", id="shut-off", title="Find where a power bank switches itself off",
         shot="guide/fullscreen-current.jpg", cap="The current chart, full screen",
         text="Many power banks turn off when the draw is too small, which is why tiny gadgets stop charging. Step the load down while recording and watch where the current falls to zero.",
         steps=["Start a recording with the load at 0.2 A.",
                "Step it down (0.1 A, 0.05 A…) and add a marker at each step.",
                "Open the session's current chart: the drop is the cut-off."],
         more="guide.html#record",
         prompt="Read {docs} (WattBench's docs). Help me find the current below which my power bank switches off, using WattBench and [a USB load with a dial]. Give me a step plan with markers, and how to read the answer from the session's chart."),
    dict(cat="chargers", id="idle", title="Hunt for idle drain",
         art="0.000 A … or 3 mA?", cap="Live switches to mA by itself",
         text="Earbud cases, watch chargers and smart plugs sit plugged in all year. A plain cable should draw about 0 mA; a few mA from a charging case is normal standby.",
         steps=["Plug each thing in through the FNB58.",
                "Read the current on the Live tab (in mA) and the power in mW.",
                "Note anything with a steady draw and no reason for it."],
         more="recipes.html#idle",
         prompt="Read {recipes} (WattBench's test recipes). I measured these idle draws: [list: device, mA, mW]. Work out what each costs per year at [my electricity price per kWh], and which are worth unplugging."),

    dict(cat="watch", id="lock-screen", title="Watts on the Lock Screen",
         art="Lock Screen · Dynamic Island · StandBy · Smart Stack", cap="Live readings while you record (iPhone)",
         text="While a recording runs, the Lock Screen and Dynamic Island show live watts, volts, amps, energy and the timer. An Apple Watch shows them in its Smart Stack (iOS 18 and watchOS 11). The Island, StandBy and the Watch are iPhone only.",
         steps=["Start a recording (or the title menu → <b>Show Live Readings on Lock Screen</b>).",
                "Lock the phone.",
                "Glance at it, or at your watch."],
         more="guide.html#lock",
         prompt="Read {guide} (WattBench's user guide). I want to watch a [3-hour] charge without unlocking my iPhone. Explain which WattBench readouts I get on the Lock Screen, Dynamic Island, StandBy and my Apple Watch, what each needs, and how to set it up."),
    dict(cat="watch", id="siri", title="Ask Siri what it's drawing",
         art="“What is WattBench reading?”", cap="Siri answers without opening the app",
         text="Siri reads out the volts, amps and watts when a meter is connected. Other phrases start a recording or open the live readings.",
         steps=["Connect the meter.",
                "Say “What is WattBench reading?”.",
                "Or “Start a WattBench recording”."],
         more="guide.html#lock",
         prompt="Read {guide} (WattBench's user guide). List the Siri phrases WattBench understands, what each one does, and when the current-reading answer won't work."),
    dict(cat="watch", id="shortcut-log", title="A Shortcut that writes the reading down", tag="Try it",
         art="Current Reading → Append to Note", cap="WattBench's actions in the Shortcuts app",
         text="In the Shortcuts app, WattBench's <b>Current Reading</b> action gives the reading as text, so a Shortcut can add it to a note with the time. It needs a connected meter and a fresh reading.",
         steps=["Shortcuts → <b>+</b> → add WattBench's <b>Current Reading</b>.",
                "Add <b>Append to Note</b> with the date and the result.",
                "Run it from a widget or by voice."],
         more="guide.html#lock",
         prompt="Read {guide} (WattBench's user guide). Help me build an iPhone Shortcut that runs WattBench's Current Reading action and appends the result, with the date and time, to a note called [Bench log]. Step by step in the Shortcuts app."),
    dict(cat="watch", id="heat", title="Get warned when a connection gets hot",
         shot="guide/alert-presets.jpg", cap="Alert presets, including Heat & fast-charge watch",
         text="Alert rules check every reading. Over-temperature (45 °C by default) uses the meter's own temperature, a good sign of a hot connection, not the phone's.",
         steps=["Gear → <b>Alert Rules</b> → <b>Add preset</b> → <b>Heat &amp; fast-charge watch</b>.",
                "Record a charge.",
                "A banner, a notification and a marker tell you when."],
         more="recipes.html#heat",
         prompt="Read {docs} (WattBench's docs). Suggest alert rules for [charging an e-bike light overnight from a power bank]: which presets and limits, and what I should do when each one fires."),
    dict(cat="watch", id="fast-lost", title="Catch fast charging dropping out",
         shot="guide/alert-rules.jpg", cap="Rules: Over-temperature and Fast charge lost",
         text="“Fast charge lost” fires when the charger leaves fast mode for 3 seconds, and puts a marker on the recording where it happened.",
         steps=["Add the <b>Heat &amp; fast-charge watch</b> preset.",
                "Record a charge with your usual cable.",
                "Read the markers in the session."],
         more="recipes.html#fast",
         prompt="Read {docs} (WattBench's docs). My phone's fast charging dropped out [3 times] in a recording (Fast charge lost markers at [times]). List the likely causes, from cable to heat to the phone itself, and a test in WattBench for each."),

    dict(cat="two", id="efficiency", title="How much does an adapter waste?",
         shot="14-03-two-meters.jpg", cap="Two meters in Efficiency mode (demo readings)",
         text="One meter before the adapter, one after. WattBench shows the efficiency and the watts lost as heat. Match Meters first; over 100 % means In and Out are swapped.",
         steps=["Settings → <b>Use two meters</b>; connect both.",
                "<b>Match Meters</b>, then mode <b>Efficiency</b>.",
                "Record <b>Both</b>."],
         more="recipes.html#efficiency",
         prompt="Read {docs} (WattBench's docs). My [USB-C hub] measured [efficiency %] and [loss W] at [output W]. Is that normal, how much is it per year if it runs [8] hours a day, and how could I get a fairer number?"),
    dict(cat="two", id="cable-two", title="A cable's resistance, no load dial needed",
         film=("guide/two-meters-match.mp4", "guide/two-meters-match.jpg"), cap="Match Meters, then a cable's resistance",
         text="With a meter at each end of a cable, Cable mode reads the voltage it drops and its resistance from whatever current flows (0.2 A or more).",
         steps=["Two meters, <b>Match Meters</b>.",
                "Mode <b>Cable</b>: a meter at each end.",
                "Charge something through it and read the mΩ."],
         more="guide.html#dual",
         prompt="Read {guide} (WattBench's user guide). Explain how WattBench's Cable mode measures resistance with two meters, why Match Meters matters, and why it needs 0.2 A or more. Then explain what [180 mΩ] means for a [1 m USB-C] cable charging at [3 A]."),
    dict(cat="two", id="compare-ports", title="Two ports, side by side",
         film=("wattbench-two-meters.mp4", "wattbench-two-meters-poster.jpg"), cap="Two FNB58 meters, one app",
         text="Compare mode shows two meters next to each other: two ports of one charger, two chargers, or two phones charging.",
         steps=["Two meters, mode <b>Compare</b>.",
                "One meter on each port.",
                "Record both and compare the sessions."],
         more="guide.html#dual",
         prompt="Read {guide} (WattBench's user guide). I want to know whether the two ports of my [2-port charger] share power when both are in use. Give me a test plan in WattBench's Compare mode and what results would show sharing."),

    dict(cat="record", id="overnight", title="Record overnight, stop by itself",
         shot="14-02-chart-all.jpg", cap="Volts, amps and watts on one time axis (demo readings)",
         text="A recording runs with the phone locked. Stop automatically ends it when the current stays low, after a time, or at an energy target, and a dropped meter shows as an honest gap.",
         steps=["<b>Record</b> → name it → <b>Stop automatically</b>.",
                "Current below 0.1 A for 5 minutes, for a charge.",
                "Lock the phone and go to bed."],
         more="guide.html#record",
         prompt="Read {guide} (WattBench's user guide). Suggest Stop automatically settings for [charging my phone overnight], [draining a power bank] and [charging exactly 10 Wh into a battery], and explain what a gap marker means in the morning."),
    dict(cat="record", id="markers", title="Mark the moment you swap a cable",
         shot="guide/insights-lines-markers.jpg", cap="D+ and D− with a charger marker",
         text="Markers split a recording into parts: tap to mark, hold for Plugged in, Cable swapped or Load changed. WattBench adds its own when the charger changes mode.",
         steps=["While recording, tap the marker button.",
                "Hold it for a named marker.",
                "In the session, Range → <b>Save as Marker Pair</b>."],
         more="guide.html#sessions",
         prompt="Read {guide} (WattBench's user guide). I'll test [3] cables in one recording, swapping them every [2 minutes]. Tell me how to use markers so I can read each cable's energy and average power from the session afterwards."),
    dict(cat="record", id="pdf", title="A PDF report for a forum post or a return",
         art="WattBench Session Report.pdf", cap="Share → PDF Report",
         text="The PDF holds the tiles, highlights, charts and the test result. Settings › Export adds the meter's temperature, the Insights charts or landscape pages. It shows the meter's name, which usually ends in its serial number.",
         steps=["Open the session → <b>Share</b> → <b>PDF Report</b>.",
                "Check Settings › Export first.",
                "Attach it to the post or the claim."],
         more="guide.html#compare",
         prompt="Read {docs} (WattBench's docs). Help me write a short, polite [return request / forum post] about a [power bank] that delivered [X % of its rating], using my WattBench PDF as evidence. Keep it under 120 words and say what I measured and how."),
    dict(cat="record", id="share-recording", title="Send a whole recording to a friend",
         art="Power bank test.wattbench", cap="Share → WattBench Recording",
         text="A <code>.wattbench</code> file is the whole session: every sample, markers, notes and the test. It leaves out the meters' Bluetooth IDs and keeps their names. Your friend needs WattBench to open it.",
         steps=["Open the session → <b>Share</b> → <b>WattBench Recording</b>.",
                "AirDrop, Mail, Messages or Files.",
                "They tap it: it opens as a session."],
         more="guide.html#files",
         prompt="Read {guide} (WattBench's user guide). What does a .wattbench file contain, what does it leave out, and how is it different from the CSV and the PDF? Which should I send to [a friend with WattBench] and which to [someone without it]?"),
    dict(cat="record", id="big-screen", title="An iPad or Mac as the bench display",
         shot="guide/ipad-live.jpg", cap="Live on an iPad, two columns (demo readings)",
         text="The same purchase runs on iPad and on a Mac with Apple silicon: Live in two columns, Sessions as a list beside the report, and the Mac stays awake while recording.",
         steps=["Install WattBench on the iPad or Mac.",
                "Connect the meter there.",
                "Leave it open on the bench."],
         more="guide.html#ipad",
         prompt="Read {guide} (WattBench's user guide). What's different about WattBench on an iPad and on a Mac compared with the iPhone (layout, Lock Screen pieces, keeping awake)? Set up my [Mac] as a bench display for a [2-hour] test."),

    dict(cat="ai", id="copy-summary", title="Paste a summary into any chat",
         shot="guide/more-menu.jpg", cap="The … menu: Copy Summary",
         text="<b>Copy Summary</b> copies one line: the name, energy, duration and peak power, plus the mode's headline for two meters. Paste a few into a chat and ask.",
         steps=["Open a session → <b>…</b> → <b>Copy Summary</b>.",
                "Or touch and hold a session in the list.",
                "Paste into your AI with a question."],
         more="guide.html#ai",
         prompt="Read {guide} (WattBench's user guide). Here are summaries of my last recordings: [paste Copy Summary lines]. What do they tell you, what's missing for a fair comparison, and what should I measure next?"),
    dict(cat="ai", id="csv-analysis", title="Hand every sample to an AI",
         art="timestamp,voltage_v,current_a,power_w,elapsed_s,…", cap="Share → Spreadsheet (CSV)",
         text="The CSV has every reading with its time, and the markers. An AI assistant that reads files can chart it, find the moment charging slowed, and total the energy. A .wattbench file won't work: use the CSV.",
         steps=["Open the session → <b>Share</b> → <b>Spreadsheet (CSV)</b>.",
                "Attach the file to a chat.",
                "Ask, and ask it to show its working."],
         more="guide.html#ai",
         prompt="I've attached a CSV exported from WattBench ([what I measured]). Read {guide} for what the columns mean. Then describe power over time, find when charging slowed, total the energy in Wh, and point out anything unusual. Say which numbers you calculated and how."),
    dict(cat="ai", id="two-csvs", title="Two recordings, one verdict",
         art="before.csv  vs  after.csv", cap="Sessions → Edit → select → Share",
         text="Share two recordings' CSVs at once from the Sessions list and ask an AI what changed: a new cable, a new charger, a battery a year older.",
         steps=["Sessions → <b>Edit</b>; select two.",
                "<b>Share</b> the CSVs.",
                "Attach both to one chat."],
         more="guide.html#ai",
         prompt="I've attached two WattBench CSVs: [A: old cable] and [B: new cable], same phone and charger. Read {guide} for the columns. Compare charge time, peak and average power, and energy, and tell me if the difference is bigger than the noise."),
    dict(cat="ai", id="plan-bench", title="Plan a bench afternoon",
         art="11 recipes → 1 plan", cap="The test recipes, read by your AI",
         text="The test recipes list what each test needs and how to read it. Give them to an AI with what's on your desk and let it plan the order.",
         steps=["Copy the recipes page with <b>Copy for AI</b>.",
                "List your chargers, cables, power banks and load.",
                "Ask for a plan."],
         more="recipes.html",
         prompt="Read {recipes} (WattBench's test recipes). On my desk: [chargers, cables, power banks, a USB load or not, one or two FNB58 meters]. Plan a [1-hour] bench session using these recipes, in the order that needs the fewest re-plugs, with what to write down after each."),
]


def fill(text: str) -> str:
    return text.format(**FILL)


def prompt_html(text: str) -> str:
    t = html.escape(fill(text), quote=False)
    return re.sub(r"\[([^\]]+)\]", r"<mark>[\1]</mark>", t)


def media(i: dict) -> str:
    if i.get("film"):
        mp4, poster = i["film"]
        return ('<div class="idea-media"><video controls playsinline preload="none" '
                f'poster="assets/{poster}" aria-label="{html.escape(i["cap"])}">'
                f'<source src="assets/{mp4}" type="video/mp4"></video></div>')
    if i.get("shot"):
        return (f'<div class="idea-media"><img src="assets/{i["shot"]}" alt="{html.escape(i["cap"])}" '
                'loading="lazy" decoding="async"></div>')
    return f'<div class="idea-media soon" aria-hidden="true">{html.escape(i["art"])}</div>'


def card(n: int, i: dict) -> str:
    tag = f' <span class="tag">{i["tag"]}</span>' if i.get("tag") else ""
    steps = "".join(f"<li>{s}</li>" for s in i["steps"])
    # The figure comes after the text so the Markdown copy reads heading first; CSS shows it on top.
    return f'''<article class="idea" id="{i["id"]}" data-cat="{i["cat"]}">
<div class="idea-body">
<h3><span class="n">{n:02d}</span> {i["title"]}{tag}</h3>
<p>{i["text"]}</p>
<ol>{steps}</ol>
<a class="more" href="{i["more"]}">How, step by step →</a>
<div class="prompt"><div class="prompt-h"><span>Prompt for your AI</span><button type="button" class="ai-btn" data-copy-text>Copy</button></div><pre>{prompt_html(i["prompt"])}</pre></div>
</div>
<figure class="idea-fig">{media(i)}<figcaption>{html.escape(i["cap"])}</figcaption></figure>
</article>'''


def page() -> str:
    shell = (SITE / "recipes.html").read_text()
    head = shell[:shell.index("<section")]
    foot = shell[shell.index("<footer>"):]
    title = "Things you can do with WattBench"
    desc = ("Ideas for WattBench and the FNIRSI FNB58, each with a screen and a ready prompt to paste into an AI "
            "assistant with the app's docs: power banks, chargers, cables, two meters, Siri, reports and your data.")
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', head)
    n = 0
    body = []
    for key, name, sub in CATS:
        cards = []
        for i in [i for i in IDEAS if i["cat"] == key]:
            n += 1
            cards.append(card(n, i))
        body.append(f'<section class="ideas-cat" data-cat="{key}">\n<h2>{name}</h2>\n<p>{sub}</p>\n'
                    f'<div class="idea-grid">\n' + "\n".join(cards) + "\n</div>\n</section>")
    chips = f'<button type="button" data-filter="all" aria-pressed="true">All {len(IDEAS)}</button>' + "".join(
        f'<button type="button" data-filter="{k}" aria-pressed="false">{name}</button>' for k, name, _ in CATS)
    main = f'''<section class="guide" style="border-top:0">
<h2>Things you can do with WattBench</h2>
<p class="note"><strong>{NOTICE}</strong></p>
<p class="meta">{len(IDEAS)} ideas for WattBench and your FNB58. Each has a screen from the app, the steps, and a prompt to paste into an AI assistant with these docs, so it can coach you through it or read your results.</p>
<!-- ai-share --><!-- /ai-share -->

<h2 id="ai" style="margin-top:22px">Four ways to use AI with WattBench</h2>
<div class="ways">
<div class="way"><i>01</i><b class="t">Copy for AI</b>Each page of this site has a <b>Copy for AI</b> button. It copies the page as plain text; paste it into any assistant and ask.</div>
<div class="way"><i>02</i><b class="t">All the docs, one file</b>Give an assistant <a href="llms-full.txt">llms-full.txt</a>: the guide, the recipes and support in one file. Tools that look for <a href="llms.txt">llms.txt</a> find the index there.</div>
<div class="way"><i>03</i><b class="t">Your own numbers</b><b>Copy Summary</b>, the CSV or the PDF report carry a recording into a chat. See <a href="guide.html#ai">Use your data with an AI</a>.</div>
<div class="way"><i>04</i><b class="t">Siri and Shortcuts</b>WattBench has Siri phrases and Shortcuts actions: the current reading, start recording, show live. No AI inside the app, and no network access.</div>
</div>
<p class="tip">These pages send nothing about you. <b>Copy for AI</b> puts text on your clipboard; <b>Open in Claude</b> opens a new chat with the page's address in the prompt. A recording leaves your device only when you share it.</p>

<nav class="idea-filter" aria-label="Show ideas">{chips}</nav>
{chr(10).join(body)}
</section>
'''
    return head + main + foot


if __name__ == "__main__":
    raise SystemExit('MOVED 2026-12-24: the WattBench pages now live in the thewattbench-site repo (thewattbench.com) and the Wildcat Mesh pages in wildcatmesh-site (wildcatmesh.com). The .html files here only forward to the new addresses, and this script would overwrite them. Change the new repos instead.')
    out = page()
    (SITE / "ideas.html").write_text(out)
    print(f"wrote wattbench/ideas.html: {len(IDEAS)} ideas, {len(out):,} bytes")
