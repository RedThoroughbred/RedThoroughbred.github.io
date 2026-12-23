# How do I change the preset, hop limit or power on a Meshtastic node?

Open **Node settings** and use the **Radio** section: **Region**, **Preset**, **Hop limit**, **Transmit power** and **Transmit enabled**. Tap **Save radio settings**. The node restarts.

## Steps
1. On the **Meshtastic** tab, tap **Node settings** (or tap the **Radio** card).
2. In **Radio**, change what you need:
  **Preset**: the speed and range trade-off. **Long Fast (default)** is what most meshes use.
  **Hop limit**: 1 to 7. How many times a message may be passed on.
  **Transmit power**: 0 to 30 dBm. 0 means the board's maximum.
  **Transmit enabled**: off makes the node listen only.
3. Tap **Save radio settings**.

What you'll see: **Radio Settings saved. The node restarts to apply it: reconnect in about 20 seconds.**

## Good to know
- Every node on a mesh needs the same region and preset. If you change the preset alone, you stop hearing your neighbours.
- **Frequency slot** is shown here but can't be edited. It follows the primary channel's name and the preset.
- A fox works better at low power: walking closer then really changes the signal. [Make a fox](https://redthoroughbred.github.io/wildcat/how-to/make-a-fox.html) sets that for you.
- To restart the node without changing anything, scroll to the bottom and tap **Reboot node**.

## If it doesn't work
### Save radio settings is greyed out
Nothing has changed yet.

### Nobody hears me after the change
Compare your **Radio** card with a neighbour's: same region, same preset, same slot. See [wrong region or preset](https://redthoroughbred.github.io/wildcat/fix/wrong-region.html).

Source: https://redthoroughbred.github.io/wildcat/how-to/meshtastic-radio-settings.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
