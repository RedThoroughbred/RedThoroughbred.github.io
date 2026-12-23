# How do I manage a MeshCore repeater from my phone?

Open the repeater from **Contacts**, tap **Admin**, type the **Admin password** and tap **Log in**. You get a status panel and a console. The repeater is reached through your own connected node, never over Bluetooth.

## Steps
1. On the **MeshCore** tab, tap **Contacts** and open the repeater. (It is also under **Heard nearby** and on the map.)
2. Tap the **Admin** key.
3. Type the **Admin password**.
  Leave **Remember on this phone (Keychain)** on if you want it kept in the iPhone's Keychain.
4. Tap **Log in**.

What you'll see: "Waiting for … (can take up to 30 s over several hops)", then **Asking for status…**, then the **Status** panel: a one-line summary such as "Healthy: up 3 d, quiet channel, battery 80%", and the readouts **Uptime**, **Battery**, **Noise**, **Relayed** and **Airtime**. The repeater is also added to [My Mesh](https://redthoroughbred.github.io/wildcat/how-to/my-mesh.html).

## Without the password
Tap **Check status as a guest**. You get the status panel only, if the repeater allows it.

## The console
Below the status. The quick buttons send a command at once: **ver**, **get radio**, **get tx**, **neighbors**, **clock**, **advert** and **powersaving**. Or type any command in the **Command** field. Commands are the same as over USB; the MeshCore project documents them.

Careful: Console commands change a real repeater. A wrong frequency or a restart can take it off the air for everyone who relies on it, and bringing it back may mean a ladder.

**Refresh** re-reads the status. **Log out** ends the session.

## If it doesn't work
### Wrong password, or the repeater said no.
Check the password. If it is right, the repeater may not accept logins from your node.

### The password is longer than 15 characters
MeshCore only sends the first 15 characters of a password, so a longer one can't log in from a phone. The repeater needs a password of 15 characters or fewer.

### It waits and nothing happens
There is no timeout on this screen. If it is still waiting after about half a minute, your node probably can't reach the repeater. Go back, [trace it](https://redthoroughbred.github.io/wildcat/how-to/trace-meshcore.html), and try again from a better spot.

### I typed the wrong password and it was remembered
The password is stored when you tap **Log in**. Type the right one and log in again; it replaces the old one. Or turn the Keychain switch off before logging in.

Source: https://redthoroughbred.github.io/wildcat/how-to/manage-a-repeater.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
