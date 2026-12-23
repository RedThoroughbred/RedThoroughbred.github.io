# How do I start Reticulum and get on the air? (beta)

Open the **Reticulum** tab, type **Your name on Reticulum**, and tap **Start Reticulum**. When it says **On air**, tap **Announce** so other people's apps learn your address. Reticulum in Wildcat is a beta.

## Steps
1. [Connect your RNode](https://redthoroughbred.github.io/wildcat/how-to/connect-rnode.html) and [set its radio](https://redthoroughbred.github.io/wildcat/how-to/tune-an-rnode.html). The **Reticulum** tab shows the settings it will transmit on.
2. Open the **Reticulum** tab.
3. Type **Your name on Reticulum**. Other people see it beside your address.
4. Tap **Start Reticulum**.
5. Tap the **Announce** key.

What you'll see: **Starting Python…**, then **Starting Reticulum…**; the first start takes a few seconds. Then **On air**, and **Your address**: 32 letters and digits. Tap it to copy. After you announce, the key reads "Sent" with the time.

## Why announce
Starting announces nothing by itself. An announce tells everyone your links reach your address and name, so they can write to you and their replies find a path. On the radio it is one short packet. Nobody can answer you until you have announced where they can hear it.

## What the beta does and doesn't do
These are the app's own words, under **About this beta**:
- Text messages between two people. No group chats, attachments or voice.
- Keep Wildcat open while you expect messages. With the phone locked or the app closed, messages may not arrive.
- No stamps yet: people who only accept stamped messages can't be written to from this iPhone.
- No propagation nodes yet: a message only gets through while the other end is reachable.
- This phone is an end point: it never relays other people's traffic, and never passes internet traffic onto the radio.
- Your Reticulum identity lives on this phone only. It is not in backups and does not move to a new phone.

## Stop
Tap **Stop** at the top, then confirm. The RNode's radio turns off and the console gets it back. Messages still on their way are marked not delivered.

## If it doesn't work
### This RNode runs firmware … Reticulum needs 1.52 or newer
Update the RNode with `rnodeconf` on a computer. Wildcat doesn't install firmware.

### Set the radio first
The RNode has no radio settings since it last restarted. [Set them](https://redthoroughbred.github.io/wildcat/how-to/tune-an-rnode.html), or disconnect the RNode to use the internet link alone.

### I changed my name and nothing happened
A new name takes effect after you close Wildcat and open it again.

Source: https://redthoroughbred.github.io/wildcat/how-to/start-reticulum.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
