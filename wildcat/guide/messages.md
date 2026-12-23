# Messages and People

**Messages** is one inbox for every network. Chats are grouped by the radio they travel through. Tap one to open it, or tap the pencil for a new message.

## The list
Chats are grouped under each radio. Filter with the row on top: **All**, **MeshCore**, **Meshtastic**, **Reticulum** or **Direct**. Each row has the chat's name, the last message, an unread count and a small line about how the last message arrived, such as its hops and SNR.

A Reticulum group appears once you have a Reticulum conversation, tagged **beta**.

## Channels and direct messages
- A **channel** message goes to everyone who has that channel. On the default public channel, that is everyone in range.
- A **direct message** goes to one person and is encrypted for them.

See [send a first message](https://redthoroughbred.github.io/wildcat/how-to/send-first-message.html) and [send a direct message](https://redthoroughbred.github.io/wildcat/how-to/send-direct-message.html).

## How long can a message be?
Radio packets are small. The box counts bytes as you type; plain letters are one byte each, emoji and accented letters more. A Meshtastic message holds 200 bytes and a MeshCore one 133. Each message is one radio packet. Reticulum messages can be longer, but a long one takes many packets and a long time over LoRa.

## Did it arrive?
Under each of your messages is its state. In short: on a channel, the most you will see is that a neighbour or repeater passed it on, because readers don't confirm. A direct message can show **delivered**, which means the other person's radio confirmed it. [What the ticks mean](https://redthoroughbred.github.io/wildcat/how-to/what-the-ticks-mean.html) has every state.

A failed message says why. On Meshtastic tap **Retry**. See [messages not delivered](https://redthoroughbred.github.io/wildcat/fix/messages-not-delivered.html).

## Long-press a message
| Network | What you can do |
| Meshtastic | Reply, react, copy, see its signal and packet, send again if it failed, report, block |
| MeshCore | Copy, see its signal, send again, report, block |
| Reticulum | Copy, send again if it failed, report, block |

Replies and reactions are Meshtastic only. See [reply and react](https://redthoroughbred.github.io/wildcat/how-to/reply-and-react.html) and [read a message's signal](https://redthoroughbred.github.io/wildcat/how-to/read-a-message-s-signal.html).

## People
Tap the **People** chip at the end of the filter row. It lists everyone heard on Meshtastic and MeshCore, with search, and shows who is on both. From a person you can open a chat or block them. Reticulum people are on the **Reticulum** tab. See [find people](https://redthoroughbred.github.io/wildcat/how-to/find-people.html).

## Across the bridge
When the [bridge](https://redthoroughbred.github.io/wildcat/guide/bridge.html) is on, a bridged channel shows the other network's channel beside its name, and messages from the other side arrive marked [MT] or [MC].

## Notifications
The phone alerts you to new messages while your node is connected. It stays quiet for people you blocked, and never shows a filtered word. See [no notifications](https://redthoroughbred.github.io/wildcat/fix/no-notifications.html).

## Manners
Everyone nearby shares one slow radio channel. Keep messages short, don't repeat a message that showed as sent, and take long conversations to a private channel. More in [airtime manners](https://redthoroughbred.github.io/wildcat/guide/practice-and-manners.html#manners).

Source: https://redthoroughbred.github.io/wildcat/guide/messages.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
