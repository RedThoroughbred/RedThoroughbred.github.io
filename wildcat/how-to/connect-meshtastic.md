# How do I connect a Meshtastic radio?

Open the **Meshtastic** tab, tap **Find my node**, and tap your node under **Found nearby**. If iOS asks for a PIN, it is the number on the node's screen, or 123456 on a node with no screen.

## Steps
1. Switch the node on. Close any other app that talks to it, on every phone, tablet and computer nearby.
  A node talks to one phone app at a time.
2. In Wildcat, open the **Meshtastic** tab.
3. Tap **Find my node**. The first time, iOS asks to use Bluetooth: allow it.
  The card's title changes to **Looking for Meshtastic nodes…** and the button becomes **Stop**.
4. Under **Found nearby**, tap your node. Each row shows its name, its signal in dBm and **Meshtastic · Bluetooth · tap to connect**.
5. If iOS asks for a PIN, type the number shown on the node's screen. A node with no screen usually uses 123456.
  The PIN box is iOS's own. Wildcat has no PIN screen.

What you'll see: The card shows the node's name with **Connecting over Bluetooth…**, then **Loading its settings and channels…**. When it finishes, the tab shows **This radio** with the node's name, its battery, **Channel use**, **Best SNR** and the nodes it hears. iOS may then ask to allow notifications, so new messages can reach you.

## Next time
Wildcat remembers the node. It reconnects when you open the app, when Bluetooth comes back on, and a couple of seconds after a dropped link. If it doesn't, tap **Reconnect the last one**.

## If it doesn't work
### My node isn't in the list
Only nodes running Meshtastic firmware with Bluetooth on appear. Check the node is on, close the other app that was using it, and move closer. The search runs until you tap **Stop**. More: [Radio not found](https://redthoroughbred.github.io/wildcat/fix/radio-not-found.html).

### It says Waiting for Bluetooth…
Bluetooth is off on the iPhone, or Wildcat isn't allowed to use it. See [Bluetooth is off or not allowed](https://redthoroughbred.github.io/wildcat/fix/bluetooth-off.html).

### It stays on Connecting…
Tap **Cancel** and try again. If it keeps happening, restart the node. [Pairing fails](https://redthoroughbred.github.io/wildcat/fix/pairing-fails.html) has the rest.

### It connected, but the Setup key says Region!
The node has no region yet and won't transmit. [Set the region](https://redthoroughbred.github.io/wildcat/how-to/set-region.html).

Source: https://redthoroughbred.github.io/wildcat/how-to/connect-meshtastic.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
