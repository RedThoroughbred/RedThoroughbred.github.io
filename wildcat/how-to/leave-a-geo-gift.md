# How do I leave a Geo Gift?

Open **Play** › **Geo Gifts** › **Leave a gift**. Place the spot on the map, write your message and a teaser, choose how to send it, and tap **Leave it**. Then share the link or QR code.

## Steps
1. Open **Play** and tap **Geo Gifts**. Allow location if iOS asks.
2. Tap **Leave a gift**.
3. Under **The spot**, tap the map where the gift should open, or tap **Use where I'm standing**.
4. Under **The gift**, type your message (up to 140 bytes, about 140 plain letters).
5. Type a teaser they see before it opens, such as *where we met* (up to 40 bytes).
6. Under **How hard**, choose **Opens within** and **Hint area**.
7. Under **Deliver**, choose how to send it.
8. Tap **Leave it**.

What you'll see: A sheet named **Gift left** with a QR code and a **Share link** button. Share it even when you sent over the mesh, in case they were out of range.

## How hard
| Setting | Choices |
| **Opens within** | **Tight (about 30 m)**, **Easy (about 100 m)**, **Loose (about 300 m)** |
| **Hint area** | **Show the exact spot**, **300 m circle**, **1 km circle**, **3 km circle** |

They see the circle, or the spot, and your teaser. The message stays locked until they stand there.

## Ways to send
| Choice | Needs |
| **As a link or QR (no radio)** | Nothing. Send the link any way you like. |
| **Over the mesh to everyone on a channel** | A Meshtastic node. Pick the **Channel**. |
| **Over the mesh to one person** | A Meshtastic node. Pick who under **To**. |
| **MeshCore: everyone on a channel** | A MeshCore node. Message and teaser together must stay under 111 bytes. |

## See if it was opened
1. In **Geo Gifts**, tap **I left**.
2. Tap the gift.

What you'll see: **Opened by** and a name, or **Not opened yet**. You can show the QR code or send the link again from here.

## Good to know
- Only gifts that travelled over the radio report back. A gift opened from a link never shows as opened.
- A gift sent to a whole channel is readable by everyone on that channel who walks there. Use a private channel.
- Swipe a gift in the list to delete your copy. There is no confirmation.
- Don't hide gifts on private land or anywhere unsafe to stand.

## If it doesn't work
### Too long for MeshCore
MeshCore packets are smaller. Shorten the message or the teaser until the counter fits.

### I can't choose a mesh option
No radio is connected for that network. Connect one, or use **As a link or QR (no radio)**.

Source: https://redthoroughbred.github.io/wildcat/how-to/leave-a-geo-gift.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
