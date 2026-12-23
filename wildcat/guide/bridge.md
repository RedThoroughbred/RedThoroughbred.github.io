# The bridge and My Mesh

With a Meshtastic node and a MeshCore node both connected, your phone can relay one channel between them. Open **≡** › **Bridge**, choose a private channel on each side and turn on **Bridge on**.

## What it is
Meshtastic and MeshCore radios can't hear each other. The bridge is your phone standing between your two nodes: a message heard on one channel is typed out again on the other, with a mark and the sender's name.

It works while both nodes are connected and Wildcat Mesh is open.

## Turn it on
1. Connect both nodes.
2. Open **≡** › **Bridge**.
3. Under **Channels**, choose one Meshtastic channel and one MeshCore channel.
4. Turn on **Bridge on**.

The status reads **⇄ Live** when it is relaying, **Waiting** when a node is missing, and **Off** otherwise. Step-by-step: [bridge two networks](https://redthoroughbred.github.io/wildcat/how-to/bridge-two-networks.html).

## Private channels only
The bridge refuses public channels: a Meshtastic channel with no key or the default key, MeshCore's first channel slot, and a MeshCore channel named public. The app explains why: a public channel belongs to everyone nearby, and bridging it would push your traffic onto their mesh.

Careful: A MeshCore hashtag channel is not refused, but anyone can join one by its name. Treat it as public and don't bridge it.

Make a private channel on each side, share each with its group, and bridge those two.

## What a bridged message looks like
- On MeshCore, a Meshtastic message arrives as [MT], the sender's short name, then the text.
- On Meshtastic, a MeshCore message arrives as [MC], the name, then the text.
- Long messages are cut to fit the smaller packet: 133 bytes on MeshCore, 200 on Meshtastic, counting the mark and the name.

## Message one person across
On the bridged channel, start a message with @ and their name, such as *@MAYA hello*. The bridge sends it privately to that person on the other network, and their direct reply comes back to the sender. See [message across the bridge](https://redthoroughbred.github.io/wildcat/how-to/message-across-the-bridge.html).

## Limits worth knowing
- One relayed message every three seconds, to spare airtime. In a busy chat the oldest waiting messages are dropped.
- Text from people you blocked doesn't cross.
- A Geo Gift received on a bridged channel crosses too, and that path doesn't check your block list.
- If a chosen channel is deleted or renamed on the node, the bridge turns itself off and asks you to choose again.
- **Relayed** at the bottom of the screen lists what crossed.

Trouble? See [the bridge isn't relaying](https://redthoroughbred.github.io/wildcat/fix/bridge-not-live.html).

## My Mesh
**My Mesh** is the list of radios that are yours, on both networks: the nodes you connect to, a spare you set up as a fox, a repeater you manage. Open it from **Play** or from **Manage** on either radio tab.

- Mark a node as yours from its page with the **My Mesh** key.
- A repeater you log in to as admin is added by itself.
- Each radio's page shows what it does and gives you the keys that fit it, such as **Trace** or **Admin**.

See [My Mesh](https://redthoroughbred.github.io/wildcat/how-to/my-mesh.html). There is also a [Home Screen widget](https://redthoroughbred.github.io/wildcat/how-to/home-screen-widget.html) with your nodes and the bridge's state.

Source: https://redthoroughbred.github.io/wildcat/guide/bridge.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
