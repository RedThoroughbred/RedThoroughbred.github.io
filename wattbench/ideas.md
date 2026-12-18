# Things you can do with WattBench

Source: https://redthoroughbred.github.io/wattbench/ideas.html · Updated 2026-12-18 · WattBench

> Plain-text copy of a WattBench web page, made for pasting into an AI assistant. Pictures are linked by URL; the words are the same as the web page. DO NOT PURCHASE THE APP IF YOU DO NOT ALREADY HAVE THE FNB58 DEVICE.

## Things you can do with WattBench

**DO NOT PURCHASE THE APP IF YOU DO NOT ALREADY HAVE THE FNB58 DEVICE.**

25 ideas for WattBench and your FNB58. Each has a screen from the app, the steps, and a prompt to paste into an AI assistant with these docs, so it can coach you through it or read your results.

## Four ways to use AI with WattBench

*01* **Copy for AI**Each page of this site has a **Copy for AI** button. It copies the page as plain text; paste it into any assistant and ask.

*02* **All the docs, one file**Give an assistant [llms-full.txt](https://redthoroughbred.github.io/wattbench/llms-full.txt): the guide, the recipes and support in one file. Tools that look for [llms.txt](https://redthoroughbred.github.io/wattbench/llms.txt) find the index there.

*03* **Your own numbers** **Copy Summary**, the CSV or the PDF report carry a recording into a chat. See [Use your data with an AI](https://redthoroughbred.github.io/wattbench/guide.html#ai).

*04* **Siri and Shortcuts**WattBench has Siri phrases and Shortcuts actions: the current reading, start recording, show live. No AI inside the app, and no network access.

These pages send nothing about you. **Copy for AI** puts text on your clipboard; **Open in Claude** opens a new chat with the page's address in the prompt. A recording leaves your device only when you share it.

## Guided tests

the four tests, each ending in a report

### 01 Is my power bank really what the label says?

Power Bank Capacity drains the bank through a USB load and compares what came out with the label. 60–75 % of the label is normal for a healthy bank: turning the cell's voltage into USB's loses energy.

1.  Tests → **Power Bank Capacity**; enter the rated mAh.
2.  Connect power bank → FNB58 → load, tap **Start**, then switch the load on.
3.  It stops by itself 30 s after the bank shuts off.

[How, step by step →](https://redthoroughbred.github.io/wattbench/recipes.html#bank)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/llms-full.txt (WattBench's docs). My power bank's label says \[20,000 mAh\]. WattBench measured \[the Wh and the cell-equivalent mAh from the report\] at \[1 A\]. Explain in plain words whether that's normal, what cell-equivalent means, and what else could explain a low result.

![A test stopped early: the report says its figures are a lower bound](https://redthoroughbred.github.io/wattbench/assets/guide/powerbank-report.jpg)

A test stopped early: the report says its figures are a lower bound

### 02 How fast does my phone really charge?

Device Charge splits a charge into Fast, Tapering and Trickle, and estimates what went into the battery.

1.  Tests → **Device Charge**.
2.  Connect charger → FNB58 → cable → phone.
3.  It stops when the current stays under 100 mA for 2 minutes.

[How, step by step →](https://redthoroughbred.github.io/wattbench/recipes.html#phone)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/llms-full.txt (WattBench's docs). Here's my Device Charge result: \[paste the Copy Summary, or the phase times and peak power\]. Explain the fast, tapering and trickle phases, whether my charger or cable is the bottleneck, and what to try next.

![Ten minutes of voltage, with the charger's marker](https://redthoroughbred.github.io/wattbench/assets/guide/fullscreen-10min.jpg)

Ten minutes of voltage, with the charger's marker

### 03 Rank every cable in the drawer

Cable & Charger Check steps the load, fits a line through the readings and grades the resistance: Excellent up to 150 mΩ, Good up to 300, Fair up to 500, Poor above.

1.  Tests → **Cable & Charger Check**; name the cable.
2.  Connect charger → cable → FNB58 → load and follow the current steps.
3.  Sessions → **Edit** → select the checks → **Compare**.

[How, step by step →](https://redthoroughbred.github.io/wattbench/recipes.html#cables)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/recipes.md (WattBench's test recipes). I'm about to test \[8\] USB cables with Cable & Charger Check. Make me a checklist: how to name each one, the order to test them in, and how to read the grades. Then tell me which result would make you throw a cable out.

![The four guided tests](https://redthoroughbred.github.io/wattbench/assets/14-07-tests.jpg)

The four guided tests

### 04 Charge-only or data cable? A minute to know

Charge-only cables leave out the two data wires. WattBench reads the charger's D+ and D− signature straight from the charger, then through the cable: if it comes through, the cable has data wires.

1.  Tests → **Data Cable Check**; name the cable, **Start**.
2.  Plug the FNB58 straight into the charger.
3.  Then plug it in through the cable.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#datacheck)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). The Data Cable Check said \[its result\] for my cable. Explain how the check works, when it can't tell (a charger with no signature), and whether I can trust that cable for \[a phone backup to a computer\].

D+ / D− at the charger … and through the cable?

Data Cable Check: no load needed

## Chargers and cables

what a charger announces, and where the power goes

### 05 What is my charger announcing?

Chargers use D+ and D− to say what they can do. WattBench names the patterns it knows (Standard USB, BC 1.2, Apple, Samsung, Quick Charge, USB PD) and shows no badge rather than guess.

1.  Plug the FNB58 into the charger.
2.  Read the **USB DATA LINES** card on the Live tab.
3.  Compare chargers by their badge and D+ / D− volts.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#lines)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). My charger shows \[the badge, and the D+ and D− voltages\] on the USB DATA LINES card. Explain what it is announcing, what a phone may draw because of it, and what WattBench can't see (for example PD messages, which travel on a wire the meter doesn't report).

![USB DATA LINES: this charger says Apple 2.4 A](https://redthoroughbred.github.io/wattbench/assets/guide/lines-card.jpg)

USB DATA LINES: this charger says Apple 2.4 A

### 06 Which charger is the best one?

Run the same check on each charger with the same cable. Insights' Voltage vs current estimates the source resistance once the current has varied by at least 300 mA.

1.  Cable & Charger Check on each charger, same cable.
2.  Open each session's **Insights**.
3.  Compare them side by side.

[How, step by step →](https://redthoroughbred.github.io/wattbench/recipes.html#chargers)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/llms-full.txt (WattBench's docs). I ran Cable & Charger Check on \[3\] chargers with the same cable. Results: \[paste each Copy Summary, or resistance and peak power\]. Rank them, explain source resistance in plain words, and say which I should keep by the bed.

![Insights: power distribution, and Voltage vs current saying No fit when the current barely changed](https://redthoroughbred.github.io/wattbench/assets/guide/insights-histogram.jpg)

Insights: power distribution, and Voltage vs current saying No fit when the current barely changed

### 07 Find where a power bank switches itself off

Many power banks turn off when the draw is too small, which is why tiny gadgets stop charging. Step the load down while recording and watch where the current falls to zero.

1.  Start a recording with the load at 0.2 A.
2.  Step it down (0.1 A, 0.05 A…) and add a marker at each step.
3.  Open the session's current chart: the drop is the cut-off.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#record)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/llms-full.txt (WattBench's docs). Help me find the current below which my power bank switches off, using WattBench and \[a USB load with a dial\]. Give me a step plan with markers, and how to read the answer from the session's chart.

![The current chart, full screen](https://redthoroughbred.github.io/wattbench/assets/guide/fullscreen-current.jpg)

The current chart, full screen

### 08 Hunt for idle drain

Earbud cases, watch chargers and smart plugs sit plugged in all year. A plain cable should draw about 0 mA; a few mA from a charging case is normal standby.

1.  Plug each thing in through the FNB58.
2.  Read the current on the Live tab (in mA) and the power in mW.
3.  Note anything with a steady draw and no reason for it.

[How, step by step →](https://redthoroughbred.github.io/wattbench/recipes.html#idle)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/recipes.md (WattBench's test recipes). I measured these idle draws: \[list: device, mA, mW\]. Work out what each costs per year at \[my electricity price per kWh\], and which are worth unplugging.

0.000 A … or 3 mA?

Live switches to mA by itself

## Watch it without looking

Lock Screen, Siri, Shortcuts and alerts

### 09 Watts on the Lock Screen

While a recording runs, the Lock Screen and Dynamic Island show live watts, volts, amps, energy and the timer. An Apple Watch shows them in its Smart Stack (iOS 18 and watchOS 11). The Island, StandBy and the Watch are iPhone only.

1.  Start a recording (or the title menu → **Show Live Readings on Lock Screen**).
2.  Lock the phone.
3.  Glance at it, or at your watch.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#lock)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). I want to watch a \[3-hour\] charge without unlocking my iPhone. Explain which WattBench readouts I get on the Lock Screen, Dynamic Island, StandBy and my Apple Watch, what each needs, and how to set it up.

Lock Screen · Dynamic Island · StandBy · Smart Stack

Live readings while you record (iPhone)

### 10 Ask Siri what it's drawing

Siri reads out the volts, amps and watts when a meter is connected. Other phrases start a recording or open the live readings.

1.  Connect the meter.
2.  Say “What is WattBench reading?”.
3.  Or “Start a WattBench recording”.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#lock)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). List the Siri phrases WattBench understands, what each one does, and when the current-reading answer won't work.

“What is WattBench reading?”

Siri answers without opening the app

### 11 A Shortcut that writes the reading down Try it

In the Shortcuts app, WattBench's **Current Reading** action gives the reading as text, so a Shortcut can add it to a note with the time. It needs a connected meter and a fresh reading.

1.  Shortcuts → **+** → add WattBench's **Current Reading**.
2.  Add **Append to Note** with the date and the result.
3.  Run it from a widget or by voice.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#lock)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). Help me build an iPhone Shortcut that runs WattBench's Current Reading action and appends the result, with the date and time, to a note called \[Bench log\]. Step by step in the Shortcuts app.

Current Reading → Append to Note

WattBench's actions in the Shortcuts app

### 12 Get warned when a connection gets hot

Alert rules check every reading. Over-temperature (45 °C by default) uses the meter's own temperature, a good sign of a hot connection, not the phone's.

1.  Gear → **Alert Rules** → **Add preset** → **Heat & fast-charge watch**.
2.  Record a charge.
3.  A banner, a notification and a marker tell you when.

[How, step by step →](https://redthoroughbred.github.io/wattbench/recipes.html#heat)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/llms-full.txt (WattBench's docs). Suggest alert rules for \[charging an e-bike light overnight from a power bank\]: which presets and limits, and what I should do when each one fires.

![Alert presets, including Heat & fast-charge watch](https://redthoroughbred.github.io/wattbench/assets/guide/alert-presets.jpg)

Alert presets, including Heat & fast-charge watch

### 13 Catch fast charging dropping out

“Fast charge lost” fires when the charger leaves fast mode for 3 seconds, and puts a marker on the recording where it happened.

1.  Add the **Heat & fast-charge watch** preset.
2.  Record a charge with your usual cable.
3.  Read the markers in the session.

[How, step by step →](https://redthoroughbred.github.io/wattbench/recipes.html#fast)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/llms-full.txt (WattBench's docs). My phone's fast charging dropped out \[3 times\] in a recording (Fast charge lost markers at \[times\]). List the likely causes, from cable to heat to the phone itself, and a test in WattBench for each.

![Rules: Over-temperature and Fast charge lost](https://redthoroughbred.github.io/wattbench/assets/guide/alert-rules.jpg)

Rules: Over-temperature and Fast charge lost

## Two meters

before and after, side by side (needs a second FNB58)

### 14 How much does an adapter waste?

One meter before the adapter, one after. WattBench shows the efficiency and the watts lost as heat. Match Meters first; over 100 % means In and Out are swapped.

1.  Settings → **Use two meters**; connect both.
2.  **Match Meters**, then mode **Efficiency**.
3.  Record **Both**.

[How, step by step →](https://redthoroughbred.github.io/wattbench/recipes.html#efficiency)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/llms-full.txt (WattBench's docs). My \[USB-C hub\] measured \[efficiency %\] and \[loss W\] at \[output W\]. Is that normal, how much is it per year if it runs \[8\] hours a day, and how could I get a fairer number?

![Two meters in Efficiency mode (demo readings)](https://redthoroughbred.github.io/wattbench/assets/14-03-two-meters.jpg)

Two meters in Efficiency mode (demo readings)

### 15 A cable's resistance, no load dial needed

With a meter at each end of a cable, Cable mode reads the voltage it drops and its resistance from whatever current flows (0.2 A or more).

1.  Two meters, **Match Meters**.
2.  Mode **Cable**: a meter at each end.
3.  Charge something through it and read the mΩ.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#dual)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). Explain how WattBench's Cable mode measures resistance with two meters, why Match Meters matters, and why it needs 0.2 A or more. Then explain what \[180 mΩ\] means for a \[1 m USB-C\] cable charging at \[3 A\].

Match Meters, then a cable's resistance

### 16 Two ports, side by side

Compare mode shows two meters next to each other: two ports of one charger, two chargers, or two phones charging.

1.  Two meters, mode **Compare**.
2.  One meter on each port.
3.  Record both and compare the sessions.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#dual)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). I want to know whether the two ports of my \[2-port charger\] share power when both are in use. Give me a test plan in WattBench's Compare mode and what results would show sharing.

Two FNB58 meters, one app

## Recordings and reports

long runs, markers, PDFs and files

### 17 Record overnight, stop by itself

A recording runs with the phone locked. Stop automatically ends it when the current stays low, after a time, or at an energy target, and a dropped meter shows as an honest gap.

1.  **Record** → name it → **Stop automatically**.
2.  Current below 0.1 A for 5 minutes, for a charge.
3.  Lock the phone and go to bed.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#record)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). Suggest Stop automatically settings for \[charging my phone overnight\], \[draining a power bank\] and \[charging exactly 10 Wh into a battery\], and explain what a gap marker means in the morning.

![Volts, amps and watts on one time axis (demo readings)](https://redthoroughbred.github.io/wattbench/assets/14-02-chart-all.jpg)

Volts, amps and watts on one time axis (demo readings)

### 18 Mark the moment you swap a cable

Markers split a recording into parts: tap to mark, hold for Plugged in, Cable swapped or Load changed. WattBench adds its own when the charger changes mode.

1.  While recording, tap the marker button.
2.  Hold it for a named marker.
3.  In the session, Range → **Save as Marker Pair**.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#sessions)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). I'll test \[3\] cables in one recording, swapping them every \[2 minutes\]. Tell me how to use markers so I can read each cable's energy and average power from the session afterwards.

![D+ and D− with a charger marker](https://redthoroughbred.github.io/wattbench/assets/guide/insights-lines-markers.jpg)

D+ and D− with a charger marker

### 19 A PDF report for a forum post or a return

The PDF holds the tiles, highlights, charts and the test result. Settings › Export adds the meter's temperature, the Insights charts or landscape pages. It shows the meter's name, which usually ends in its serial number.

1.  Open the session → **Share** → **PDF Report**.
2.  Check Settings › Export first.
3.  Attach it to the post or the claim.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#compare)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/llms-full.txt (WattBench's docs). Help me write a short, polite \[return request / forum post\] about a \[power bank\] that delivered \[X % of its rating\], using my WattBench PDF as evidence. Keep it under 120 words and say what I measured and how.

WattBench Session Report.pdf

Share → PDF Report

### 20 Send a whole recording to a friend

A `.wattbench` file is the whole session: every sample, markers, notes and the test. It leaves out the meters' Bluetooth IDs and keeps their names. Your friend needs WattBench to open it.

1.  Open the session → **Share** → **WattBench Recording**.
2.  AirDrop, Mail, Messages or Files.
3.  They tap it: it opens as a session.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#files)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). What does a .wattbench file contain, what does it leave out, and how is it different from the CSV and the PDF? Which should I send to \[a friend with WattBench\] and which to \[someone without it\]?

Power bank test.wattbench

Share → WattBench Recording

### 21 An iPad or Mac as the bench display

The same purchase runs on iPad and on a Mac with Apple silicon: Live in two columns, Sessions as a list beside the report, and the Mac stays awake while recording.

1.  Install WattBench on the iPad or Mac.
2.  Connect the meter there.
3.  Leave it open on the bench.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#ipad)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). What's different about WattBench on an iPad and on a Mac compared with the iPhone (layout, Lock Screen pieces, keeping awake)? Set up my \[Mac\] as a bench display for a \[2-hour\] test.

![Live on an iPad, two columns (demo readings)](https://redthoroughbred.github.io/wattbench/assets/guide/ipad-live.jpg)

Live on an iPad, two columns (demo readings)

## Your data, your AI

WattBench has no AI inside; these hand your numbers to one you choose

### 22 Paste a summary into any chat

**Copy Summary** copies one line: the name, energy, duration and peak power, plus the mode's headline for two meters. Paste a few into a chat and ask.

1.  Open a session → **…** → **Copy Summary**.
2.  Or touch and hold a session in the list.
3.  Paste into your AI with a question.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#ai)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/guide.md (WattBench's user guide). Here are summaries of my last recordings: \[paste Copy Summary lines\]. What do they tell you, what's missing for a fair comparison, and what should I measure next?

![The … menu: Copy Summary](https://redthoroughbred.github.io/wattbench/assets/guide/more-menu.jpg)

The … menu: Copy Summary

### 23 Hand every sample to an AI

The CSV has every reading with its time, and the markers. An AI assistant that reads files can chart it, find the moment charging slowed, and total the energy. A .wattbench file won't work: use the CSV.

1.  Open the session → **Share** → **Spreadsheet (CSV)**.
2.  Attach the file to a chat.
3.  Ask, and ask it to show its working.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#ai)

Prompt for your AI

I've attached a CSV exported from WattBench (\[what I measured\]). Read https://redthoroughbred.github.io/wattbench/guide.md for what the columns mean. Then describe power over time, find when charging slowed, total the energy in Wh, and point out anything unusual. Say which numbers you calculated and how.

timestamp,voltage_v,current_a,power_w,elapsed_s,…

Share → Spreadsheet (CSV)

### 24 Two recordings, one verdict

Share two recordings' CSVs at once from the Sessions list and ask an AI what changed: a new cable, a new charger, a battery a year older.

1.  Sessions → **Edit**; select two.
2.  **Share** the CSVs.
3.  Attach both to one chat.

[How, step by step →](https://redthoroughbred.github.io/wattbench/guide.html#ai)

Prompt for your AI

I've attached two WattBench CSVs: \[A: old cable\] and \[B: new cable\], same phone and charger. Read https://redthoroughbred.github.io/wattbench/guide.md for the columns. Compare charge time, peak and average power, and energy, and tell me if the difference is bigger than the noise.

before.csv vs after.csv

Sessions → Edit → select → Share

### 25 Plan a bench afternoon

The test recipes list what each test needs and how to read it. Give them to an AI with what's on your desk and let it plan the order.

1.  Copy the recipes page with **Copy for AI**.
2.  List your chargers, cables, power banks and load.
3.  Ask for a plan.

[How, step by step →](https://redthoroughbred.github.io/wattbench/recipes.html)

Prompt for your AI

Read https://redthoroughbred.github.io/wattbench/recipes.md (WattBench's test recipes). On my desk: \[chargers, cables, power banks, a USB load or not, one or two FNB58 meters\]. Plan a \[1-hour\] bench session using these recipes, in the order that needs the fewest re-plugs, with what to write down after each.

11 recipes → 1 plan

The test recipes, read by your AI
