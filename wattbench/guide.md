# WattBench user guide

Source: https://redthoroughbred.github.io/wattbench/guide.html · Updated 2026-12-18 · WattBench

> Plain-text copy of a WattBench web page, made for pasting into an AI assistant. Pictures are linked by URL; the words are the same as the web page. DO NOT PURCHASE THE APP IF YOU DO NOT ALREADY HAVE THE FNB58 DEVICE.

## WattBench user guide

Looking for step-by-step experiments? See the [test recipes](https://redthoroughbred.github.io/wattbench/recipes.html). For WattBench 2.0 on iPhone, iPad and Mac with Apple silicon (iOS 17 or later). Button and screen names are quoted exactly as they appear in the app.

## iPad and Mac

WattBench 2.0 runs on iPad as well as iPhone. One purchase covers iPhone, iPad and Mac, and it is a free update if you already own it. The app turns to every orientation.

- **Live:** in a wide window, the readings and the chart sit in two columns. In a tall or narrow window, such as portrait or a narrow Split View, Live is one column, as on iPhone.
- **Sessions:** in a wide window, the list is on the left and the open session is on the right. It says **No Session Selected** until you pick one. In a narrow window it folds back into one column.

![WattBench on an iPad in landscape: the readings in the left column and the live chart filling the right one](https://redthoroughbred.github.io/wattbench/assets/guide/ipad-live.jpg) ![WattBench on an iPad: the Sessions list on the left and the open session, with its tiles, highlights and chart, on the right](https://redthoroughbred.github.io/wattbench/assets/guide/ipad-sessions.jpg)

### On a Mac

On a Mac with Apple silicon, WattBench runs as the iPad app, from the same App Store page, on macOS 14 Sonoma or later. The wide layout above is what you get in a wide window. The meter connects over the Mac's Bluetooth: turn Bluetooth on in the meter's menu, then tap **Connect** as on iPhone. macOS asks to let WattBench use Bluetooth the first time; allow it. While a recording runs, the Mac stays awake (the screen can still sleep). Share, Save and AirDrop work from the same Share menu.

## Understanding the numbers

The FNB58 sits between a power source (a charger, a power bank) and whatever it powers (a phone, a USB load). Everything WattBench shows comes from that one spot in the cable.

| Reading | What it is | What to look for |
|----|----|----|
| **Voltage (V)** | The electrical "pressure" on the USB line. | About 5 V normally. 9, 12, 15 or 20 V means fast charging is active. A voltage that sags a lot under load points to a weak charger or cable. |
| **Current (A, mA)** | How much is flowing right now. WattBench shows mA below about 1 A. | A phone charging fast draws 1.5–3 A; near-empty power draws under 0.1 A (charged, or not charging). |
| **Power (W, mW)** | Voltage × current: how hard the source is working. | The best single number for "how fast is this charging". |
| **Energy (Wh, mWh)** | Power added up over time — the actual amount delivered. | The fairest way to compare batteries and chargers. |
| **Capacity (mAh)** | Current added up over time, measured at the USB voltage. | See the note below before comparing it with a battery label. |

**Why a "10,000 mAh" power bank gives you about 6,000 mAh.** Battery labels quote mAh at the cell's own voltage, about 3.7 V. USB runs at 5 V or more, so the same energy is fewer mAh at the USB port, and the bank's voltage converter loses some energy as heat. WattBench's power bank test shows both numbers: mAh at the USB bus, and the *cell-equivalent* mAh (energy ÷ 3.7 V), which is the one to compare with the label. A healthy bank typically reaches 60–75 % of its rating at the USB bus.

## Connecting

1.  On the FNB58, turn Bluetooth on in its settings menu and keep it within a few metres.
2.  Tap **Connect** on the Live tab, or tap the status pill in the top-left corner. Meters named FNB58 appear under **Nearby**; tap yours. If only one is found, WattBench connects to it by itself.
3.  From then on WattBench reconnects to that meter every time you open the app (**Auto-connect on launch** in Settings).

![Connected: the pill shows your meter](https://redthoroughbred.github.io/wattbench/assets/guide/live.jpg)

Connected: the pill shows your meter

The **status pill** tells you where things stand: *Not connected*, *Scanning*, *Connecting*, the meter's name in green when data flows, *No data* when nothing has arrived for two seconds, *Reconnecting* with a timer after a drop, *Unreachable* after two minutes, and *Demo* for simulated readings.

While connecting, a **Cancel** button stops the attempt; after 25 seconds without an answer WattBench gives up and says so. The Connect sheet also shows your meter's **Firmware**, **Serial number** and **Data group**.

## The Live tab

- **Large readout:** one metric (Power by default). **Tap** either tile below to make it the large one.
- **Tiles:** voltage shows its lowest–highest range since connecting; current and power show their **PEAK** and when it happened. Long-press for **Reset Peaks** and **Copy Value**.
- **USB DATA LINES** — see the next section.
- **TRIP:** energy, capacity and active time since you last tapped **Reset**, with peak and average power. It keeps counting across reconnects and app launches, with no recording needed. A pause icon means no data for five seconds.
- **Chart:** pick **V**, **A**, **W** or **All** and a window of 10 s to 2 min. **All** shows voltage, current and power as three stacked charts on one time axis, each with its own scale and unit. Touch and hold to read a value (with All, one cursor runs across all three); drag back through the last two minutes and tap **Live** to return. Gray bands are dropouts; the dashed line is the peak. A steady supply stays flat: a chart's height never spans less than 2 % of the value, so millivolt ripple on a 5 V line isn't blown up to fill the chart.
- **Full-screen chart:** tap the chart. It shows up to the last 60 minutes, in portrait or landscape; pinch to zoom. With **All**, tap a metric chip to hide its row; the other rows share the space.

![Current, last 88 s](https://redthoroughbred.github.io/wattbench/assets/guide/fullscreen-current.jpg)

Current, last 88 s

![10 minutes with a charger marker](https://redthoroughbred.github.io/wattbench/assets/guide/fullscreen-10min.jpg)

10 minutes with a charger marker

## USB data lines

Besides power, the FNB58 reports the voltage on the two USB data wires, **D+** and **D−**, and its own **temperature**. The card appears on the Live tab as soon as your meter sends them.

![USB data lines card: D+, D−, temperature and the Apple 2.4 A badge](https://redthoroughbred.github.io/wattbench/assets/guide/lines-card.jpg)

Chargers use D+ and D− to announce what they can do. WattBench recognises the well-known patterns and shows a badge; when the pattern isn't a known one it shows no badge rather than guessing.

| Badge | Meaning | Typical D+ / D− |
|----|----|----|
| Standard USB | No fast-charge signalling (computer port or basic charger). | about 0 V / 0 V |
| USB charger (BC 1.2) | A standard "dedicated charging port" up to 1.5 A. | equal, about 0.6 V |
| Apple 0.5 A / 1 A / 2.1 A / 2.4 A | Apple's charger identification. | 2.0–2.7 V combinations |
| Samsung 2 A | Samsung's charger identification. | about 1.2 V / 1.2 V |
| Quick Charge 9 V / 12 V / 20 V | Qualcomm Quick Charge 2.0 raised the voltage. | 3.3 / 0.6 V at 9 V, 0.6 / 0.6 V at 12 V |
| Quick Charge 3.0 | QC 3.0 fine voltage steps. | 0.6 / 3.3 V |
| USB PD 9–20 V | USB Power Delivery negotiated a higher voltage. PD talks over a separate wire the meter doesn't report, so WattBench infers it from the raised voltage with quiet data lines. | about 0 V / 0 V |

**Temp** is the meter's own internal temperature (°F or °C following your iPhone's region), not the phone's or the charger's. It rises with current; use it as a heat indicator for the connection.

## Recording

1.  Tap **Record**, name the recording (a name is suggested), add tags such as **Charger** or **Power bank**, and optionally a rule under **Stop automatically**: current stays below a threshold, after a duration, or at an energy target.
2.  Tap **Start Recording**. Lock the phone if you like: with a real meter the recording continues in the background, and every sample is written to disk as it arrives.
3.  Tap the bookmark to add markers ("Mark 1", or hold for **Plugged in**, **Unplugged**, **Cable swapped**, **Load changed**, **Custom…**).
4.  Tap **Stop**. The session is saved; the toast offers **Undo** for five seconds.

![A charger marker added automatically](https://redthoroughbred.github.io/wattbench/assets/guide/insights-lines-markers.jpg)

A charger marker added automatically

While recording, WattBench also adds **charger markers** by itself (purple): when the charger changes mode ("Charger: Quick Charge 9 V"), when the voltage steps between 5, 9, 12, 15 and 20 V ("Switched to 9 V"), and when it spots a PPS charger adjusting in fine steps. Turn this off with **Mark charger changes automatically** in Settings. D+/D− and temperature are saved with every recording too.

If WattBench is closed mid-recording, the next launch offers **Keep Recording** or **Discard** for the samples written so far.

## Tests

The **Tests** tab runs guided measurements that end in a report. You can also start one from the title menu on the Live tab (tap "WattBench": **Test a Power Bank…**, **Analyze a Charge…**, **Check a Cable or Charger…**, **Check a Cable for Data…**). A USB electronic load such as a DROK — a small board with a current dial, a fan and SET and ON/OFF buttons — makes the power bank test and the Cable & Charger Check precise. The Data Cable Check needs no load.

![The Tests tab](https://redthoroughbred.github.io/wattbench/assets/guide/tests.jpg)

The Tests tab

### Power Bank Capacity

1.  Connect **power bank → FNB58 → load**, with the load switched off. Charge the bank fully first.
2.  Enter the bank's name, its **rated capacity** (the mAh on the label) and cell voltage (3.7 V unless the label says otherwise), the current you'll set on the load, and your load's wattage limit. WattBench warns if volts × amps would exceed it.
3.  Tap **Start**, then switch the load on. Recording starts as soon as current flows.
4.  Leave it. It stops by itself 30 seconds after the bank shuts off (or after the DROK's low-voltage cutoff trips). This can take hours; the phone can be locked.

**Reading the report:** delivered energy (Wh), mAh at the USB bus, **cell-equivalent capacity** and its percentage of the rating, average current, runtime, and how the test ended. If you stop early the report says the figures are a lower bound.

![Running: 1 A on a DROK load](https://redthoroughbred.github.io/wattbench/assets/guide/powerbank-running.jpg)

Running: 1 A on a DROK load

![The report after 10 minutes](https://redthoroughbred.github.io/wattbench/assets/guide/powerbank-report.jpg)

The report after 10 minutes

### Device Charge

1.  Connect **charger → FNB58 → cable → device**. Tap **Start**; recording begins when the device draws current.
2.  Watch the **Charge phase**: *Fast* (at least 80 % of the peak current), *Tapering* (30–80 %, the battery is filling and the charger backs off), *Trickle* (below 30 %, topping off), then *Done*.
3.  It stops once the current stays below 100 mA for 2 minutes, or tap **Stop and Save**.

**Reading the report:** energy delivered, time per phase and when tapering began, peak power, the charger signalling seen, and an estimated battery capacity (energy ÷ 3.85 V × 85 %). It's an estimate: phones don't report their battery size over USB.

![Charge analysis report](https://redthoroughbred.github.io/wattbench/assets/guide/charge-analysis.jpg)

Charge analysis report

### Cable & Charger Check

1.  Connect **charger → cable → FNB58 → load**, load switched off.
2.  For each step, set the current shown on the load's dial. WattBench waits for a steady reading and records it by itself; **Capture Now** and **Skip** are there if needed. Steps stop at your load's wattage limit.
3.  **Done** works any time after two steps. About three minutes in total.

**Reading the result:** as current rises, the voltage at the far end drops. WattBench fits a straight line through the steps; its slope is the **resistance** of the charger and cable together.

| Resistance   | Grade     | What it means at 2 A                                |
|--------------|-----------|-----------------------------------------------------|
| up to 150 mΩ | Excellent | loses under 0.3 V                                   |
| 150–300 mΩ   | Good      | 0.3–0.6 V                                           |
| 300–500 mΩ   | Fair      | 0.6–1.0 V — fine for slow charging                  |
| over 500 mΩ  | Poor      | over 1 V — replace the cable or try another charger |

### Data Cable Check

Finds out in about a minute whether a USB cable can carry data or only charge. Charge-only cables leave out the two data wires, D+ and D−. Some chargers put a small voltage on those wires to announce themselves. WattBench reads that voltage with the meter plugged straight into the charger, then again through the cable. If it comes through, the cable has data wires.

1.  Tests tab → **Data Cable Check**, or the title menu → **Check a Cable for Data…**. Name the cable and tap **Start**.
2.  **Step 1, Charger:** plug the FNB58 straight into the charger, with nothing on the meter's output. WattBench reads the charger's signature (its D+ and D− voltages). If the charger shows no signature, step 1 says it can't be used; try another one.
3.  **Step 2, Cable:** unplug the meter, then connect **charger → cable → FNB58**, still with nothing on its output. The meter turns off while you swap; WattBench reconnects by itself and reads the data wires again.
4.  The result appears. **Test Again** reads the cable again; **Finish** saves the check as a recording.

| Result | What it means |
|----|----|
| Data cable | The charger's signature comes through on the data wires. The cable can carry data. |
| Charge-only | Power gets through, but the data wires read about 0 V. It can charge, but it can't sync or transfer files. |
| One data wire missing or broken | One wire matches the charger and the other reads about 0 V. Data won't work through this cable. |
| Data wires present, signal off | The wires carry a voltage, but well off the charger's. The cable may be poor or damaged, or its data wires crossed or shorted together. |
| No power through this cable | The meter stayed off. Push both ends all the way in and test again. |

**What works.** Chargers: Apple and Samsung chargers and most multi-port USB-A chargers. Cables: USB-A to USB-C and USB-A to micro-USB. A USB-C to USB-C cable needs a USB-C charger that signals; read the charger first through a cable you know carries data. Lightning cables can't be tested, because the meter has no Lightning port. The check covers the USB 2.0 data wires only, not the USB 3 high-speed wires, CC or a USB-C cable's e-marker. With a charger whose D+ and D− read the same, such as Apple 2.4 A or Samsung 2 A, a cable that shorts its data wires together looks the same as a good one.

The result is saved with the recording and shows in its report and PDF.

## Two meters

New in 1.3: WattBench can read two FNB58s at once. Put one before and one after an adapter, a hub or a cable, and WattBench shows what happens in between. It's off until you turn it on.

1.  Gear menu → **Settings** → turn on **Use two meters**.
2.  Connect your first meter as usual. Then open the Connect sheet again (tap the status pill) and tap **Add a Second Meter…**. WattBench looks for another FNB58 while the first keeps streaming; tap it. If only one is found, it connects by itself.
3.  The Live tab now shows both meters. Pick a mode at the top: **Efficiency**, **Cable** or **Compare**.
4.  Run **Match Meters…** from the title menu before you measure (see below).
5.  Tap **Record**. Under **Record**, choose **Both meters** or one meter only.

| Mode | Connect | What you see |
|----|----|----|
| **Efficiency** | charger → meter A → the thing you're testing (an adapter, a hub, a power bank's pass-through) → meter B → device or load | Power in and power out, the efficiency (out ÷ in), the power lost, and the energy in, out and lost since you last reset. |
| **Cable** | charger → meter A → cable → meter B → load | The cable's resistance from the voltage drop between the two meters, with a grade, the drop and the power lost in the cable. It needs at least 0.2 A flowing. |
| **Compare** | one meter on each of two ports or devices | Both side by side: the combined power, each one's share, and A, B and the difference for every reading. |

In Efficiency and Cable, meter A is *In* (before) and meter B is *Out* (after). If you wired them the other way round, use **Swap In and Out** in the title menu; an efficiency above 100 % is the usual sign. **Name Meters…** gives each meter your own name.

### Match Meters

Two meters never read exactly alike. Without matching, their small offset shows up in the result as a resistance or a loss that isn't there. Matching measures it once and takes it out.

1.  Title menu → **Match Meters…**.
2.  Plug meter B straight into meter A, with no cable between them. Keep the charger and the load connected and draw at least 0.2 A.
3.  Tap **Start** and hold steady for about 10 seconds, then tap **Save Match**.
4.  Now put the cable or the device you're testing between the meters.

Until you match them, the panel says "Meters not matched. Results include the meters' own offset."

Two real meters plugged straight together, with a load at 1.5 A: Match Meters, then Cable reads 0 mΩ · 23 s, no sound, the 10-second hold sped up

### One meter, recordings and reports

- **One meter on its own:** tap a meter's card to see it with the full single-meter view. The picker at the top switches between **Meter A**, **Meter B** and **Both** (or the names you gave them).
- **Both meters** records one session with meter B as a second track. Stop rules and alerts watch meter A.
- **One meter only** records an ordinary one-meter session. If you record meter B on its own, stop rules, alerts and the Lock Screen follow meter B while it records.
- A two-meter session's report shows both meters and the mode's result: the efficiency, the cable's resistance, or the combined energy. Its CSV and PDF report include both meters.
- Otherwise the first meter leads: widgets, the Lock Screen live readings, alerts, auto-stop and the Tests tab use meter A.

**No second meter yet?** With **Use two meters** on, tap **Try Two-Meter Demo** in the title menu. A simulated meter B joins the demo meter, so you can try every mode, Match Meters and a two-meter recording. During demo data the Connect sheet offers **Add Demo Meter B** instead of Add a Second Meter….

## Sessions & reports

- The list groups sessions by day with a power sparkline. **Search** by name, device, tag or note; **Sort** by Newest, Longest or Most energy. Swipe for **Rename**, **Share** or **Delete**. In an open session, **Share** is a menu (see [Share menu and CSV](https://redthoroughbred.github.io/wattbench/guide.html#export)).
- A session opens as a report: **ENERGY**, **CAPACITY** and **DURATION** tiles (active time excludes dropouts), the test report when the session came from the Tests tab, and **Highlights** (time-weighted average power, peak, voltage and current ranges, gaps).
- **Chart:** V, A, W or **All** (the three stacked charts) at full resolution, plus **Temp** and **D±**. The span button **Full** shows the whole recording; the others zoom to a shorter stretch. Pinch to zoom, drag to scroll, touch and hold to read. The shaded band around the line shows the lowest and highest value inside each zoomed-out point.
- **Range:** tap it, then drag across the chart to get the selection's duration, energy, capacity and averages; **Save as Marker Pair** keeps it.
- **Markers** list every marker with the energy delivered until the next one. Icons: flag = yours, broken bolt = dropout, stop = auto-stop, bell = alert, purple bolt = charger change.

A real five-minute recording, scrolled from top to bottom · 35 s, no sound

![Sessions](https://redthoroughbred.github.io/wattbench/assets/guide/sessions.jpg)

Sessions

![Session chart](https://redthoroughbred.github.io/wattbench/assets/guide/session-chart.jpg)

Session chart

![Range selection](https://redthoroughbred.github.io/wattbench/assets/guide/range.jpg)

Range selection

## Insights charts

Under the main chart of every session:

- **Power distribution:** how much time was spent at each power level. One tall bar means steady charging; a spread means the load or charger kept changing. The busiest level and the median are marked.
- **Voltage vs current:** every sample as a dot, with a fitted line. The steeper the line, the more voltage the charger and cable lose as current rises; the caption gives that as a resistance. It only appears when the current varied by at least 0.3 A.
- **Cumulative energy:** energy delivered over time. A straight rise is constant power; the curve flattening out is a battery getting full.
- **Temperature** and **D+ / D−** over time, with the charger signalling labelled, for sessions that recorded them.

![Power distribution](https://redthoroughbred.github.io/wattbench/assets/guide/insights-histogram.jpg)

Power distribution

![Voltage vs current: 161 mΩ](https://redthoroughbred.github.io/wattbench/assets/guide/insights-vi.jpg)

Voltage vs current: 161 mΩ

![Cumulative energy and temperature](https://redthoroughbred.github.io/wattbench/assets/guide/insights-energy-temp.jpg)

Cumulative energy and temperature

## Compare & PDF

- **Compare:** in Sessions tap **Edit**, select 2–4 sessions and tap **Compare**, or long-press a session and choose **Compare With…**. Curves are aligned to each session's own start, so "Charger A vs Charger B" lines up even if you recorded them hours apart. Pick V, A, W, energy or temperature. The table below stars the best value in each row: energy, capacity, average and peak power, time to 80 % of the energy, maximum temperature.
- **PDF report:** in a session, tap **…** then **Export PDF Report**. You get a clean printable report with the statistics, charts, markers, notes and test details, ready to share.

![Compare two sessions](https://redthoroughbred.github.io/wattbench/assets/guide/compare.jpg)

Compare two sessions

![Export PDF Report in the … menu](https://redthoroughbred.github.io/wattbench/assets/guide/more-menu.jpg)

Export PDF Report in the … menu

![The PDF report](https://redthoroughbred.github.io/wattbench/assets/guide/pdf.jpg)

The PDF report

## Share menu and CSV

In an open session, **Share** is a menu with three choices: **PDF report**, **Spreadsheet (CSV)** and **WattBench recording**. Pick one, then save it to Files or a folder, or send it by AirDrop.

The spreadsheet is a CSV: `timestamp` (UTC), `voltage_v`, `current_a`, `power_w`, `elapsed_s`, `marker_label`, `dplus_v`, `dminus_v`, and `temp_c`. It opens in Numbers, Excel or Python.

A two-meter session shares one CSV with both meters side by side, one row every 0.2 s: `timestamp`, `elapsed_s`, `in_voltage_v`, `in_current_a`, `in_power_w`, `out_voltage_v`, `out_current_a`, `out_power_w`, `efficiency_pct`, `loss_w`, `drop_v`, `resistance_mohm` and `marker_label`. *In* is the meter before, *Out* the one after; in Compare, In is simply the first meter shown. A cell is empty when a value doesn't apply.

## Recordings as Files

A WattBench recording is one whole session saved as a single file, with the extension `.wattbench`. It holds every sample of both meters, the D+ and D− lines, markers, notes, tags and the test. A shared file leaves out your meters' Bluetooth IDs. It keeps their names, and an FNB58's name usually ends in its serial number.

1.  Open a session and tap **Share**, then **WattBench recording**.
2.  Save it to Files or a folder, or send it by AirDrop. Mail and Messages work too.
3.  On the other device, tap the file. It opens as a session in WattBench, and a copy is added to Sessions.

Send the same file again and WattBench says **Already in Sessions**. A damaged or too-large file shows a message and adds nothing. A recording leaves your device only when you share it.

## Use your data with an AI

WattBench has no AI inside and no network access. When you want a second opinion on a recording, you can hand the numbers to an AI assistant you already use. Nothing leaves your device until you share it.

1.  **A one-line summary.** In an open session, the **…** menu has **Copy Summary** (also in a session's menu in the Sessions list). It copies the name, energy, duration and peak power, and for two meters the mode's headline, like the efficiency. Paste it into a chat.
2.  **Every sample.** **Share** › **Spreadsheet (CSV)**. Attach the file to a chat, or paste it if it's short. The columns are listed in [Share menu and CSV](https://redthoroughbred.github.io/wattbench/guide.html#export). For a two-meter session, the **…** menu also shares each meter's own samples as ***meter name* Samples (CSV)**.
3.  **The report.** **Share** › **PDF Report** holds the tiles, highlights, charts and the test result. Settings › Export chooses whether it includes the meter's temperature and the Insights charts, and landscape pages.

A `.wattbench` file is for WattBench only: an AI can't read it. Use the CSV or the PDF.

**What you're sharing:** the CSV holds the readings, times and marker labels; the PDF also shows the session's name and the meter's name, which usually ends in its serial number. Rename the session first if its name says more than you want to share.

Ready prompts for this are on [Things you can do](https://redthoroughbred.github.io/wattbench/ideas.html), and each page of this site has a **Copy for AI** button that copies the page itself.

## Alerts

Open the gear menu → **Alert Rules**. Rules: **Over-voltage**, **Under-voltage**, **Over-current**, **Over-power**, **Current below**, **Voltage drop**, **Disconnected**, **Over-temperature** (default 45 °C) and **Fast charge lost** (the charger falls back from fast charging for 3 seconds). Presets: **USB-C 65 W**, **5 V device**, **Power bank drain**, **Heat & fast-charge watch**.

In the app an alert shows as a red banner with a haptic; in the background it arrives as a notification, which during a recording offers **Stop & save**. Each rule fires at most once a minute and adds a marker to the recording.

![Presets](https://redthoroughbred.github.io/wattbench/assets/guide/alert-presets.jpg)

Presets

![Rules with temperature and fast-charge alerts](https://redthoroughbred.github.io/wattbench/assets/guide/alert-rules.jpg)

Rules with temperature and fast-charge alerts

## Widgets, Lock Screen, Watch & Siri

- **Home Screen widget:** touch and hold the Home Screen, add a widget and choose **WattBench**, in small, medium or large. It shows your latest recording with its power curve, energy, capacity and test result, or the recording in progress with a running timer.
- **Shortcuts widget:** **WattBench Shortcuts** (medium) opens **Record**, **Live**, **Power Bank** or **Charge** in one tap.
- **Lock Screen and StandBy widgets:** touch and hold the Lock Screen, tap **Customize** and add the WattBench widget (rectangular, circular or inline) for energy at a glance and the recording timer. The small widget also shows in StandBy.
- **Control Center** (iOS 18 and later): open Control Center, tap **+** → **Add a Control** → WattBench, and pick **Start Recording** or **Live Readings**. Both open the app.
- Widgets update when a recording starts or is saved, not with every reading (the Lock Screen live readings below do that). With two meters, they show the first meter.
- **Lock Screen and Dynamic Island:** while a recording runs, they show live watts, volts and amps, energy so far and the elapsed time, updating every few seconds even with the phone locked; "Saved" appears when you stop. Tap it to open the Live tab.
- **Apple Watch:** the same readings appear in your watch's Smart Stack — a power gauge with the watts, plus volts, amps and the recording timer. Requires iOS 18 and watchOS 11 or later; no separate watch app is needed.
- **Live readings without recording:** tap "WattBench" at the top of the Live tab and switch on **Show Live Readings on Lock Screen**, or choose in Settings → Recording → **Lock Screen live readings**: *Only while recording* (default), *Whenever connected* or *Off*.
- **StandBy:** with the phone on its side while charging, the readings fill the screen as a bench display.
- **Siri and Shortcuts:** "Start a WattBench recording", "What is WattBench reading", "Show live readings in WattBench".
- **Home Screen quick actions** (press and hold the icon): **Start Recording**, **Connect to Last Meter**.

![Lock Screen while recording](https://redthoroughbred.github.io/wattbench/assets/guide/lock-screen.jpg)

Lock Screen while recording

## Menus & settings

- **Title menu** (tap "WattBench" on the Live tab): **Connect…**, **Reconnect to Last Meter**, **Disconnect**, **Try Demo Data**, **Try Two-Meter Demo** (when Use two meters is on), **Show Live Readings on Lock Screen**, and the four tests. With two meters connected it adds **Name Meters…**, **Swap In and Out**, **Match Meters…** and **Remove** for the second meter (shown with its name).
- **Gear menu** (top right): **Settings**, **Alert Rules**, **Diagnostics**, **What's New**, **User Guide**.
- **Settings:** hero metric, auto-ranging units, precision, capacity unit, haptics, keep screen awake; chart window and peak line; default auto-stop, demo exclusion, Live Activity, charger markers; meter auto-connect and forget; **Use two meters**; storage; diagnostics; about.
- **Welcome and What's New:** a new install opens with a welcome sheet about what the app does. After an update, a What's New sheet lists what changed. Open it again any time from the gear menu.

![The gear menu](https://redthoroughbred.github.io/wattbench/assets/guide/gear-menu.jpg)

The gear menu

![What's New](https://redthoroughbred.github.io/wattbench/assets/guide/whats-new.jpg)

What's New

## Troubleshooting

Connected, but the pill says "No data"

WattBench asks the meter to start streaming and retries several times. If the meter stays silent, the app says so: switch the FNB58 off and on (unplug it for about 10 seconds), check Bluetooth is on in its menu, and connect again. Its Bluetooth module occasionally needs this reset.

"No Meter Found"

Enable Bluetooth in the meter's own settings menu and keep it within a few metres. If it's connected to another phone or a computer, disconnect it there first.

No USB data lines card

It appears once the meter sends D+/D− or temperature, a second or two after connecting. Demo data includes it, so you can see how it looks.

The cable check won't capture a step

It waits for the current to hold within ±3 % for two seconds. If your load drifts, tap **Capture Now**.

I don't see Add a Second Meter

Turn on **Use two meters** in Settings, and connect your first meter before you open the Connect sheet: the button appears below a connected meter. It isn't offered during demo data; use **Add Demo Meter B** or **Try Two-Meter Demo** there instead.

The widget shows an old recording

Widgets update when a recording is saved or starts, not on every reading. After installing the update, open WattBench once so it can fill them in.

Something else

Gear menu → **Diagnostics** → **Share**, then send it with your question from the [support page](https://redthoroughbred.github.io/wattbench/support.html#contact).
