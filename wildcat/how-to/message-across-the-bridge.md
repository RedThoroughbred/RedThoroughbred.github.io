# How do I message one person on the other network?

On the bridged channel, start the message with @ and their name: "@MAYA hello". The bridge sends it to that person as a direct message on the other network. Their direct reply comes back to the sender.

## Steps
1. Open the bridged channel's chat, on either network. You don't need to be the one running the bridge.
2. Type @, the person's name, a space, then the message. For example: @MAYA are you on the hill?
3. Send it.

What you'll see: On the phone running the bridge, the line appears in **Relayed** on the **Bridge** screen. The other person gets a direct message.

## How the name is matched
- The name is one word after the @. Capitals don't matter.
- Toward MeshCore it must match a contact's full name or its first word. Toward Meshtastic it must match a node's short or long name.
- If nothing matches, the message is relayed to the channel like any other.

## Replies
When the other person answers the direct message, the bridge sends the answer back to whoever wrote. The bridge remembers who was talking to whom only while Wildcat stays open on the bridging phone.

## If it doesn't work
### It showed up on the channel for everyone
The name didn't match anyone the bridging phone's radios know. Check the spelling against the name in **People**.

Source: https://redthoroughbred.github.io/wildcat/how-to/message-across-the-bridge.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
