# How do I map where my mesh reaches?

A coverage walk needs a paired Den base station. With one, open **Play** › **Explore** › **Coverage walk / drive**, pick a **Channel** and an interval, and tap **Start walk**. Keep the app open while you walk.

Careful: This one needs a full Den: a computer with a node, running the Wildcat Den software. That software isn't public yet, so most people can't do a coverage walk today. For a quick range check without a Den, use [traceroute](https://redthoroughbred.github.io/wildcat/how-to/traceroute.html).

## Steps
1. Connect your Meshtastic node and make sure the Den is reachable.
2. Open **Play**, tap **Explore**, then **Coverage walk / drive**.
3. Pick a **Channel** that both your node and the Den have. A private one is kinder to your neighbours.
4. Pick how often to send under **Every**: **5 min**, **10 min** or **15 min**.
5. Tap **Start walk**. Allow location if iOS asks, then tap it again.
6. Walk, carrying the node. Keep Wildcat Mesh open; logging pauses when the phone locks.
7. Tap **Stop walk** when you are done.

What you'll see: Marks on the map where you stood for each beacon: **strong**, **ok**, **weak** or **dead**. Circles mean the Den heard you; triangles mean you heard the Den.

## Good to know
- Each beacon carries no location. The phone pins the Den's answer to where you were.
- A beacon the Den doesn't answer within 45 seconds is marked dead.
- The title says walk or drive, but there is one mode. In a car, the long interval means few points.
- Saved walks are under the list button. Open one and share it to get a CSV file.
- Walks fill in **Territory** and most **Achievements**.

## If it doesn't work
### The Den isn't reachable. Check Tailscale.
The app can't reach the Den's address, or none is set. See [base station](https://redthoroughbred.github.io/wildcat/how-to/base-station.html).

### Needs a Meshtastic node
Connect it on the **Meshtastic** tab. It sends the beacons the Den listens for.

### Waiting for a good GPS fix…
Go outside and wait. See [no GPS](https://redthoroughbred.github.io/wildcat/fix/no-gps.html).

### Your node disconnected. Beacons paused.
Bring the node back in Bluetooth range. The walk carries on when it reconnects.

Source: https://redthoroughbred.github.io/wildcat/how-to/coverage-walk.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
