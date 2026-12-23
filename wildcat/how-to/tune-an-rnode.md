# How do I set the frequency and radio settings on an RNode?

In the **RNode console**, tap **Radio settings**. Type a frequency your board can use and tap **Set all five now**, or set each value with its own button. Then turn on **Radio on**. The settings last until the RNode restarts.

Reticulum has no regions and no channel names. Two RNodes hear each other only when frequency, bandwidth, spreading factor and coding rate all match exactly. Agree on them with the other person first.

## Steps
1. Tap **≡**, then **RNode console**.
2. Tap the **Radio settings** row. The **RNode radio** screen opens.
3. Type the **Frequency (MHz)**.
4. Pick the **Bandwidth (kHz)** and step **Spreading factor**, **Coding rate** and **Transmit power** to the agreed values.
5. Tap **Set all five now**. (Or use each section's own button, such as **Set frequency**.)
6. Turn on **Radio on**.

What you'll see: After each button, a line confirms the value was sent: "The value shown is what the RNode reports back." Back in the console, **Signal** goes live with **RSSI now**, **Noise floor**, **Airtime** and **Channel load**.

Careful: Use a frequency and power you're allowed to use where you are. Wildcat checks only what your board can do, not your country's rules.

## Good to know
- A number on screen only counts once its button is pressed and the RNode answers. The steppers start at example values that are not on the RNode yet.
- Settings are lost when the RNode restarts. Wildcat remembers the set Reticulum last started with and offers it again.
- While Reticulum is running, the console only watches. Stop Reticulum to change the radio.
- **Heard on air** lists the Reticulum packets the modem hears: announces, data and the rest. It reads headers only; the contents are encrypted.

## If it doesn't work
### This board is built for … MHz.
The frequency is outside your board's band. Pick one inside the range shown.

### Radio on is greyed out
The RNode hasn't been given all its settings yet. The screen lists which are missing.

### The settings were gone the next day
The RNode restarted. Set them again; it takes one tap on **Set all five now**.

Source: https://redthoroughbred.github.io/wildcat/how-to/tune-an-rnode.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
