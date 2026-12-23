# How do I check whether my node's firmware is up to date?

Tap **≡**, then **Meshtastic** or **MeshCore** under **Firmware**, and tap **Check for updates**. Wildcat shows the installed version, the latest stable one and a verdict. It does not install firmware.

## Steps
1. Tap **≡** at the top right of any tab.
2. Under **Firmware**, tap **Meshtastic** or **MeshCore**.
3. Tap **Check for updates**.

What you'll see: **Installed** with your node's version, **Latest stable** with the version and date, and a verdict such as **Up to date**. After a check, **Release notes** and **How to update** appear.

## What the check sends
It downloads a public version list from the Wildcat website, only when you tap. Nothing about you or your node is sent. Wildcat never installs firmware.

## Updating
**How to update** lists the official ways for your kind of board and links to the projects' own tools. In short: boards with an nRF52 chip take a file over USB or Bluetooth; ESP32 boards need a computer and the official web flasher. Always pick the file for your exact board.

Careful: Updating over Bluetooth with another app? Close Wildcat first (swipe it away). A node talks to one app at a time.

## If it doesn't work
### No internet connection. Try again when you have one.
The check needs the internet for a moment. Everything else in Wildcat works without it.

### Unknown version
The node didn't report a version Wildcat can read. The latest stable release is still shown.

### The RNode isn't listed
The firmware check covers Meshtastic and MeshCore only.

Source: https://redthoroughbred.github.io/wildcat/how-to/check-firmware.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
