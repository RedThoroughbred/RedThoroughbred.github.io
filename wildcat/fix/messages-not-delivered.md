# Why aren't my messages getting through?

Look at the words under your message. They say how far it got. On a channel, nobody confirms receipt, so **sent** is the most you will see. For a direct message, check range, that the radio settings match, and that the other node is on.

## First, read the status
See [what the ticks mean](https://redthoroughbred.github.io/wildcat/how-to/what-the-ticks-mean.html) for the full list. In short:

| Network | Good | Trouble |
| Meshtastic | **sent** (a neighbour repeated it), **delivered** (the person's node confirmed) | **not sent** and a reason |
| MeshCore | **heard by** a number of repeaters, **delivered** | **no repeater heard it**, **no confirmation after 3 tries** |
| Reticulum | **SENT**, **DELIVERED** | **NOT DELIVERED** |

A channel message is never confirmed by the people who read it. **sent** on a channel is normal.

## Check these in order
1. __Is anyone in range?__ Look at the node list. If nothing was heard for hours, the problem is range, not the message.
2. __Do the radio settings match?__ On Meshtastic: region, preset and frequency slot. On MeshCore: frequency, bandwidth, spreading factor and coding rate. One wrong number and you are on a different channel from everyone.
3. __Are you both on the same channel?__ A private channel needs the same name and key on both nodes.
4. __Is the other node on?__ For a direct message, run a [traceroute](https://redthoroughbred.github.io/wildcat/how-to/traceroute.html) or a [MeshCore trace](https://redthoroughbred.github.io/wildcat/how-to/trace-meshcore.html).
5. __Try again from a better spot.__ Higher and outdoors beats any setting.

## Meshtastic reasons
### No route to that node
No path was found. The node is out of range or off.

### Nobody acknowledged it
Sent, but no neighbour repeated it and the recipient didn't confirm. Often simply nobody in range.

### Timed out
No confirmation came back in time. Tap **Retry**.

### The recipient doesn't have this channel
Their node isn't on the channel you used. Share the channel with them.

### The recipient's key isn't known yet
Direct messages need the other node's key, which arrives when your node hears its node info. Wait until it shows up in **Nodes**, then send again.

### Too long for one packet
Shorten the message.

### Held back by the radio's airtime limit
Your region limits how much a node may transmit per hour, and the node has used its share. Wait, and send less.

### Sending too fast
Wait a few seconds between messages.

### No answer
The message was still waiting when the app closed. Send it again.

### Not sent: your Meshtastic node didn't take it. Try again.
The phone couldn't hand the message to the node. Check the node is connected.

## MeshCore reasons
### no repeater heard it
Channel message: no repeater repeated it within 30 seconds. With no repeater in range this is normal; people close by may still have received it.

### no confirmation after 3 tries
Direct message: the contact didn't confirm. They may be off or out of range.

### your node doesn't know this contact
Add the contact to the node again. See [add a MeshCore contact](https://redthoroughbred.github.io/wildcat/how-to/add-a-meshcore-contact.html).

### your node's send queue is full
Wait a moment and send again.

## Reticulum
A message stays on **FINDING A PATH** until the network knows a route to the address. The other side must have announced itself where your radio or your internet link can hear it. Long-press a failed message and choose **Send again**.

## Send it again
- Meshtastic: tap **Retry** under the message, or long-press and choose **Send again**.
- MeshCore: long-press your message and choose **Send again**.

Source: https://redthoroughbred.github.io/wildcat/fix/messages-not-delivered.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
