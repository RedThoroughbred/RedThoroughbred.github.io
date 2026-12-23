# RNode and Reticulum (beta)

Reticulum is a third network, and in Wildcat Mesh it is marked **beta**. It sends encrypted direct messages through an RNode radio, or through an internet link to a node you choose, while the app is open.

Tip: This part of the app is in beta. It does direct text messages, with the app open. Expect rough edges.

## The pieces
- An **RNode** is a LoRa radio modem. It has no network of its own; it sends what it is given.
- **Reticulum** is the network that runs on top, on your phone.
- **LXMF** is the message format. Other LXMF apps on the same radio settings can exchange messages with you.

## 1. Connect the RNode
Open **≡** › **RNode console** and tap **Find RNodes**. See [connect an RNode](https://redthoroughbred.github.io/wildcat/how-to/connect-rnode.html).

## 2. Set its radio
An RNode forgets its radio settings when it restarts. Set five things in the console: frequency, bandwidth, spreading factor, coding rate and transmit power. The other end must use exactly the same. Use a frequency and power you are allowed to use where you are. See [tune an RNode](https://redthoroughbred.github.io/wildcat/how-to/tune-an-rnode.html).

## 3. Start Reticulum
On the **Reticulum** tab, type your name and tap **Start Reticulum**. It takes a few seconds. While it runs, Reticulum drives the RNode and the console only watches. See [start Reticulum](https://redthoroughbred.github.io/wildcat/how-to/start-reticulum.html).

The RNode needs firmware 1.52 or newer. Older firmware still connects to the console, but Reticulum won't start with it.

## 4. Announce
Nothing is sent until you tap **Announce**. An announce tells everyone your links reach what your address and name are, so they can write to you and their replies can find a path. On the radio it is one short packet.

## 5. Message someone
People appear under **People heard** when their announce reaches you. Tap one, or tap **New** and paste a 32-character address. Your messages show their state in capitals, from **QUEUED** to **DELIVERED**. See [send a Reticulum message](https://redthoroughbred.github.io/wildcat/how-to/send-a-reticulum-message.html).

## The internet link
Instead of, or as well as, an RNode, you can turn on **Internet link** and type the address and port of a Reticulum node: your own computer, or a public one you choose. The app comes with none. Whoever runs that node can see that your phone connects, though not what your messages say. It works while the app is open. See [the internet link](https://redthoroughbred.github.io/wildcat/how-to/reticulum-internet-link.html).

## Limits in this beta
- Direct text messages only.
- The app must be open. iOS closes the internet link in the background.
- People who only accept messages with a stamp can't be reached yet.
- A new name takes effect after you close the app and open it again.

## Stopping
Tap **Stop**. The RNode's radio turns off and the console gets it back. Your address and conversations are kept.

Source: https://redthoroughbred.github.io/wildcat/guide/reticulum.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
