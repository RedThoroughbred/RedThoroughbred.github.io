# How do I use Reticulum over the internet, without an RNode?

On the **Reticulum** tab, turn on **Internet link**, type the address and port of a Reticulum node you choose, and tap **Start Reticulum**. Wildcat comes with no node list and connects only to the one you type.

## Steps
1. Open the **Reticulum** tab. If Reticulum is running, tap **Stop** first.
2. Under **Links**, turn on **Internet link**.
3. Type the node's address, for example node.example.org, and its port. Reticulum nodes often use 4242.
4. Tap **Start Reticulum**.
5. Tap **Announce**.

What you'll see: **Online** when only the internet link is up, or **On air** when an RNode is up as well. The **Internet** key reads **Up**, and the link's card says "Connected. It works while Wildcat is open; iOS closes it in the background."

## Where to find a node
The link **Where to find public nodes (reticulum.network)** under the fields opens the list the Reticulum project keeps. Running your own on a computer at home works too.

## What the node can see
Whoever runs that node can see this phone's internet address and when you are connected. Your messages stay encrypted end to end, so it can't read them.

## Good to know
- The link works only while Wildcat is open.
- Your phone never passes other people's traffic between the internet link and the radio.
- iOS may ask to allow local network access when the node is on your home network.

## If it doesn't work
### That address doesn't look right.
Use a name like node.example.org or numbers like 192.168.1.20. Leave off anything like https://.

### Not connected yet.
Check the address and port, and that the phone is online. Reticulum keeps trying by itself.

### Start Reticulum is greyed out with an RNode connected
A connected RNode always takes part, so its radio has to be set first. Set it, or disconnect the RNode to go internet-only.

Source: https://redthoroughbred.github.io/wildcat/how-to/reticulum-internet-link.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
