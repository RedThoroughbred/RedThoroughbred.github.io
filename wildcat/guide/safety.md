# Safety: block, report and filter

Long-press any message to **Block** its sender or **Report…** it. Blocking hides that person on every network. Everything is listed, and can be undone, in **≡** › **Safety**.

## Why it works this way
Messages travel from radio to radio. No company sits in the middle, so nobody can remove a message from the air or ban an account. What the app can do is keep someone off your screen and out of your bridge.

## Block
Long-press a message and choose **Block**. You can also block from **People** or from a node's page.

When you block someone:

- Their messages disappear from the app, on both Meshtastic and MeshCore.
- You get no notifications from them.
- The bridge won't relay their text.
- On Meshtastic, your connected node is told to ignore them too.

Their old messages are hidden, not deleted. Unblocking brings them back.

## Report
Long-press a message and choose **Report…**. The app opens an email with the message filled in. Nothing is sent unless you send it. With no mail app set up, the button copies the report so you can paste it.

**Report and block** does both.

## Word filter
**Hide strong language** is on by default. Slurs and strong swearing in messages you receive show as dots until you tap. Notifications never show them. Turn it off in **≡** › **Safety**. See [hide strong language](https://redthoroughbred.github.io/wildcat/how-to/hide-strong-language.html).

## Unblock
Open **≡** › **Safety**. Everyone you blocked is listed with their network. Tap **Unblock**.

## What blocking can't do
- It doesn't stop the person transmitting. Others still see their messages.
- It works by the sender's radio identity. Someone with a second radio is a new sender.
- A Geo Gift arriving over a bridged channel is relayed without checking the block list.

Step-by-step: [block and report](https://redthoroughbred.github.io/wildcat/how-to/block-and-report.html).

## Your own safety
- A node's position, if you share it, is visible to everyone who hears it. Think before putting a fixed position on your home: see [set a node's position](https://redthoroughbred.github.io/wildcat/how-to/set-node-position.html).
- The default public channels can be read by anyone in range. Use a private channel for anything personal.
- For an emergency, use the phone network or emergency services. A hobby mesh is not a reliable way to call for help.

Source: https://redthoroughbred.github.io/wildcat/guide/safety.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
