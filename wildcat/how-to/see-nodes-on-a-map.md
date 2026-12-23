# How do I see nodes on a map?

Tap **≡**, then **Map (both networks)**. Each radio tab also has its own **Map**. Tap a pin for its bearing, distance, hops and SNR. Only nodes that share a position appear.

## Steps
1. Tap **≡** at the top right of any tab.
2. Tap **Map (both networks)**.
3. Tap a pin.

What you'll see: A dashed line from you to the node and a card with **Bearing**, **Dist** (straight line), **Hops** and **SNR**, and a line saying what it is, such as "A repeater: passes messages along". Buttons on the card: **Message** for a person, **Trace** for a repeater, and **Details**.

## The chips at the top
**MeshCore** and **Meshtastic** show or hide each network. **Range** draws distance rings around you.

## What the pins mean
- A diamond is infrastructure: a router or a repeater. A dot is everything else.
- On the Meshtastic map, a grey pin hasn't been heard for two hours.
- "You" is the phone's location when Wildcat already has permission; otherwise your node's own position. The maps don't ask for location.

## If it doesn't work
### The map is empty
No node has shared a position yet. On Meshtastic they appear when their position packets arrive; on MeshCore, once their adverts include where they are.

### My own node isn't there
Give it a position: [Meshtastic](https://redthoroughbred.github.io/wildcat/how-to/set-node-position.html), or on MeshCore **Node settings** › **Position** › **Set position to where I am** and **Share position in adverts**.

Source: https://redthoroughbred.github.io/wildcat/how-to/see-nodes-on-a-map.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
