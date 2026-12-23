# Base stations and the Den

A Den is optional: every game works with just phones and nodes. In one tap you can turn a node that stays plugged in into a simple base station. A fuller, computer-based Den exists but its software isn't public yet.

## The one-tap base station
For a node that stays plugged in at home or up high. Connect it, open **Node settings** and tap **Make this node my Den**.

It gets a fixed position (where your phone is now), an hourly position and heartbeat, a relaying role, and store and forward where the board supports it. It restarts once. Full steps: [make a base station](https://redthoroughbred.github.io/wildcat/how-to/base-station.html).

This needs no computer and works today.

## The full Den
A Raspberry Pi or other computer with a node plugged in, running the Wildcat Den software. It listens day and night and adds a week of message history, node lists, coverage maps, Territory and refereed hunts.

Careful: The Den software isn't public yet. The screens for it are in the app (**≡** › **Den (base station)**, **Coverage walk / drive**, **Territory**, **Host on the Den**), but without a Den they stay empty. Nothing else in the app depends on it.

If you do run one: open **≡** › **Den (base station)**, tap **Enter Den address** and type its address and port. The phone must be on the same network, or on the same Tailscale network. Sending messages through the Den also needs its operator password, which is kept in the phone's Keychain. The app connects only to the address you type.

Trouble reaching it: [the Den is offline](https://redthoroughbred.github.io/wildcat/fix/den-offline.html).

Source: https://redthoroughbred.github.io/wildcat/guide/base-station.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
