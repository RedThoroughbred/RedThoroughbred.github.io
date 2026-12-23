# How do I trace the route to a MeshCore repeater?

Open the repeater from **Contacts** and tap the **Trace** key, then **Trace now**. The result shows every stop there and back with how well each radio heard the one before it.

## Steps
1. On the **MeshCore** tab, tap **Contacts**, then the **Repeaters** filter.
2. Tap the repeater or room server.
3. Tap the **Trace** key. The **Trace route** screen says how it will go, for example **In range: the packet goes to it and straight back.**
4. Tap **Trace now**.

What you'll see: **Waiting for the trace to come back…**, then a **Summary** such as "Made it there and back. Every link is strong", the readouts **Hops**, **Weakest** and **Round trip**, and a **Route** list from **You** through each repeater and back to **You**.

## Reading it
Each number is how well that radio heard the packet from the one before it. Above 0 dB is comfortable; below −10 dB is at the edge. If one link is weak, messages along this route may need a retry.

You can also start a trace from the map (tap a repeater's pin, then **Trace**) and from a radio's page in **My Mesh**.

## If it doesn't work
### It waits forever
The app doesn't give up by itself on a MeshCore trace. If nothing comes back in half a minute, the packet was lost somewhere. Leave the screen and come back to try again.

### It says No known route yet
The trace is tried directly. If that fails, send an advert or a message to the repeater first so a route is learned.

### There is no Trace key
The contact is a companion, a personal radio. Those don't answer traces.

Source: https://redthoroughbred.github.io/wildcat/how-to/trace-meshcore.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
