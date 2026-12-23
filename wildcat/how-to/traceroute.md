# How do I trace the route to a Meshtastic node?

Open the node's page from **Nodes** and tap **Trace**, or **Trace the route** under **Traceroute**. The answer shows each hop out and back with its signal in dB.

## Steps
1. On the **Meshtastic** tab, tap **Nodes** under **Manage** (or **All nodes** under **Heard nearby**).
2. Tap the node you want to reach. Search by name, ID or hardware if the list is long.
3. Tap the **Trace** key at the top, or scroll to **Traceroute** and tap **Trace the route**.

What you'll see: **Waiting for the answer (up to a minute)…**, then two lists. **Out** runs from you through each relay to the node, with the dB each one heard. **Back** is the way the answer returned, when the node reports it. A hop with an unknown signal shows a question mark.

## Reading it
- Above 0 dB is a comfortable link. Below about −10 dB is at the edge.
- Out and back can differ. Radio links aren't always equal in both directions.
- The weakest hop is the one to fix: move that node, or add one between.

## Good to know
- One trace every 30 seconds, across all nodes. The buttons are greyed out until then. A trace costs airtime that everyone shares.
- The app waits 60 seconds for an answer.

## If it doesn't work
### No answer. It may be out of range, asleep, or the path is busy.
That is the app's message after a minute with no reply. Check the node's **Heard** time: if it was hours ago, it may be off. Try again later, or from higher ground.

### The Trace key is greyed out
You traced in the last 30 seconds, or you are in Practice mode, where tracing is off.

Source: https://redthoroughbred.github.io/wildcat/how-to/traceroute.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
