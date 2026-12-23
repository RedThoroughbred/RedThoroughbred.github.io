# How do I send a direct message to one person?

On the **Messages** tab, tap the pencil button, then the person. Or open their node or contact page and tap **Message**. A direct message shows **delivered** when the other person's radio confirms it.

## Steps
1. Open the **Messages** tab and tap the pencil button at the top (**New message**).
2. Pick the person. MeshCore contacts come first, then every Meshtastic node your radio has heard. Use the search field if the list is long.
3. Type and send.

What you'll see: **sending…**, then **sent**, then **delivered** with two green ticks and the time it took, for example "delivered 1.8 s".

## Other ways in
- **People** on the Messages tab: tap the **Meshtastic** or **MeshCore** button on a person's card.
- A Meshtastic node's page: the **Message** key.
- A MeshCore contact's page: the **Message** key.
- A pin on a map: **Message** on its card.

## What is different on each network
Meshtastic :: **sent** means a neighbour repeated it. **delivered** means the recipient's radio confirmed it.
MeshCore :: The first message floods out through every repeater; later ones follow the learned route. Wildcat's node tries up to 3 times by itself and shows "try 2" while it does. Before the last try it forgets the route and floods again.

## If it doesn't work
### no confirmation after 3 tries
The other radio never confirmed it. They may be off or out of reach. Tap **Retry** under the message. A late confirmation still turns it to delivered.

### not sent · No route to that node
Your Meshtastic node couldn't find a way there. Check when the node was last heard in **Nodes**.

### The person isn't in the New message list
Your radio hasn't heard them yet, or you blocked them. On MeshCore, [swap adverts](https://redthoroughbred.github.io/wildcat/how-to/add-a-meshcore-contact.html) first.

Source: https://redthoroughbred.github.io/wildcat/how-to/send-direct-message.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
