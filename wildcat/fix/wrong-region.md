# What if my Meshtastic node has no region or the wrong one?

A node with no region doesn't transmit at all. Open the **Meshtastic** tab, tap **Set up this node** (or **Node settings**), pick the region for the country you are in and save. The node restarts.

## How to tell
- The **Meshtastic** tab says: **No region set: this node won't transmit until you pick one.**
- The **Node settings** row is named **Set up this node** instead.
- You receive nothing and nobody hears you, though other people nearby are on the air.

## Fix it
Follow [set the region](https://redthoroughbred.github.io/wildcat/how-to/set-region.html). It takes a minute and the node restarts once.

## The wrong region
A node set for another part of the world uses different frequencies and power limits. Two things go wrong: you can't hear the local mesh, and you may be transmitting where it isn't allowed. Always choose the region for where the node is now. If you travel with it, change it.

## Region is right, still nobody hears me
The region is only the first of three things that must match your local mesh:

1. The **preset** (most places use the default, LongFast).
2. The **frequency slot**. It normally follows from the primary channel's name, so a renamed primary channel moves the node to a different frequency.
3. That transmit is turned on.

See [Meshtastic radio settings](https://redthoroughbred.github.io/wildcat/how-to/meshtastic-radio-settings.html) and [messages not delivered](https://redthoroughbred.github.io/wildcat/fix/messages-not-delivered.html).

## What the app's messages mean
### Set this node's region first (Node settings → Set up).
Shown when you try **Make this node the fox** or **Make this node my Den** on a node with no region.

Source: https://redthoroughbred.github.io/wildcat/fix/wrong-region.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
