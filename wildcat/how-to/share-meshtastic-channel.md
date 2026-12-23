# How do I share a Meshtastic channel with a friend?

In **Node settings**, tap the channel under **Channels**. Show the QR code, or tap **Copy link** or **Share link**. Your friend imports it in Wildcat with **Import a Wildcat channel link or QR**.

## One channel
1. On the **Meshtastic** tab, tap **Node settings** and scroll to **Channels**.
2. Tap the channel. A sheet opens with its name and, under **Add to another node**, a QR code.
3. Let your friend scan the code, or tap **Copy link** or **Share link** and send it.

What you'll see: Their phone shows a preview headed **Adds these channels**. The channel is added next to the ones they already have.

## Every channel at once
1. In **Channels**, tap **Share all channels as QR**.
2. Show the code on the **Your channels** sheet, or tap **Share link**.

Careful: A share-all link replaces the other node's channels with yours. Use it to clone your setup onto a second node of your own, not to invite a friend.

## Good to know
- The links and codes are Wildcat's own (`wildcat://channel`). Friends scan them in Wildcat, at **Node settings** › **Import a Wildcat channel link or QR**. The sheet's own line mentions another app; that app can't read these codes.
- Anyone who has the link has the key. Send it privately.
- To lock people out later, open the channel, turn on **Make a new random key**, tap **Save**, and share it again.

## If it doesn't work
### My friend scanned it with the Camera and nothing was added
The Camera only opens Wildcat. They need the scanner inside the app: **Import a Wildcat channel link or QR** › **Scan QR code**.

Source: https://redthoroughbred.github.io/wildcat/how-to/share-meshtastic-channel.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
