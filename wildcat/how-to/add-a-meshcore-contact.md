# How do I get someone into my MeshCore contacts?

Both of you send an advert. On the **MeshCore** tab, tap the **Advert** key. When your node hears the other node's advert, it appears in **Contacts** by itself.

An advert is a short broadcast that says "this node exists", with its name, its public key and, if you share it, its position. MeshCore has no friend requests: nodes learn about each other by hearing adverts.

## Steps
1. On the **MeshCore** tab, tap the **Advert** key. It reads **Sent** for a few seconds.
2. Ask the other person to do the same.
3. Tap **Contacts** under **Manage**. Pull down to refresh.

What you'll see: Their node in the list, with a tag such as **Node** or **Repeater**, and a line like "Direct · strong signal · 1 min ago".

## Two kinds of advert
In **Node settings**, under **Adverts**:
- **Send advert to the whole mesh** floods through every repeater. Use it when you are new or have moved.
- **Send advert to nodes in range only** reaches radios that hear you directly.

The **Advert** key sends the first kind.

## A node tagged Heard only
Your node heard it but didn't save it. Open it and tap **Add to node**, or just message it: that saves it too. To save every node automatically, turn on **Add contacts automatically** in **Node settings**.

## If it doesn't work
### Nobody shows up
Check both radios use the same frequency, bandwidth, spreading factor and coding rate. The **Radio** row on the MeshCore tab shows yours. See [messages not delivered](https://redthoroughbred.github.io/wildcat/fix/messages-not-delivered.html).

### I removed a contact and it came back
That's expected when **Add contacts automatically** is on: it returns the next time its advert is heard. To stop hearing from a person, [block them](https://redthoroughbred.github.io/wildcat/how-to/block-and-report.html).

Source: https://redthoroughbred.github.io/wildcat/how-to/add-a-meshcore-contact.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
