# How do I make a node an always-on base station?

Connect the node that will stay at home, open **Node settings** on the **Meshtastic** tab, tap **Make this node my Den**, then **Make it my Den**. No computer is needed.

## Steps
1. Stand where the node will live. Its fixed position is set to where your phone is now.
2. Connect the node.
3. On the **Meshtastic** tab, tap **Node settings**.
4. Under **One tap**, tap **Make this node my Den**.
5. Read the list of changes.
6. Tap **Make it my Den**, and confirm.
7. Wait about 20 seconds for the node to restart.

What you'll see: **Den setup saved. The node restarts to apply it: reconnect in about 20 seconds.**

## What changes on the node
- A fixed position: where your phone is now.
- Position and heartbeat once an hour.
- Store and forward turned on, which keeps messages for nodes that were away. This works on ESP32 boards with PSRAM.
- It relays for everyone. A quiet role is changed to Client.
- The hunt channel is added, if the app knows one.
- It restarts once.

## Good to know
- A fixed position is broadcast to the mesh. Don't do this if you don't want your home on the map; you can [set a rougher position](https://redthoroughbred.github.io/wildcat/how-to/set-node-position.html) afterwards.
- Put the node high and by a window. Height matters more than power.
- This is the simple kind of Den. The app's **Den (base station)** screen in the ≡ menu is for a full Den: a computer with a node, running the Wildcat Den software. That software isn't public yet, so there is nothing to enter there today.
- Every game works without any Den.

## If it doesn't work
### Set this node's region first (Node settings → Set up).
See [set the region](https://redthoroughbred.github.io/wildcat/how-to/set-region.html).

### The node didn't answer. Try again, or reconnect it.
Disconnect, connect again, wait for it to finish loading and repeat.

### Messages aren't stored for nodes that were away
Store and forward needs an ESP32 board with PSRAM. Other boards relay but don't store.

Source: https://redthoroughbred.github.io/wildcat/how-to/base-station.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
