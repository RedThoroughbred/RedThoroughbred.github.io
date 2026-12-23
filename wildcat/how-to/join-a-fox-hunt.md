# How do I join a Fox Hunt?

Scan the host's QR code with the iPhone Camera and tap **Join the hunt**. Or open **Play**, tap **Fox Hunt**, type the **Hunt code** and tap **Join**. Then walk towards the stronger signal.

## Join with the host's QR code
1. Connect your Meshtastic node first.
2. Point the iPhone Camera at the host's QR code and open the link. Or in the app: **Play** › **Fox Hunt** › **Scan a host's QR**.
3. A sheet named **Fox Hunt invite** shows the hunt code, who hosts and which node is the fox.
4. Tap **Join the hunt**.

What you'll see: **Adding WGHUNT to your node…** if your node doesn't have the hunt channel yet, then **Joining FOX7…** (with your host's code), then the hunt screen. The channel is added next to your others; nothing is removed.

## Join with a code
1. Open **Play** and tap **Fox Hunt**.
2. Type the host's code under **Hunt code**.
3. Type a short name under **Your name** (up to 10 letters or digits). Leave it empty to use your node's short name.
4. Tap **Join**.

What you'll see: **Waiting for the referee…** and then the hunt screen. It opens as soon as the host's phone answers, even if the host hasn't started the hunt yet. If nothing answers in 45 seconds the app says so.

Tip: Not sure of the code? Tap **Ask the host**. If a hunt is in range, its code fills in for you.

## Hunt
1. Walk, and watch the **Signal** panel. A bigger number is closer.
2. Read the word beside it: **Warmer**, **Colder** or **Steady**. It compares now with 30 seconds ago.
3. Tap **Ping now** to ask the fox for a fresh reading. One ping every 30 seconds.
4. When the app says **Very close.**, look for the box.

## Claim the find
1. Tap **Found it**.
2. Type the 4-digit code written on the fox.
3. Tap **Claim the find**.

What you'll see: A **FOUND IT** card with your place, your points and the minutes it took. When the hunt ends you see **HUNT OVER** or **TIME'S UP** and who won.

## Good to know
- The first hunter to find the fox wins. Points are 100, 70, 50, then 30 for everyone after, plus a bonus when the radio itself backs up your claim.
- You get five tries at the code. After that you are locked out of that hunt.
- The screen says the fox **beacons about once a minute**. A fox made in Wildcat Mesh only speaks up once an hour by itself, so use **Ping now**.
- The radar often stays on **waiting for referee**. It needs your node to share its position with the host's node, which many nodes don't.
- **Ticks** turns on taps that speed up as you get closer. **Leave** takes you off the board; you can join again with the code.

## If it doesn't work
### No answer from the hunt. Check the code and that you're in range of the host, then try again.
The host's phone didn't reply in 45 seconds. Move nearer the host, check the code, and make sure both nodes have the hunt channel. See [the invite isn't arriving](https://redthoroughbred.github.io/wildcat/fix/game-invite-not-arriving.html).

### No WGHUNT channel on your node: moves go out on the primary channel.
You can still tap **Join**, but the host will only hear you if they listen on the same primary channel. Better: scan the host's QR code, which adds the channel.

### Which node is the fox?
Your node hasn't heard the fox yet, so the app can't match the name. Pick it from the list, or wait.

### Wrong code
Check the digits on the box. The count of tries used is shown each time.

Source: https://redthoroughbred.github.io/wildcat/how-to/join-a-fox-hunt.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
