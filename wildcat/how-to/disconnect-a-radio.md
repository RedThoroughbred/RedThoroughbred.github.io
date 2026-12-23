# How do I disconnect or switch to another radio?

On the **Meshtastic** tab, tap **Disconnect** at the top of **This radio** and confirm. On the **MeshCore** tab, tap **Switch**. Then find the other node the usual way.

## Meshtastic
1. Open the **Meshtastic** tab.
2. Tap **Disconnect** at the top of **This radio**, or tap the **Link** key.
3. In **Disconnect from your node?**, tap **Disconnect**.
4. To connect a different node, tap **Find my node** and pick it.

What you'll see: The tab goes back to **No Meshtastic radio connected**, with the last node's details greyed out and a **Reconnect the last one** button.

## MeshCore
1. Open the **MeshCore** tab.
2. Tap **Switch** at the top of **This radio**.
3. Pick another node from the list.

## Good to know
- Your node keeps running; Wildcat just stops listening to it.
- Chats you saved stay readable while the node is disconnected.
- After a manual disconnect, Wildcat stops reconnecting by itself until you connect again.
- Wildcat has no "forget this device" button. To remove the Bluetooth pairing itself, use the iPhone's Settings app, under Bluetooth.

## If it doesn't work
### It reconnected by itself
That happens after a dropped link, not after you tap **Disconnect**. If you want it to stay off, disconnect with the button.

Source: https://redthoroughbred.github.io/wildcat/how-to/disconnect-a-radio.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
