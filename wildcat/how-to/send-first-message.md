# How do I send my first message?

Open **Messages**, tap a channel, type in the **Message** field and tap the send arrow. Under your message, **sent** means it went out on the air. On a channel, nobody's phone confirms reading it.

## Steps
1. Open the **Messages** tab. Chats are grouped by the radio they travel through: blue is MeshCore, amber is Meshtastic, purple is Reticulum.
2. Tap a channel. On a new Meshtastic node that is the primary channel; on MeshCore it is the public one.
3. Type in the **Message** field. The line above it says where it goes, for example "Sending to LongFast through" and your node's name.
4. Tap the round arrow button.

What you'll see: Your message on the right with a small line under it: **sending…** with a clock, then **sent** with one tick. On a MeshCore channel it then changes to "heard by 2 repeaters", or **no repeater heard it** after 30 seconds.

## How long can it be?
Each message is one radio packet: 200 bytes at most on Meshtastic, 133 on MeshCore. A counter appears as you get close, and the send button greys out past the limit. Plain letters are one byte each; emoji and accented letters take more.

## Who can read it?
Everyone whose radio has that channel and its key. The default channels are public: treat them like a town square. For a private chat, make a [Meshtastic channel](https://redthoroughbred.github.io/wildcat/how-to/add-meshtastic-channel.html) or a [MeshCore channel](https://redthoroughbred.github.io/wildcat/how-to/add-meshcore-channel.html), or send a [direct message](https://redthoroughbred.github.io/wildcat/how-to/send-direct-message.html).

## If it doesn't work
### There is no Message field
The node isn't connected. The chat shows **Needs a Meshtastic node** or **Needs a MeshCore node** with a button to go and connect.

### Not sent: your Meshtastic node didn't take it. Try again.
The node refused the message, often because it dropped off Bluetooth for a moment. Send it again.

### It says sent but nobody answers
On a channel, **sent** means a neighbour's radio repeated it (Meshtastic) or your node sent it (MeshCore). It doesn't mean a person read it. See [what the ticks mean](https://redthoroughbred.github.io/wildcat/how-to/what-the-ticks-mean.html) and [messages not delivered](https://redthoroughbred.github.io/wildcat/fix/messages-not-delivered.html).

Source: https://redthoroughbred.github.io/wildcat/how-to/send-first-message.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
