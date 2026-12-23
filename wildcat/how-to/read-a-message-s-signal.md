# How do I see how a message reached me?

Look under the message: bars, **direct** or the number of hops, and the signal in plain words. The small line below has SNR, RSSI and the path. For everything, long-press the message and tap **Show raw packet**.

## Steps
1. Open a chat and find a message someone else sent.
2. Read the two lines under it.
3. For more, long-press the message and tap **Show raw packet**. A panel opens under the bubble. **Hide raw packet** closes it.

What you'll see: Line one: signal bars, then **direct**, **1 hop** or "3 hops", then **strong signal**, **ok signal** or **weak signal**. Line two, in small type: something like "SNR 12.2 · −97 dBm · path 7a›c4 · hop limit 3/7". The raw panel lists **Hops** or **Path**, **SNR**, **RSSI**, **From**, **Relay**, **Hash** and **Round trip**.

## What the numbers mean
- **SNR** is how far the signal stood above the noise, in dB. Higher is better. LoRa can still read signals a little below the noise, so small negative numbers are normal.
- **RSSI** is how strong the signal was, in dBm. It is always negative; closer to zero is stronger.
- Through relays, both numbers describe the last hop only: how well your radio heard the node that passed it on.
- Five bars need an SNR of 10 dB or more; one bar is below 0 dB.

More in [mesh words](https://redthoroughbred.github.io/wildcat/glossary.html#snr).

## See the bytes
The panel shows the decoded fields. To keep the bytes themselves, tap **Turn on** in the panel, or open **≡** and turn on **Keep raw packets** under **Developer**. It applies to messages that arrive from then on, and saved messages get bigger.

## The strip at the top of a chat
A Meshtastic chat shows **Nodes 1h**, **Preset**, **Slot** and **Ch util**. A MeshCore chat shows **Heard**, **Mode**, **SF / BW** and **MHz**.

Source: https://redthoroughbred.github.io/wildcat/how-to/read-a-message-s-signal.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
