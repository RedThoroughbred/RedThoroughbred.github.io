# Connecting a radio

Open the tab for your network and tap its find button. Pick your node and type its PIN if asked. After the first time, the app reconnects by itself.

## The same three steps on every network
1. Close any other app that is using the node.
2. Tap the find button and wait for your node to appear.
3. Tap it. Type the PIN if the iPhone asks.

| Network | Where | Button |
| Meshtastic | **Meshtastic** tab | **Find my node** |
| MeshCore | **MeshCore** tab | **Find MeshCore nodes** |
| RNode | **≡** › **RNode console** | **Find RNodes** |

Step-by-step pages: [Meshtastic](https://redthoroughbred.github.io/wildcat/how-to/connect-meshtastic.html), [MeshCore](https://redthoroughbred.github.io/wildcat/how-to/connect-meshcore.html), [RNode](https://redthoroughbred.github.io/wildcat/how-to/connect-rnode.html).

## One app at a time
A node's Bluetooth serves one app at a time. If another app, on this phone or another device nearby, already holds the node, it won't show in the list. This is the most common reason a node "isn't found".

## The PIN
The PIN box is the iPhone's own. A node with a screen shows the PIN; one without usually uses 123456. If pairing keeps failing after a node was erased or re-flashed, make the iPhone forget the old pairing: see [pairing fails](https://redthoroughbred.github.io/wildcat/fix/pairing-fails.html).

## Which MeshCore nodes can connect
Only a node running MeshCore's Companion (Bluetooth) firmware. A repeater or a room server has no phone Bluetooth. You reach those over the radio, from your companion node: see [repeaters](https://redthoroughbred.github.io/wildcat/guide/meshcore.html#repeaters).

## Reconnecting
After a good connection the app remembers the node. It reconnects when the app opens, when Bluetooth comes back on, and a couple of seconds after a drop. If it doesn't, tap **Reconnect the last one**.

## Disconnecting
Tap **Disconnect** on the radio's tab, or the **Link** key. Your node keeps running; the app just stops listening to it. After a disconnect the app won't reconnect by itself until you connect again. See [disconnect a radio](https://redthoroughbred.github.io/wildcat/how-to/disconnect-a-radio.html).

## Two or three radios at once
One Meshtastic node, one MeshCore node and one RNode can all be connected together. Each network needs its own radio: a Meshtastic node can't speak MeshCore. With both a Meshtastic and a MeshCore node connected you can [bridge](https://redthoroughbred.github.io/wildcat/guide/bridge.html) them.

## After connecting
The tab loads the node's settings and channels. This takes a few seconds on Meshtastic. Until it finishes, some rows are greyed out.

Source: https://redthoroughbred.github.io/wildcat/guide/connect-a-radio.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
