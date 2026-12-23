# Why does pairing fail or keep asking for a PIN?

Type the PIN the node shows on its screen. A node with no screen usually uses 123456. If the phone paired with this node before it was reset or re-flashed, make the iPhone forget it in Settings › Bluetooth, then connect again.

## Which PIN
- __A node with a screen__ shows a 6-digit PIN when the phone asks. Type that one.
- __A node without a screen__ usually uses 123456, unless someone changed it.
- **An RNode** shows its PIN on its serial console when it is put in pairing mode.

The PIN box belongs to iOS, not to Wildcat Mesh. The app has no PIN field of its own.

## Clear an old pairing
Do this when the node was erased, re-flashed or had its PIN changed since the phone last used it.

1. Open the iPhone's Settings and tap Bluetooth.
2. Under My Devices, find the node's name.
3. Tap the ⓘ beside it, then Forget This Device.
4. Go back to Wildcat Mesh and connect again. Type the PIN when asked.

Careful: Forget only the entry for this node. Leave other devices alone.

## What the app's messages mean
### Couldn't subscribe. If asked for a PIN, try 123456.
Shown for a MeshCore node when pairing didn't complete. Connect again and type the PIN, or clear the old pairing as above.

### Pairing didn't finish. Put the RNode in pairing mode
An RNode only pairs for a short time after it enters pairing mode. Start pairing mode on the RNode, connect within 35 seconds, and type the 6-digit PIN it shows.

### Your iPhone remembers this RNode from before it was flashed
The phone has old keys the RNode no longer has. Follow the steps under *Clear an old pairing*.

## Good to know
- Changing a MeshCore node's PIN in the app makes the phone pair again next time. See [change the MeshCore PIN](https://redthoroughbred.github.io/wildcat/how-to/meshcore-bluetooth-pin.html).
- When exactly iOS shows the PIN box depends on the node's firmware. Some nodes never ask.

Source: https://redthoroughbred.github.io/wildcat/fix/pairing-fails.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
