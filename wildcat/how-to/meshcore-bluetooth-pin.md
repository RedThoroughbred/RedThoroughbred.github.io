# How do I change my MeshCore node's Bluetooth PIN?

On the **MeshCore** tab, open **Node settings**. Under **This node**, type a number in **New 6-digit Bluetooth PIN** and tap **Set PIN**.

## Steps
1. On the **MeshCore** tab, tap **Node settings** under **Manage**.
2. Under **This node**, tap **New 6-digit Bluetooth PIN** and type six digits. The first digit can't be 0.
3. Tap **Set PIN**.

What you'll see: The field clears. There is no other message.

## Good to know
- The PIN is what your phone asks for when it pairs with the node. Write the new one down: it isn't shown again.
- A node that still uses 123456 can be paired by anyone standing next to it. Change it on a node that lives outdoors.
- Wildcat can't change a Meshtastic node's PIN.

## If it doesn't work
### Set PIN is greyed out
The number must be six digits, from 100000 to 999999.

### I forgot the new PIN
Wildcat can't read it back. A node with a screen shows it when you pair. Otherwise look in the MeshCore project's own documentation for how to reset it on your board.

Source: https://redthoroughbred.github.io/wildcat/how-to/meshcore-bluetooth-pin.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
