# Practice mode and airtime manners

**Practice** gives you pretend radios and a pretend fox on your phone, so you can try the app with nothing on the air. And when you are on the air: keep it short, because everyone nearby shares one slow channel.

## Practice mode
On **Play**, tap **Practice**. The row shows while no radio is connected. The app starts a pretend Meshtastic radio and a pretend MeshCore radio with made-up nodes, chats and a fox, and opens **Fox Hunt**.

- Tap **Join** to hunt the practice fox. Its code is 4821. It comes to you; you don't need to walk.
- Look around **Messages**, both radio tabs and the maps.
- **Ping now** and traceroutes are off in practice. They need a real node.

The app says it plainly on the radio tab: **Practice: a pretend radio. Nothing goes on the air.**

End it with **End practice** on the **Meshtastic** tab. Real radios stay connected. Full steps: [try it without a radio](https://redthoroughbred.github.io/wildcat/how-to/try-without-a-radio.html).

Careful: With a real Meshtastic node connected, the **Practice** card at the bottom of that tab swaps your node for the pretend one without asking. Afterwards tap **Reconnect the last one**.

Pretend nodes can end up in your Nodedex, and a Daily Fox played in practice uses the day's run.

## Airtime manners
A LoRa mesh is slow on purpose: that is where the range comes from. Every packet you send is time nobody else nearby can use.

- __Keep messages short.__ One thought, one packet.
- __Don't resend__ a message that shows as sent. It went.
- __Ping and trace sparingly.__ The app limits both to one per 30 seconds.
- __Take games and bridges to a private channel.__ A public channel belongs to everyone in range.
- __Use the right region.__ It sets your frequency and power to what is legal where you are.
- __Leave settings you don't understand alone__, hop limit above all. More hops means more repeats of every message you send.
- __Hide foxes and gifts on ground anyone may walk on.__

Source: https://redthoroughbred.github.io/wildcat/guide/practice-and-manners.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
