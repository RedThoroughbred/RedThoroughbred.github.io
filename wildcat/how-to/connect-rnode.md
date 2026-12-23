# How do I connect an RNode?

Open **≡** › **RNode console** and tap **Find RNodes**. The first time, put the RNode in pairing mode, tap it in the list within 35 seconds, and type the 6-digit PIN it gives. Then set its radio under **Radio settings**.

An RNode is a LoRa modem for the Reticulum network. It isn't a Meshtastic or MeshCore radio and can't hear them. Pairing one is the hardest step in the app, because most boards have no screen to show the PIN.

## Steps
1. On the computer the RNode is plugged into, stop anything that is using it. An RNode talks to one host at a time.
2. In Wildcat, tap **≡** at the top right, then **RNode console**.
3. Tap **Find RNodes**. RNodes show under **Found nearby** with names that start with RNode.
4. Put the RNode in pairing mode. With the Reticulum project's `rnodeconf` tool that is `rnodeconf -p` and the port; it prints the PIN. A board with a screen shows the PIN there, and a pairing button does the same job.
5. Within 35 seconds, tap the RNode in Wildcat. iOS asks for the PIN: type the six digits.
6. Wait. The RNode drops the link once right after pairing, and Wildcat reconnects by itself.

What you'll see: **Connecting over Bluetooth…**, **Pairing if needed, asking if it's an RNode…**, **Reading firmware and board…**, **Reading radio settings…**. Then **This radio** shows the name, **Connected · BLE**, the firmware version, and readouts such as **Product**, **Firmware** and **Max power**.

## Next time
A paired phone needs no PIN. Wildcat reconnects when you open it, or tap the **Reconnect** button in the console.

## Then set the radio
An RNode forgets its radio settings every time it restarts. Until they are set, it won't turn its radio on. See [tune an RNode](https://redthoroughbred.github.io/wildcat/how-to/tune-an-rnode.html).

## If it doesn't work
### No RNode yet
RNodes advertise over Bluetooth only when Bluetooth is turned on in their firmware. That is done once with `rnodeconf -b` on a computer.

### Pairing didn't finish.
The 35 seconds ran out, or the PIN was wrong. Put the RNode in pairing mode again and tap it straight away.

### Your iPhone remembers this RNode from before it was flashed
The message gives the cure: in the iPhone's Settings, under Bluetooth, forget that one device, then connect again in Wildcat.

### No answer. Is this an RNode with Bluetooth enabled…
Something else is holding the RNode, usually Reticulum running on the computer. Stop it and try again.

Source: https://redthoroughbred.github.io/wildcat/how-to/connect-rnode.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
