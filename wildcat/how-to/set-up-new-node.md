# How do I set up a brand-new Meshtastic node?

Connect it, tap **Set up this node** on the **Meshtastic** tab, then choose a **Region**, type a long name and a short name, leave **Role** on **Client**, and tap **Set up node**. It restarts once and is ready.

## Steps
1. [Connect the node](https://redthoroughbred.github.io/wildcat/how-to/connect-meshtastic.html).
2. On the **Meshtastic** tab, under **Manage**, tap **Set up this node**. The line under it reads **No region yet: it won't transmit**.
3. Pick your **Region**.
4. Type a long name, the one people see in lists, and a short name of up to 4 characters, shown on maps and small screens.
  Fill in the long name. A short name alone isn't saved.
5. Leave **Role** on **Client**. It is the normal choice for a node you carry.
6. Tap **Set up node**.

What you'll see: **Setup saved. The node restarts to apply it: reconnect in about 20 seconds.** After it reconnects, the **Setup** key reads **Node** and the radio line shows your region, for example 915 MHz.

## The four roles offered here
Client :: Normal node you carry and message from. It relays when that helps.
Client (mute) :: Talks and listens but never relays. For a second node sitting right next to another.
Router :: For a high, fixed spot. Always relays. Not for a handheld.
Tracker :: Sends its position often and sleeps otherwise.

More roles are in **Node settings** under **Role**. See [name and role](https://redthoroughbred.github.io/wildcat/how-to/node-name-and-role.html).

## Then
- [Send a first message](https://redthoroughbred.github.io/wildcat/how-to/send-first-message.html).
- Playing Fox Hunt? Hosts and hunters share a channel called WGHUNT. [Join or add a channel](https://redthoroughbred.github.io/wildcat/how-to/add-meshtastic-channel.html).

## If it doesn't work
### I don't see Set up this node
That row only appears while the node has no region. If it already has one, the row is called **Node settings**.

### The node went away after I tapped Set up node
That is the restart. Give it about 20 seconds. If it doesn't come back, tap **Reconnect the last one**.

Source: https://redthoroughbred.github.io/wildcat/how-to/set-up-new-node.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
