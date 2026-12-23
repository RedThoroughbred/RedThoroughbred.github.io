# How do I find a node and see how well I hear it?

On the **Meshtastic** tab, tap **Nodes**. Search by name, ID or hardware, or filter with **All**, **Direct** and **Favorites**. Tap a node for its signal, hops, battery and position.

## Steps
1. On the **Meshtastic** tab, tap **Nodes** under **Manage**.
2. Type in the search box (**Name, ID or hardware**), or tap **Direct** to see only nodes your radio hears with no relay.
3. Tap a node.

What you'll see: The node's page: its name and role, then **Link** with **SNR**, **Hops**, **Batt** and **Heard**. Lower down are **Traceroute**, **Position** (when it shares one) and **Raw**, with **Copy all**.

## What the list tells you
- Signal bars mean your radio hears that node directly. Relayed nodes show how many hops away they are.
- Favourites come first, then the most recently heard.

## The keys on a node's page
Message :: Opens a direct chat with that node.
Trace :: Runs a [traceroute](https://redthoroughbred.github.io/wildcat/how-to/traceroute.html).
Star :: Keeps the node at the top of the list. Stored on your radio.
My Mesh :: Marks the node as one of yours. Stored on the phone.

Under **Safety** at the bottom: **Block**, and **Remove from node database**, which makes your node forget it until it is heard again.

## If it doesn't work
### No nodes here
Your radio hasn't heard anyone yet. Nodes appear as their packets arrive, which can take a while on a quiet mesh.

### A node I blocked is missing
Blocked nodes are hidden from lists, maps and counts. Unblock them under **≡** › **Safety**.

Source: https://redthoroughbred.github.io/wildcat/how-to/find-a-node.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
