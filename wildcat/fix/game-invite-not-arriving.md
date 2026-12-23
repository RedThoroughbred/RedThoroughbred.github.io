# Why isn't my Fox Hunt invite or join getting through?

Joining is a radio message from your node to the host's node, so both must be connected, on the hunt channel and in range. Connect your Meshtastic node first, then scan the host's QR code again: it adds the channel and joins in one tap.

## Check these in order
1. __Is your Meshtastic node connected?__ With no node, **Join the hunt** is greyed out and the invite says: *Needs a Meshtastic node: connect it on the Meshtastic tab, then come back to this invite.*
2. __Is the host's lobby open?__ The host must have tapped **Open the lobby** and still have their node connected.
3. __Are you near the host?__ For the first join, stand within easy radio range.
4. __Do you have the hunt channel?__ Scan the host's QR code: it adds the channel. Typing the code alone doesn't.
5. __Is the code right?__ On **Fox Hunt**, tap **Ask the host**. If a hunt is in range its code fills in by itself.
6. __Wait and try once more.__ Radio is slow. The app waits 45 seconds for an answer.

## For the host
- Check your node is connected: your phone answers hunters through it.
- Keep Wildcat Mesh open. If your phone is locked in a pocket, joins may go unanswered.
- Hunters who can't scan can send the words WG JOIN and your hunt code on the hunt channel from any Meshtastic chat.

## What the app's messages mean
### No answer from the hunt. Check the code and that you're in range of the host, then try again.
Nothing came back in 45 seconds. Work through the list above.

### No hunt is running.
**Ask the host** got no reply. No host is in range on your channels.

### No hunt with that code is running.
A host answered, but not for that code. Check it with the host.

### That hunt is over.
The host ended it. Ask for the new code.

### Connect your node first.
Shown as a red banner when you tap **Join the hunt** with no node connected.

### The node didn't answer. Try again, or reconnect it.
Adding the hunt channel to your node failed. Reconnect the node and scan again.

## The QR code did nothing
- A __hunt invite__ (from the host's lobby) opens with the iPhone Camera or with **Scan a host's QR**.
- A **hunt channel** code (from the *Make this node the fox* screen) is different. The iPhone Camera opens the app but adds nothing. Scan that one in **Node settings** with **Import a Wildcat channel link or QR**.

Source: https://redthoroughbred.github.io/wildcat/fix/game-invite-not-arriving.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
