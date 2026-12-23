# Fox Hunt: hide a radio, find it by signal

One person hides a spare Meshtastic node, the fox. Everyone else follows its signal with their own node and phone. The first to reach it and type the code on the box wins.

## What you need
- Every hunter: an iPhone with Wildcat Mesh and a Meshtastic node.
- The host: the same, plus a second node to hide.
- No internet, no base station.

To see how it feels first, [try a practice hunt](https://redthoroughbred.github.io/wildcat/how-to/try-without-a-radio.html) with no radio at all.

## The three roles
| Role | Who | What it does |
| Fox | A spare node in a box | Sits still and answers pings |
| Referee | The host's phone, through the host's node | Answers joins, keeps score, checks the code |
| Hunter | Everyone else | Walks towards the stronger signal |

## Make the fox
Connect the spare node, open **Node settings** and use **Make this node the fox**. It strips the node down to the hunt channel, drops its power to 10 dBm and hides its location. Write a 4-digit code on the box. Full steps: [make a fox](https://redthoroughbred.github.io/wildcat/how-to/make-a-fox.html).

Careful: The app's hunt screens say the fox beacons about once a minute. A fox made this way sends a heartbeat only once an hour. Hunters hear it by tapping **Ping now**.

## Host
Open **Play** › **Fox Hunt** › **Host from this phone**. Pick the fox, enter its code, and choose:

- **How a find counts**: **Code**, **Signal** or **Either**.
- A time limit: **None**, **10**, **20**, **30** or **45** minutes.

Tap **Open the lobby** and show hunters the QR code. When they are all listed, tap **Start the hunt**. Full steps: [host a Fox Hunt](https://redthoroughbred.github.io/wildcat/how-to/host-a-fox-hunt.html).

The lobby has no cancel button; start and then end the hunt to drop it. To play as well, tap **Hunt too, on this phone**.

## Join
Scan the host's QR code and tap **Join the hunt**. That adds the hunt channel to your node and joins in one go. Or type the **Hunt code** and tap **Join**. Full steps: [join a Fox Hunt](https://redthoroughbred.github.io/wildcat/how-to/join-a-fox-hunt.html).

You land on the hunt screen as soon as the host's phone answers, even before the host starts.

## Read the screen
- **Signal**: the big number. Bigger is closer. SNR in dB when the node reports it, otherwise RSSI in dBm.
- **Warmer**, **Colder**, **Steady**: now against 30 seconds ago.
- **Trend**: the last two minutes as a line.
- **Hops**: **direct** or **relayed**. Only direct readings tell you about distance.
- The line of advice underneath, such as *Turn back and try another direction.*
- The radar shows a bearing only when the referee can work one out, which needs your node to share its position. Often it stays on **waiting for referee**.

Tips that work: walk 30 metres before judging a change. Turn slowly on the spot; your body blocks signal, so the strongest direction is usually the way to go. Get out from between buildings.

## Ping
**Ping now** asks the fox to answer, which gives a fresh reading. One ping per 30 seconds: pings cost airtime everyone shares.

## Claim
Tap **Found it**, type the code on the box, tap **Claim the find**. Five wrong codes lock you out of that hunt.

## Scoring
| Place | Points |
| 1st | 100 |
| 2nd | 70 |
| 3rd | 50 |
| After that | 30 |

A bonus is added when the radio backs up the claim: +50 when the fox itself relayed your claim (**RF WITNESSED**), +25 when your node heard the fox strongly just before (**RF ATTESTED**).

The winner is whoever found it first, whatever the points.

## How it ends
The host taps **End hunt**, the time runs out, or every hunter still playing has found the fox. Hunters see **HUNT OVER** or **TIME'S UP**. The ending is one radio message; a hunter who misses it can tap **Leave**.

## Solo hunt
No host, no code. Open **Play** › **Solo hunt**, tap any node and the hunt starts. Your own walk gives the bearing after four readings spread over 15 metres. Tap **Found it** when you get there; the app takes your word. See [solo hunt](https://redthoroughbred.github.io/wildcat/how-to/solo-hunt.html).

On MeshCore the solo game is [Repeater hunt](https://redthoroughbred.github.io/wildcat/how-to/hunt-a-repeater.html).

## Play fair, play safe
- Hide the fox on public ground or your own, where people may walk.
- Watch where you are going, not the screen.
- Use the hunt channel, not the public one, so the game doesn't fill everyone's airtime.

Source: https://redthoroughbred.github.io/wildcat/guide/fox-hunt.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
