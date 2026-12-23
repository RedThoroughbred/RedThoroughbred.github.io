# Why don't I get notifications for new messages?

Allow notifications for Wildcat Mesh in the iPhone's Settings, and keep your node connected over Bluetooth. The alerts are made on your phone when your node hands it a message, so with no connection there is nothing to alert about.

## Check these in order
1. Open the iPhone's Settings, find Wildcat Mesh, tap Notifications and allow them.
2. Check that a Focus or Do Not Disturb mode isn't hiding them.
3. Check the node is connected: look at the radio pill at the top left of the app.
4. Keep the node within Bluetooth range of the phone.

## When the app asks
The app asks for notification permission the first time a real Meshtastic or MeshCore node connects. If you said no then, it won't ask again; change it in Settings.

## When it stays quiet on purpose
- You are looking at the app (Meshtastic), or at that chat (MeshCore and Reticulum).
- The sender is blocked.
- The message is a reaction, or game traffic such as hunt moves.
- A filtered word is never shown in a notification; the text is masked.

## Good to know
- There is no server and no push service. A message that reached your node while the phone was away shows up in the app when the node next connects, without an alert for each one.
- Whether alerts keep coming with the app closed for a long time depends on iOS keeping the Bluetooth link alive. If you rely on them, open the app now and then.
- If you use only Reticulum, the app may never have asked for permission. Turn notifications on in Settings yourself.

Source: https://redthoroughbred.github.io/wildcat/fix/no-notifications.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
