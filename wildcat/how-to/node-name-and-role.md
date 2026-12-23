# How do I change my Meshtastic node's name or role?

Open **Node settings**. Under **Name**, edit the names and tap **Save name**. Under **Role**, pick a role and tap **Save role**; the node restarts.

## Change the name
1. On the **Meshtastic** tab, tap **Node settings**.
2. Under **Name**, edit the long name and the short name (4 characters at most).
3. Tap **Save name**.

What you'll see: **Name saved.** No restart. Other nodes pick the new name up the next time yours announces itself.

## Change the role
1. In **Node settings**, find **Role** and pick one. A line under the picker says what it does.
2. Tap **Save role**.

What you'll see: **Role saved. The node restarts to apply it: reconnect in about 20 seconds.**

## What each role does
Client :: Normal node you carry and message from. Relays when useful.
Client (mute) :: Talks and listens but never relays. Good for a second node near another.
Router :: Infrastructure on a high, fixed spot. Always relays. Not for handhelds.
Repeater :: Relays only, invisible in node lists.
Tracker :: Sends its position often; sleeps otherwise.
Sensor :: Sends telemetry often; sleeps otherwise.
TAK :: For ATAK users.
Client (hidden) :: Only speaks when needed; hides from node lists.
Lost & Found :: Broadcasts its location to help find it.
TAK Tracker :: ATAK tracker.
Router (late) :: Relays after everyone else, to fill gaps.
Client Base :: Home base for your own nodes; relays their traffic first.

Careful: Leave a node you carry on **Client**. A router in a pocket or a car relays badly and uses up airtime everyone shares.

## If it doesn't work
### Save name is greyed out
Nothing changed yet, or the long name is empty.

### My other edits disappeared after saving
Each section saves by itself, and saving one reloads the screen from the node. Save one section before you edit the next.

Source: https://redthoroughbred.github.io/wildcat/how-to/node-name-and-role.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
