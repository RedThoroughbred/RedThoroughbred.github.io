# How do I create or join a MeshCore channel?

On the **MeshCore** tab, tap **Channels**, then **Add a channel**. Choose **Create** for a new private channel, **Join** to paste a link or a 32-digit key or scan a QR code, or **#Hashtag** for a public hashtag channel.

## Create a private channel
1. On the **MeshCore** tab, tap **Channels** under **Manage**.
2. Tap **Add a channel**. The sheet opens on **Create**.
3. Type a **Channel name** (31 bytes at most) and tap **Create channel**.

What you'll see: The sheet closes and the channel is in the list as **Private channel**, with its slot number. It has a fresh random 128-bit key that only your node knows until you share it.

## Join someone's channel
1. **Channels** › **Add a channel** › **Join**.
2. Tap **Scan QR** and point at their code, or tap **Paste** if they sent a link or a key.
  A key is 32 hex digits. A link starts with `meshcore://channel/add`.
3. Check the **Channel name** and tap **Join channel**.

## Join a hashtag channel
1. **Channels** › **Add a channel** › **#Hashtag**.
2. Type one word, for example hiking. Wildcat adds the # for you.
3. Tap **Join channel**.

Careful: A hashtag channel isn't private. Its key comes from its name, so anyone who types the same #name, with the same capitals, can read it.

## Share a channel
1. In **Channels**, tap the channel.
2. Under **Share**, show the QR code, or tap **Copy link**, **Share link** or **Copy key**.

Anyone with the code can read the channel. The public channel in slot 0 has nothing to share: everyone has it already.

## Rename or delete
On the channel's page, under **Manage**: **Rename channel** (private channels only; the key stays the same) and **Delete channel**.

## If it doesn't work
### That isn't a MeshCore channel link or a 32-digit hex key.
The pasted text is something else. Ask for the link or the key again. Tapping a `meshcore://` link in Messages or Mail doesn't open Wildcat: copy it and use **Paste**.

### Every channel slot on this node is full.
Delete a channel you no longer use, then add the new one.

### It says to use the #Hashtag tab
A name that starts with # is a hashtag channel. Use the **#Hashtag** tab for those.

Source: https://redthoroughbred.github.io/wildcat/how-to/add-meshcore-channel.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
