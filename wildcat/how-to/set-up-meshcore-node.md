# How do I set up a new MeshCore node?

On the **MeshCore** tab, tap the **Setup** key. Five steps follow: **Radio**, **Name**, **Position**, **Channel** and **Review**. Tap **Apply** at the end and Wildcat sends each change to the node in turn.

Setup never opens by itself. Start it from the **Setup** key, from **Set up this node** under **Manage** (shown while the node needs it), or from **Node settings**.

## Steps
1. On the **MeshCore** tab, tap the **Setup** key.
2. **Radio**. Under **Which mesh are you joining?**, pick the preset your local mesh uses. Wildcat suggests one for your country; **All MeshCore presets** shows the rest. Tap **Next**.
  To leave the radio alone, choose **Keep this node's settings**.
3. **Name**. Type what people should see, 31 bytes at most. Tap **Next**.
4. **Position**. Choose **Share where I am** or **Don't share my position**. Tap **Next**.
5. **Channel**. Choose **Create a private channel** and name it, or **Skip for now**. Tap **Next**.
6. **Review**. Check the four lines. Leave **Send a first advert** on so nodes nearby learn about yours. Tap **Apply**.

What you'll see: The steps tick off one by one, then "<your name> is set up." If you made a channel, its QR code appears with **Copy link** and **Share** so friends can join. Tap **Done**.

Careful: Picking a different preset retunes the node: it stops hearing anyone still on its old settings. On a node whose settings match no preset, Wildcat preselects your country's preset, so check step 2 before you tap **Next**.

## Good to know
- Every MeshCore node that talks to yours must use the same frequency, bandwidth, spreading factor and coding rate. That is what a preset is.
- Setup doesn't change transmit power. That is in [radio settings](https://redthoroughbred.github.io/wildcat/how-to/meshcore-radio-settings.html).
- Some presets also use 2- or 3-byte route hashes. Wildcat can't set that yet; it says so on the Radio step.
- You can run it again any time: **Node settings** › **Run setup again**.

## If it doesn't work
### It says the node didn't confirm it
Each step waits about 8 seconds for the node. Check it is still connected and tap **Try again**. Steps that already went through aren't repeated, and you won't get a second channel.

### Wildcat couldn't get this phone's location
You chose to share your position and the phone has no fix, or Location is off for Wildcat. Allow it, or tap **Back** and choose **Don't share my position**. See [no GPS](https://redthoroughbred.github.io/wildcat/fix/no-gps.html).

### Next is greyed out on the Name step
The name is empty or still the firmware's default. Type one people will recognise.

Source: https://redthoroughbred.github.io/wildcat/how-to/set-up-meshcore-node.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
