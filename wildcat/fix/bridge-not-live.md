# Why isn't the bridge relaying messages?

The bridge works only while both a Meshtastic and a MeshCore node are connected and the app is open. It also refuses public channels. Reconnect both radios, open **≡** › **Bridge**, and choose two private channels again.

## Check these in order
1. __Both radios connected?__ Look at the radio pill at the top left. Both lights should be lit.
2. __App open?__ The bridge is your phone. Keep Wildcat Mesh open; whether it keeps relaying with the phone locked hasn't been confirmed, so don't count on it.
3. __Bridge turned on?__ Open **≡** › **Bridge** and check that **Bridge on** is on. The status should read **⇄ Live**, not **Waiting** or **Off**.
4. __Private channels on both sides?__ The bridge refuses a Meshtastic channel with no key or the default key, MeshCore's first channel slot, and any MeshCore channel named public.
5. __Do the channels still exist?__ If a chosen channel was deleted or changed on the node, the bridge turns itself off and asks you to choose the channels again.

## What does and doesn't cross
- Text on the two chosen channels crosses, marked [MT] or [MC] with the sender's name in front.
- Text from people you blocked doesn't cross.
- Direct messages you type don't cross. To reach one person on the other side, start a channel message with @ and their name.
- A message that already carries a [MT] or [MC] mark is never relayed again.
- Long messages are cut to fit: 133 bytes going to MeshCore, 200 going to Meshtastic, counting the mark and name.
- One message every 3 seconds. In a busy chat the oldest waiting ones are dropped.

## What the app's messages mean
### The Meshtastic channel isn't on this node. Choose the channels again.
The channel you chose was deleted or renamed. Open **Bridge** and pick it again. The same message exists for the MeshCore side.

### The MeshCore channel is public, so the bridge is off.
The chosen channel is, or became, a public one. Pick a private channel. The same message exists for the Meshtastic side.

## Still nothing
Open **≡** › **Radio log**. The log has a line for everything the bridge relays or skips, with the reason. See [the radio log](https://redthoroughbred.github.io/wildcat/how-to/radio-log.html).

## Why public channels are refused
A bridge repeats everything it hears onto another network. On a public channel that would fill other people's airtime with traffic they didn't ask for. Make a private channel on each side and share it with your group.

Source: https://redthoroughbred.github.io/wildcat/fix/bridge-not-live.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
