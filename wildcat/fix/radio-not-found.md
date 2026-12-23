# Why can't Wildcat Mesh find my radio?

Almost always another app is already connected to the node, because a node talks to one app at a time. Close the other app, then tap the find button again. If it still isn't listed, check Bluetooth and the node's firmware type.

## Check these in order
1. __Close other apps that use the node.__ That includes apps on a tablet or a computer nearby. A node that is already connected stops showing up.
2. __Check the node is on and charged.__ Bring it within a few metres.
3. __Look at the Bluetooth key__ on the radio's tab. It should say **On**. If it says **Off** or **Not allowed**, see [Bluetooth is off](https://redthoroughbred.github.io/wildcat/fix/bluetooth-off.html).
4. **Scan again.** Tap **Find my node** on the **Meshtastic** tab, **Find MeshCore nodes** on the **MeshCore** tab, or **Find RNodes** in the RNode console.
5. __Restart the node,__ then scan once more.
6. __Turn Bluetooth off and on__ in the iPhone's Settings.

## Check the firmware type
- **Meshtastic:** Bluetooth must be enabled on the node. A node set up for Wi-Fi only has no Bluetooth.
- **MeshCore:** the node must run the Companion (Bluetooth) firmware. Repeater and room server firmware has no phone Bluetooth, so it never appears.
- **RNode:** Bluetooth must be turned on in the RNode's own setup, and nothing else may be holding it.

## What the app's messages mean
### Node not found. Scan again.
The phone no longer knows the node it last used. Scan and pick it from the list.

### Not a Meshtastic node.
The device you picked doesn't offer Meshtastic over Bluetooth. Pick it on the tab that matches its firmware.

### Not a MeshCore companion node.
The device isn't running MeshCore's Companion firmware. A MeshCore repeater can't be connected from a phone.

### No answer. Is this an RNode with Bluetooth enabled?
The device didn't answer as an RNode within two seconds. Bluetooth may be off on it, or another program on a computer is using it.

### Could not connect.
The Bluetooth link failed. Move closer, restart the node and try again.

### Connection failed
The same, shown on the radio pill. Tap the pill to see which radio.

## Still stuck
Open **≡** › **Radio log** and tap **Copy all**. The lines show each connection step. See [the radio log](https://redthoroughbred.github.io/wildcat/how-to/radio-log.html).

Source: https://redthoroughbred.github.io/wildcat/fix/radio-not-found.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
