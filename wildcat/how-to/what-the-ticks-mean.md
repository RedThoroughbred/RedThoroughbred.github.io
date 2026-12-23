# What do the ticks and words under my message mean?

A clock is **sending…**. One grey tick, **sent**, means it went out on the air. Two green ticks, **delivered**, mean the other person's radio confirmed it, which only happens for direct messages. A red mark is **not sent**, with the reason.

## Under your own messages
| You see | Meshtastic | MeshCore |
| **sending…** and a clock | Handed to your node, no answer yet | Same |
| **sent**, one tick | A neighbour's radio repeated it | Your node sent it. On a channel, nothing has been heard back yet |
| "heard by 2 repeaters" | not used | Channel messages: your node heard that many repeaters pass it on |
| **no repeater heard it** | not used | Channel messages: 30 seconds passed with no repeat heard |
| **delivered**, two green ticks | Direct messages: the recipient's radio confirmed it | Direct messages: the recipient's radio confirmed it |
| **not sent** and a red mark | Failed, with the reason, and a **Retry** button | Direct messages: gave up after 3 tries, with **Retry** |

On Reticulum the states are written out in capitals: **QUEUED**, **FINDING A PATH**, **SENDING**, **SENT**, **DELIVERED** or **NOT DELIVERED**.

## What none of them mean
No mark means a person read it. **delivered** is one radio telling another "I have it". On a channel there is no delivered at all: a channel has many listeners and none of them confirm.

## Under messages you receive
A row of signal bars and plain words: **direct**, or "2 hops", then **strong signal**, **ok signal** or **weak signal**. On Meshtastic, **through the internet** means it reached your mesh over an internet link, not by radio. A second line in small type gives the numbers: SNR, RSSI, the path, the hop limit. See [read a message's signal](https://redthoroughbred.github.io/wildcat/how-to/read-a-message-s-signal.html).

## Reasons a Meshtastic message fails
The app shows the radio's own reason after **not sent**. The common ones:
No route to that node :: Your node knows no way to reach it.
Nobody acknowledged it :: It went out and nothing came back.
Timed out :: Same idea, after waiting.
The recipient doesn't have this channel :: You wrote on a channel they haven't joined.
The recipient's key isn't known yet :: Your node hasn't heard that node's details yet. Wait for it to be heard, then try again.
Too long for one packet :: Shorten it.
Held back by the radio's airtime limit :: Your region limits how much a radio may transmit per hour. Wait.

Source: https://redthoroughbred.github.io/wildcat/how-to/what-the-ticks-mean.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
