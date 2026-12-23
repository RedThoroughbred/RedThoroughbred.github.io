# How do I set the region on a Meshtastic node?

On a new node, open the **Meshtastic** tab and tap **Set up this node**, pick your **Region**, and tap **Set up node**. To change it later, open **Node settings**, change **Region** under **Radio**, and tap **Save radio settings**. The node restarts either way.

The region is the frequency band and power your country allows. A node with no region stays silent: it listens, but it won't send. Use the region you are actually in.

## On a new node
1. Connect the node. The **Setup** key at the top reads **Region!** and the tab says **No region set: this node won't transmit until you pick one.**
2. Under **Manage**, tap **Set up this node**.
3. In the **Set up this node** section, tap **Region** and pick yours, for example **United States (915 MHz)** or **Europe 868 MHz**.
  Wildcat preselects one from your iPhone's region when it recognises it. Check it before you go on.
4. Tap **Set up node**.

What you'll see: **Signing in to the node…**, then **Sending setup…**, then **Setup saved. The node restarts to apply it: reconnect in about 20 seconds.** Wildcat normally reconnects by itself.

## Change it later
1. Open the **Meshtastic** tab and tap **Node settings** under **Manage**.
2. In the **Radio** section, tap **Region** and pick the new one.
3. Tap **Save radio settings**.

Careful: Every node on a mesh needs the same region and preset. Change the region and you stop hearing nodes that are still on the old one.

## If it doesn't work
### Set up node is greyed out
No region is selected yet. Pick one first.

### It says The node didn't answer. Try again, or reconnect it.
The node did not reply within a few seconds. Go back, check it still shows as connected, and try again. More: [Settings didn't save](https://redthoroughbred.github.io/wildcat/fix/settings-did-not-save.html).

### I picked the wrong one
Change it again with the steps under "Change it later". Nothing is locked.

Source: https://redthoroughbred.github.io/wildcat/how-to/set-region.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
