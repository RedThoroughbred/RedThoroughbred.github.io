# WattBench test recipes

Source: https://redthoroughbred.github.io/wattbench/recipes.html · Updated 2026-12-17 · WattBench

> Plain-text copy of a WattBench web page, made for pasting into an AI assistant. Pictures are linked by URL; the words are the same as the web page. DO NOT PURCHASE THE APP IF YOU DO NOT ALREADY HAVE THE FNB58 DEVICE.

## Test recipes

Real-world measurements you can run with an FNB58, WattBench and, for some, a USB electronic load such as a DROK. Each recipe lists what you need, the steps, and how to read the result. New to the numbers? Start with [Understanding the numbers](https://redthoroughbred.github.io/wattbench/guide.html#numbers).

**Safety first.** Stay within your load's wattage limit (volts × amps): at 5 V a 25 W load handles 5 A, but at 20 V only 1.25 A. WattBench warns you in the test setup. Loads get hot — keep the fan clear. Never leave lithium batteries charging unattended if they are damaged, swollen or warm.

## 1 · Cable shootout

**You need:** all your USB cables, one good charger, a USB load. **Time:** about 3 minutes per cable.

1.  Tests tab → **Cable & Charger Check**. Name the subject after the cable ("Blue 1 m USB-C").
2.  Connect **charger → cable → FNB58 → load**, load off. Tap **Start**.
3.  Turn the load's dial to each current WattBench asks for. It captures each step by itself once the current is steady.
4.  Tap **Done**. Repeat for every cable with the same charger.
5.  Sessions → **Edit** → select the checks → **Compare**.

**Reading it:** lower resistance is better. Excellent is up to 150 mΩ, Good up to 300, Fair up to 500, Poor above that. A Poor cable wastes charging speed as heat and can make fast charging fall back to slow. Keep the best cables for fast chargers; retire the Poor ones.

## 2 · Charger lineup

**You need:** your chargers, one short good cable (the winner from recipe 1), a USB load.

1.  For each charger, run a **Cable & Charger Check** named after the charger, using the same cable.
2.  Note the **charger badge** on the Live tab before you start (Quick Charge, Apple, USB PD, USB charger BC 1.2, Standard USB).
3.  Open each session's **Insights → Voltage vs current**.

**Reading it:** with the cable the same, differences in resistance now come from the charger. A flat voltage line means a stiff, good supply; a line that drops steeply means the charger sags under load. A charger that shuts off before reaching the rated current is overstating its rating.

## 3 · Power bank truth test

**You need:** a fully charged power bank, a USB load. **Time:** 1–8 hours (run it overnight).

1.  Tests tab → **Power Bank Capacity**. Enter the bank's name and the **rated capacity** from its label (mAh), cell voltage 3.7 V.
2.  Set the load current (1 A is a good standard; note it in the setup). Connect **power bank → FNB58 → load**, load off.
3.  Tap **Start**, then switch the load on. Lock the phone; the Lock Screen and your Watch show progress.
4.  It stops by itself 30 s after the bank shuts off.

**Reading it:** compare **cell-equivalent capacity** with the rating. 60–75 % of the label is normal for a healthy bank (voltage conversion loses energy). Well below 60 % means a worn or overstated bank. Export the **PDF report** to keep a record or share it.

## 4 · Phone charge curve

**You need:** your phone at about 20 %, a fast charger, a slow charger (a 5 W cube). **Time:** 1–2 hours each.

1.  Tests tab → **Device Charge**, subject "iPhone – fast charger". Connect **charger → FNB58 → cable → phone**.
2.  Watch the phase: *Fast*, then *Tapering* (the battery is past roughly 80 %), then *Trickle*.
3.  Repeat another day with the slow charger. Then **Compare** the two sessions.

**Reading it:** the fast charger's curve starts high and tapers earlier; the energy total is similar for both (the battery needs the same energy), but the time differs. Charger markers show when the phone switched voltage.

## 5 · Is a device's battery healthy?

**You need:** the device, switched off, and its charger. Good for gadgets like a NanoVNA, a flashlight, a speaker.

1.  Tests tab → **Device Charge**, named after the device. Connect **charger → FNB58 → device**, device off.
2.  Let it run until it finishes or for an hour.

**Reading it:** a healthy battery charges at a few hundred mA, then tapers. A current stuck around 20–50 mA for hours means the charger is in trickle mode (deeply drained battery) or thinks it's finished (worn battery that drops quickly under use). Either way the battery is due for replacement.

## 6 · Heat watch

**You need:** a charger and a USB load. **Time:** 20 minutes.

1.  Gear menu → **Alert Rules** → **Add preset** → **Heat & fast-charge watch**. For a demo, edit the Over-temperature rule to a few degrees above the current reading.
2.  Set the load to 2 A (within its wattage limit) and start a recording.
3.  Open the session afterwards: **Chart → Temp** and **Insights → Temperature**.

**Reading it:** the meter's temperature rises with current and levels off. The alert fires as a banner (and a notification when locked) and leaves a red marker in the recording.

## 7 · Fast charge drop-off

**You need:** a phone and a Quick Charge or USB PD charger.

1.  Add the **Heat & fast-charge watch** preset if you haven't.
2.  Record a charge. Watch for purple markers like "Switched to 9 V" or "Charger: Quick Charge 9 V" when fast charging starts.
3.  When the phone is nearly full it steps back down; the **Fast charge lost** alert fires and marks the moment.

## 8 · Locked endurance

Start a recording with any steady load, lock the phone and leave it for 30 minutes without touching it. The session should show one continuous line with no gap markers. If the meter drops out, the gap is shown honestly and not counted in energy.

## 9 · Idle drain hunt

**You need:** things that sit plugged in: earbud cases, watch chargers, smart plugs, a cable with nothing on the far end.

1.  Plug each into the FNB58 on a charger with nothing attached at the far end (or the device fully charged).
2.  Read the current on the Live tab (it switches to mA automatically) and the power in mW.

**Reading it:** a plain cable with nothing attached should draw essentially 0 mA. A few mA from a charging case is normal standby. Anything drawing steady current when it has no reason to deserves a closer look.

## 10 · Bare battery packs

Lithium packs with small JST plugs have no USB, so the FNB58 can't measure them directly. Use a small USB lithium charger board (sold as a "TP4056 module", with protection): **charger → FNB58 → module → pack**, then run **Device Charge**. You'll see the charge curve and the energy it takes. Check the pack's polarity against the module before connecting — JST packs are not wired consistently.

## 11 · Efficiency with two meters

**You need:** two FNB58s, a charger, the thing in the middle (a USB hub, an adapter, a power bank's pass-through), a USB load. **Time:** about 10 minutes.

1.  Settings → turn on **Use two meters**. Connect meter A, then in the Connect sheet tap **Add a Second Meter…**.
2.  Match them first. Plug meter B straight into meter A: **charger → meter A → meter B → load**, drawing at least 0.2 A. Title menu → **Match Meters…** → **Start**, hold steady for about 10 seconds, then **Save Match**.
3.  Put the thing between them: **charger → meter A → the thing → meter B → load**. Choose **Efficiency** at the top of the Live tab.
4.  Set a steady current on the load and let it settle. Try two or three load steps.
5.  To keep it, tap **Record** with **Both meters**. The report, CSV and PDF include both meters.

**Reading it:** efficiency is power out ÷ power in, and the loss is what turns into heat in the middle. Good converters land around 85–95 %; cheap ones run hot and lower. Efficiency changes with the load, so compare at the same current. Above 100 % means the meters are the wrong way round: title menu → **Swap In and Out**. More in the guide: [Two meters](https://redthoroughbred.github.io/wattbench/guide.html#dual).

## Two-minute demo

1.  Live tab: tap the chart, turn the phone sideways, choose **All**. Pinch to zoom.
2.  Point out the **USB data lines** card and the charger badge.
3.  Tests tab: show the four tests and a finished result.
4.  Open a cable-check session → **…** → **Export PDF Report**.
5.  Start a recording, lock the phone: show the Lock Screen, the Dynamic Island and your Apple Watch.
