# How do I hunt a MeshCore repeater by its signal?

Open **Play** and tap **Repeater hunt**, pick a repeater under **Pick a fox**, and walk. The scope shows its signal with **WARMER** or **COLDER**. Standing within 40 m counts as found, or tap **Found** yourself.

## Steps
1. Open the **Play** tab and tap **Repeater hunt**. (It is also under **Manage** on the MeshCore tab.)
2. Under **Pick a fox**, tap a repeater or room server. Wildcat pings it at once.
3. Walk. Every packet the repeater transmits moves the scope: its adverts, the traffic it relays, and answers to your pings.
4. Tap **Ping now** when you want a fresh reading. One ping every 20 seconds.
5. When you are there, tap **Found**. Tap **End** to stop.

What you'll see: The scope reads **LISTENING** until the repeater is heard, then a number in dBm, the SNR, and a chip: **FIRST**, **WARMER**, **COLDER** or **STEADY**. Warmer or colder means a change of 3 dB or more since the last reading. At the end, a **FOUND IT** card with the best signal and the number of readings.

## Distance
If the repeater shares its position, a line reads "Keep going: distance shows once you're within 150 m." Inside 150 m it shows the distance. Inside 40 m the hunt counts as found by itself.

Careful: Only hunt repeaters you're allowed to walk up to: many sit on private property. Hide your own somewhere public and let friends hunt it.

## If it doesn't work
### No repeaters heard yet
Wait for their adverts, or tap **Send advert** so they answer.

### Ping (wait) won't change back
You pinged in the last 20 seconds. The key frees up with the next reading.

### The scope never leaves LISTENING
Your node isn't hearing that repeater directly from here. Move, or pick one with a stronger signal in **Heard nearby**.

Source: https://redthoroughbred.github.io/wildcat/how-to/hunt-a-repeater.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
