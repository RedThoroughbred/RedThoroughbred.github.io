# How do I connect a MeshCore radio?

Open the **MeshCore** tab, tap **Find MeshCore nodes**, and tap your node under **Found nearby**. The node must run MeshCore's Companion (Bluetooth) firmware. If iOS asks for a PIN, it is usually 123456 on a node with no screen.

## Steps
1. Switch the node on. Close any other MeshCore app, on your phone and on your computer.
  A node talks to one app at a time.
2. In Wildcat, open the **MeshCore** tab.
3. Tap **Find MeshCore nodes**. The first time, iOS asks to use Bluetooth: allow it.
4. Under **Found nearby**, tap your node. Rows read **Companion · Bluetooth · tap to connect**, strongest signal first.
5. If iOS asks for a PIN, type the one on the node's screen. On nodes without a screen it's usually 123456.

What you'll see: The node's name with **Connecting over Bluetooth…**, then **Syncing contacts and channels…**. Then **This radio** shows the name, **Connected · BLE**, a one-line summary such as "All good. Hearing 3 nodes", and the readouts **Battery**, **Nodes**, **Best SNR** and **Last heard**.

## Next time
Wildcat reconnects by itself when you open the app and a couple of seconds after a dropped link. Otherwise tap **Reconnect the last one**.

## If it doesn't work
### My repeater isn't in the list
It never will be. Repeaters and room servers don't appear here: they have no phone Bluetooth. They show up in **Contacts** once your own node hears their advert. To manage one, see [manage a repeater](https://redthoroughbred.github.io/wildcat/how-to/manage-a-repeater.html).

### It says Not a MeshCore companion node.
The board is running something else: Meshtastic, or MeshCore's repeater firmware. Wildcat needs the Companion (Bluetooth) build.

### It says Couldn't subscribe … If asked for a PIN, try 123456.
The pairing didn't complete. See [pairing fails](https://redthoroughbred.github.io/wildcat/fix/pairing-fails.html).

### The Setup key says Name!, Radio! or Setup!
The node still has its default name, or radio settings that match no MeshCore preset. [Set it up](https://redthoroughbred.github.io/wildcat/how-to/set-up-meshcore-node.html).

Source: https://redthoroughbred.github.io/wildcat/how-to/connect-meshcore.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
