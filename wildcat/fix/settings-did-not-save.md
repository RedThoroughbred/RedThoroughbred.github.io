# Why didn't my node's settings save?

The node didn't confirm the change in time, usually because the Bluetooth link dropped or the node was busy. Reconnect the node, wait until it has finished loading, and save again.

## Do this
1. Check the radio pill at the top left. If the node isn't connected, connect it.
2. Wait for the tab to finish loading the node's settings.
3. Open the setting, change it and save once more.
4. If the app says the node restarts, wait about 20 seconds before you reconnect.

## What the app's messages mean
### The node didn't answer. Try again, or reconnect it.
Meshtastic. The app signs in to the node before each change, and the node didn't reply within a few seconds. Reconnect and repeat.

### Connect your node first.
There is no real node connected. Practice mode can't save node settings.

### The node didn't confirm it. Check it's still connected and try again.
MeshCore. The step named before the colon wasn't confirmed within 8 seconds.

### The node disconnected before…
MeshCore. The link dropped part-way. Reconnect and repeat from the step it names.

### Saved. The node restarts to apply it: reconnect in about 20 seconds.
Not an error. Radio, role and module changes on Meshtastic restart the node. The app normally reconnects by itself.

### Bandwidth must be one LoRa supports
MeshCore radio settings. Use a standard bandwidth and a frequency between 150 and 2500 MHz. See [MeshCore radio settings](https://redthoroughbred.github.io/wildcat/how-to/meshcore-radio-settings.html).

### Every channel slot on this node is full.
Delete a channel you don't use, then add the new one.

## Good to know
- A change that was saved but seems to have no effect usually needs the restart to finish. Give the node half a minute.
- After a region change the node's frequency changes too, so it may stop hearing nodes that were set differently.

Source: https://redthoroughbred.github.io/wildcat/fix/settings-did-not-save.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
