# How do I send a message on Reticulum? (beta)

On the **Reticulum** tab, tap a person under **People heard**, or tap **New** and paste their address (32 letters and digits). Type and send. Under your message you see **SENT**, then **DELIVERED** when their device confirms it.

## Steps
1. [Start Reticulum](https://redthoroughbred.github.io/wildcat/how-to/start-reticulum.html) and tap **Announce**.
2. Under **People heard**, tap the person. They appear there when their announce reaches you.
  Or tap **New**, paste their address, and tap **Open chat**.
3. Type in the **Message** field and tap the send button.

What you'll see: Under your message, in capitals: **QUEUED**, **FINDING A PATH**, **SENDING**, **SENT**, then **DELIVERED** with a green tick. The top of the chat shows their address and "End-to-end encrypted by Reticulum."

## Good to know
- Keep messages short. Past 280 bytes the app warns that a long message takes many packets and a long time over LoRa. The hard limit is 2000 bytes.
- Ask the other person to announce if you have never heard them. A message can only reach them once their announce has reached this phone.
- Your own address is on the Reticulum tab under **Your address**. Tap it to copy and send it to people.
- Reticulum chats are also listed on the **Messages** tab, in their own group.

## If it doesn't work
### NOT DELIVERED: No path
They haven't announced where this phone can hear them. Ask them to announce, then long-press the message and tap **Send again**.

### They only accept messages with a stamp.
Wildcat on iPhone can't make stamps yet. The other person can turn the stamp requirement off in their app, if they choose to.

### No answer from their end.
They may be out of range or switched off. There is no store-and-forward in this beta: a message only gets through while the other end is reachable.

### That isn't a Reticulum address yet
An address needs exactly 32 characters from 0 to 9 and a to f.

Source: https://redthoroughbred.github.io/wildcat/how-to/send-a-reticulum-message.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
