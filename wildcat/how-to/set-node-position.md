# How do I give a Meshtastic node a fixed position?

Stand where the node will live. In **Node settings**, under **Position**, turn on **Fixed position (use this phone's location)** and tap **Save and set position to where I am**.

A node without GPS doesn't know where it is, so it never appears on anyone's map. You can give it the phone's location once.

## Steps
1. Take the phone to the spot where the node will stay.
2. On the **Meshtastic** tab, tap **Node settings** and scroll to **Position**.
3. Turn on **Fixed position (use this phone's location)**.
4. Pick **Broadcast every** if you want something other than **Default**.
5. Tap **Save and set position to where I am**. If iOS asks for your location, allow it.

What you'll see: **Position saved.**

Careful: A fixed position is broadcast to everyone who can hear the node. Don't set one on a node you'd rather keep private, such as a fox.

## Turn it off
Turn **Fixed position (use this phone's location)** off and tap **Save position settings**. That also clears the stored position.

## If it doesn't work
### It said saved, but the node still has no position
The phone needs a good fix within about 15 seconds. Indoors it may not get one, and the other settings are saved anyway. Go outside, wait for a fix and save again. See [no GPS](https://redthoroughbred.github.io/wildcat/fix/no-gps.html).

Source: https://redthoroughbred.github.io/wildcat/how-to/set-node-position.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
