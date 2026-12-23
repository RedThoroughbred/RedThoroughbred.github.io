# How do I change a MeshCore node's frequency, preset or power?

On the **MeshCore** tab, open **Node settings** and go to **Radio**. Pick a **Preset** or type the numbers, then tap **Save radio settings**. Transmit power has its own button, **Save transmit power**.

## Steps
1. On the **MeshCore** tab, tap **Node settings** under **Manage**, or tap the **Radio** row.
2. In **Radio**, tap **Preset** and choose your mesh's preset. The four fields fill in.
3. Tap **Save radio settings**.

What you'll see: **Radio settings saved.** at the top of the screen.

Careful: Picking a preset only fills the fields. Nothing changes on the node until you tap **Save radio settings**.

## By hand
You can type **Frequency (MHz)** and **Bandwidth (kHz)** and step **Spreading factor** (5 to 12) and **Coding rate** (4/5 to 4/8). Wildcat accepts a frequency from 150 to 2500 MHz and only the bandwidths LoRa supports, such as 62.5, 125 and 250 kHz. Use a frequency you are allowed to use where you live.

## Transmit power
1. In the same section, step **Transmit power** up or down. It stops at the maximum your board reports.
2. Tap **Save transmit power**.

Check your board maker's limit before raising it. Wildcat shows the node's own maximum and can't tell what your particular board and antenna can take.

## If it doesn't work
### Bandwidth must be one LoRa supports …
One of the typed numbers is outside what the app accepts. Pick a preset instead and edit from there.

### I saved and now I hear nobody
Your node moved and your neighbours didn't. Go back to the preset your local mesh uses. See [messages not delivered](https://redthoroughbred.github.io/wildcat/fix/messages-not-delivered.html).

Source: https://redthoroughbred.github.io/wildcat/how-to/meshcore-radio-settings.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
