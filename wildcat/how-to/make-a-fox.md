# How do I turn a spare node into the fox?

Connect the spare node, open **Node settings** on the **Meshtastic** tab, tap **Make this node the fox**, then **Make it the fox**. The node restarts as a quiet, low-power fox on the hunt channel.

Careful: This removes the node's other channels. Use a spare node, not your everyday one.

## Steps
1. Connect your everyday node once first, if it already has the WGHUNT channel. The app learns the channel from it.
2. Disconnect it, then connect the spare node.
3. On the **Meshtastic** tab, tap **Node settings**.
4. Under **One tap**, tap **Make this node the fox**.
5. Read the list under **What changes**.
6. Tap **Make it the fox**, then **Make it the fox** again to confirm.
7. Wait about 20 seconds for the node to restart.

What you'll see: **Fox setup saved. The node restarts to apply it: reconnect in about 20 seconds.** Below it, a QR code under **Hunters scan this** and a **Share the hunt channel** button.

## What changes on the node
- The hunt channel becomes its only channel, on your mesh's frequency.
- Transmit power drops to 10 dBm, so walking closer really changes the signal.
- Its location is hidden: GPS off and no fixed position.
- It sends a small heartbeat once an hour and answers hunters' pings.
- It restarts once.

## If the app doesn't know a hunt channel yet
1. On the same screen, tap **Make a new hunt channel**.
2. Carry on with **Make it the fox**.
3. Afterwards, add that channel to your own node: scan the fox's QR code with **Import a Wildcat channel link or QR** in **Node settings**.

## Good to know
- The QR code here is a channel code. It adds the hunt channel to a node. It is not a hunt invite; the host's lobby makes that.
- Write a 4-digit code on the box before you hide it. The host types the same code when opening the lobby.
- To use the node normally again, set it up from scratch: see [set up a new node](https://redthoroughbred.github.io/wildcat/how-to/set-up-new-node.html).

## If it doesn't work
### Set this node's region first (Node settings → Set up).
A node with no region can't transmit. See [set the region](https://redthoroughbred.github.io/wildcat/how-to/set-region.html).

### The node didn't answer. Try again, or reconnect it.
Disconnect, connect again, wait for the node to finish loading and repeat.

### Frequency not known yet
The fox stays on its current frequency. If your own node uses a different one, connect your everyday node once so the app learns it, then make the fox again.

Source: https://redthoroughbred.github.io/wildcat/how-to/make-a-fox.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
