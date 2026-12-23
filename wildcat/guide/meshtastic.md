# The Meshtastic tab

The **Meshtastic** tab is your node's dashboard: how it is doing, what it hears, its channels, and every setting you would otherwise need a computer for.

## This radio
The card on top has the node's name and role, its ID and firmware, and one sentence in plain words: for example that it is hearing six nodes, two of them direct, or that the channel is busy. Below are readouts for **Battery**, **Channel use**, **Best SNR**, **Uptime** and **Heard**.

Four keys sit under it:

| Key | Shows | Opens |
| **Link** | BLE | The disconnect question |
| **Setup** | Node, or a red **Region!** | **Node settings** |
| **Bridge** | The bridge's state | **Bridge** |
| **GPS** | Fixed, On, Off or None | **Node settings** |

## Radio
A row of chips: frequency band, preset, slot, hop limit and power. Underneath is a reminder that every node nearby needs the same region and preset. If the region is missing it says: **No region set: this node won't transmit until you pick one.**

Region first, always: [set the region](https://redthoroughbred.github.io/wildcat/how-to/set-region.html). The rest is in [radio settings](https://redthoroughbred.github.io/wildcat/how-to/meshtastic-radio-settings.html).

## Heard nearby
The five nodes heard most recently, with **Direct** or the number of hops, a signal grade and how long ago. **All nodes** opens the full list, where you can search and filter. **Map** shows the ones that share a position.

Tap any node for its page. There you can message it, [trace the route](https://redthoroughbred.github.io/wildcat/how-to/traceroute.html), star it, add it to **My Mesh**, block it, or remove it from the node's list. See [find a node](https://redthoroughbred.github.io/wildcat/how-to/find-a-node.html).

## Chats
Your node's channels, up to eight, then direct threads. Each channel row says what kind it is:

- **Default key · public: everyone on Meshtastic** can read it.
- **Private key · only radios with it can read it.**
- **No key · sent in the clear.**

## Channels and keys
A channel is a name and a key. Everyone with the same pair can read each other. Your node holds one primary channel and up to seven more.

- [Add a channel](https://redthoroughbred.github.io/wildcat/how-to/add-meshtastic-channel.html) by scanning a Wildcat Mesh code inside the app, or by typing a name and making a key.
- [Share a channel](https://redthoroughbred.github.io/wildcat/how-to/share-meshtastic-channel.html) with a QR code or link.

Careful: The app reads and makes its own channel codes only. A channel link or QR code made by another Meshtastic app isn't accepted; the app says **That isn't a Meshtastic channel link.** And scan channel codes with the scanner in **Node settings**, not with the iPhone Camera.

## Manage
| Row | What it is |
| **My Mesh** | The radios you own |
| **Solo hunt** | Hunt any node by its signal |
| **Nodes** | Everything your node knows |
| **Node settings** | Name, radio, role, channels. Reads **Set up this node** while no region is set |
| **Bridge** | Relay a channel to MeshCore |
| **RNode console** | For Reticulum radios |

## Node settings
Changes are sent to the node over Bluetooth. The app signs in to the node first, sends the change and tells you when it is saved. Radio and role changes restart the node; wait about 20 seconds.

- [Name and role](https://redthoroughbred.github.io/wildcat/how-to/node-name-and-role.html)
- [Position](https://redthoroughbred.github.io/wildcat/how-to/set-node-position.html)
- [Radio settings](https://redthoroughbred.github.io/wildcat/how-to/meshtastic-radio-settings.html)
- [Firmware check](https://redthoroughbred.github.io/wildcat/how-to/check-firmware.html)
- **One tap**: [make this node the fox](https://redthoroughbred.github.io/wildcat/how-to/make-a-fox.html) or [a base station](https://redthoroughbred.github.io/wildcat/how-to/base-station.html)

If a change doesn't stick, see [settings did not save](https://redthoroughbred.github.io/wildcat/fix/settings-did-not-save.html).

## Firmware
The app can tell you whether your node's firmware is the latest stable release, and how to update it. It doesn't install firmware itself.

Source: https://redthoroughbred.github.io/wildcat/guide/meshtastic.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
