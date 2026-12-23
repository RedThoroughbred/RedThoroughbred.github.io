# How do I join or add a Meshtastic channel?

Open **Node settings** and scroll to **Channels**. Tap **New private channel** to make one, or **Import a Wildcat channel link or QR** to join a friend's, then **Apply**.

A channel is a name plus a key. Only radios with the same name and key can read it. A node holds up to 8.

## Make a new private channel
1. On the **Meshtastic** tab, tap **Node settings**.
2. Scroll to **Channels** and tap **New private channel**.
3. Type a name of up to 11 characters and tap **Save**.

What you'll see: **New channel saved.** The channel appears in the list and under **Chats** on the Meshtastic tab. It gets a random 256-bit key, so nobody can read it until you [share it](https://redthoroughbred.github.io/wildcat/how-to/share-meshtastic-channel.html).

## Join a friend's channel
1. Ask them to share the channel from Wildcat as a link or a QR code.
2. On your phone: **Node settings** › **Channels** › **Import a Wildcat channel link or QR**.
3. Tap **Scan QR code** and point at their screen, or tap **Paste** if they sent the link.
4. Check the preview. It says **Adds these channels** or **Replaces all your channels with**, and lists each one.
5. Tap **Apply**.

What you'll see: **Channels saved.**

Careful: Read the preview before you tap **Apply**. A link that says **Replaces all your channels with** removes the channels you have. There is no second confirmation.

Careful: Scan channel codes with the scanner inside Wildcat. The iPhone Camera opens Wildcat but doesn't import the channel.

## If it doesn't work
### It says That isn't a Meshtastic channel link.
Wildcat reads its own links, which start with `wildcat://channel`. Links and QR codes made by other apps aren't read. Ask your friend to share from Wildcat, or add the channel by hand in another app with the name and key.

### New private channel is greyed out
The node already has 8 channels. Remove one first: tap it, then **Remove channel**.

### We both have the channel but hear nothing
Both radios also need the same region and preset. See [messages not delivered](https://redthoroughbred.github.io/wildcat/fix/messages-not-delivered.html).

Source: https://redthoroughbred.github.io/wildcat/how-to/add-meshtastic-channel.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
