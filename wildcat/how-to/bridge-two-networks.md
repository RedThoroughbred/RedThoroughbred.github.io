# How do I bridge a channel between Meshtastic and MeshCore?

Connect one node of each kind, open **≡** › **Bridge**, choose a private channel on each side, and turn on **Bridge on**. Your phone relays between them for as long as Wildcat is open and both nodes are connected.

Meshtastic and MeshCore radios can't hear each other. The bridge makes your phone the link: a message that arrives on one channel is sent again on the other.

## Steps
1. Make a private channel on each network, for example WGBRIDGE, and have friends on each side join theirs. See [Meshtastic channels](https://redthoroughbred.github.io/wildcat/how-to/add-meshtastic-channel.html) and [MeshCore channels](https://redthoroughbred.github.io/wildcat/how-to/add-meshcore-channel.html).
2. Connect your Meshtastic node and your MeshCore node.
3. Tap **≡** at the top right, then **Bridge**.
4. Under **Channels**, pick the **Meshtastic** channel and the **MeshCore** channel.
5. Turn on **Bridge on**.

What you'll see: The **Bridge** status key reads **⇄ Live**, and the switch says **Relaying while both nodes are connected**. As messages cross, they appear in the **Relayed** list with a badge for the direction.

## What people on the other side see
Bridged messages carry a tag and the sender's name: "[MT] MAYA: hello" on MeshCore, "[MC] MAYA: hello" on Meshtastic. They are cut to fit one packet: 133 bytes on MeshCore, 200 on Meshtastic, tag and name included.

## The rules
- __Public channels are refused.__ A public channel belongs to everyone nearby: bridging it would push your traffic onto their mesh. They show with "(public)" in the picker and the switch stays off.
- __A MeshCore hashtag channel is not caught by that check__, but anyone who knows its name can read it. Treat it as public and don't bridge it.
- One line every 3 seconds at most, so a busy channel can't flood the other side.
- Text from people you blocked isn't relayed.
- Geo Gifts and their "opened" receipts cross too.
- Reticulum isn't part of the bridge.

## If it doesn't work
### The status says Waiting
One of the two nodes isn't connected. The bridge picks up again when both are.

### The bridge turned itself off
It does that when a chosen channel is gone, renamed or has become public, and says which. Choose the channels again. More: [bridge not live](https://redthoroughbred.github.io/wildcat/fix/bridge-not-live.html).

### Bridge on is greyed out
Pick a channel on both sides first, and make sure neither is public.

Source: https://redthoroughbred.github.io/wildcat/how-to/bridge-two-networks.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
