# The MeshCore tab and repeaters

The **MeshCore** tab is your companion node's dashboard: who it hears, your contacts and channels, the node's settings, and remote control of repeaters you have the password for.

## How MeshCore differs
On MeshCore, phones' companion nodes don't relay for each other. Fixed **repeaters** do the relaying. Your node learns about others from their **adverts**, short packets that say "I am here, this is my name and key". Someone becomes a contact once your node has their advert.

## This radio
The card has the node's name, the first part of its key, firmware and a plain sentence such as how many nodes it hears and how many are repeaters. Readouts: **Battery**, packets heard, **Nodes**, **Best SNR** and **Last heard**.

Five keys:

| Key | Shows | Does |
| **Link** | BLE | Disconnect question |
| **Setup** | Node, or a warning with **!** | Opens **Set up this node** |
| **Bridge** | The bridge's state | Opens **Bridge** |
| **GPS** | Shared, Private or Off | Opens node settings |
| **Advert** | Send | Sends your advert now |

## Radio
Chips for frequency, bandwidth (BW), spreading factor (SF), coding rate (CR) and power. All four radio numbers must match the radios you want to hear. Tap **What's this?** for a short explanation. See [MeshCore radio settings](https://redthoroughbred.github.io/wildcat/how-to/meshcore-radio-settings.html).

## A new node
A node straight from flashing has a default name, and its radio may not match your area. **Set up this node** walks through a name, the radio preset and whether to share a position. See [set up a MeshCore node](https://redthoroughbred.github.io/wildcat/how-to/set-up-meshcore-node.html).

## Heard nearby and contacts
The list shows up to five contacts, sorted by signal, recent or name, each tagged **Repeater**, **Room server**, **Sensor** or **Node**. If the list is empty, tap **Send advert** so nodes nearby add you, and wait for theirs.

- [Add a contact](https://redthoroughbred.github.io/wildcat/how-to/add-a-meshcore-contact.html)
- [Trace the path to a repeater](https://redthoroughbred.github.io/wildcat/how-to/trace-meshcore.html)
- [See nodes on a map](https://redthoroughbred.github.io/wildcat/how-to/see-nodes-on-a-map.html)

## Chats and channels
The first channel slot is the public one, labelled **Everyone on MeshCore**. Others are private channels, or hashtag channels that anyone can join by name. [Add a channel](https://redthoroughbred.github.io/wildcat/how-to/add-meshcore-channel.html) by creating one, by joining with a link or key, or by hashtag.

Channel messages aren't confirmed by readers. The app shows how many repeaters repeated yours. Direct messages are confirmed by the other node. See [what the ticks mean](https://redthoroughbred.github.io/wildcat/how-to/what-the-ticks-mean.html).

## Manage
| Row | What it is |
| **My Mesh** | The radios you own |
| **Repeater hunt** | Find a real repeater by its signal |
| **Contacts** | Everyone your node knows |
| **Channels** | Create, join, share |
| **Node settings** | Name, radio, power, position, PIN |
| **Bridge** | Relay a channel to Meshtastic |

## Repeaters
A repeater has no screen and no phone Bluetooth. You manage it over the radio from your own node, with its admin password.

1. Open the repeater from your contacts.
2. Log in with the password.
3. Read its status, or change its settings.

Answers can take up to half a minute over several hops. The full steps are in [manage a repeater](https://redthoroughbred.github.io/wildcat/how-to/manage-a-repeater.html).

Careful: Only log in to repeaters that are yours or that you have been given the password for.

## Repeater hunt
A solo game: pick a repeater and find it by signal alone. Pings are limited to one every 20 seconds, and the distance shows only once you are within 150 metres. Many repeaters sit on private property, so hunt your own or ones you are allowed to walk up to. See [hunt a repeater](https://redthoroughbred.github.io/wildcat/how-to/hunt-a-repeater.html).

## The Bluetooth PIN
You can change the node's pairing PIN in **Node settings**. The phone pairs again afterwards. See [change the PIN](https://redthoroughbred.github.io/wildcat/how-to/meshcore-bluetooth-pin.html).

Source: https://redthoroughbred.github.io/wildcat/guide/meshcore.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
