# Why does the Den show as offline?

The Den screen is only for a full Den: a computer with a node, running the Wildcat Den software, which isn't public yet. If you have one, check that your phone is on the same network or Tailscale, and that the address under **Den settings** is right.

## If you don't run a full Den
Nothing is wrong. The app says so itself: **A Den is optional**. Every game works with just phones and nodes. A node set up with *Make this node my Den* is a plain base station and never appears on this screen. See [base station](https://redthoroughbred.github.io/wildcat/how-to/base-station.html).

## If you do
1. Check the computer and the Den software are running.
2. Put the phone on the same Wi-Fi, or connect Tailscale on the phone.
3. Open **≡** › **Den (base station)**, tap **Settings** and check the **Den address**. It looks like 100.x.y.z:5050.
4. If iOS asked to let the app find devices on your local network and you said no, allow it under Settings › Wildcat Mesh.
5. Pull down on the Den screen to refresh.

## What the app's messages mean
### Can't reach the Den. Is Tailscale on, and is the Pi running?
No answer from the address. Work through the list above.

### The Den address isn't a valid URL.
Check for typing mistakes. An address and a port, with no spaces.

### The Den needs the operator password for that. Add it in Den settings.
Reading works without it. Sending a message through the Den needs the operator password.

### The Den isn't reachable. Check Tailscale.
Shown when you start a coverage walk with no Den reachable.

### The games server isn't reachable.
Hosting a hunt on the Den needs its games service as well.

## Good to know
The app connects only to the address you type. Nothing goes anywhere else.

Source: https://redthoroughbred.github.io/wildcat/fix/den-offline.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
