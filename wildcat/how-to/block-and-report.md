# How do I block or report someone?

Long-press a message and choose Block with their name, or **Report…**. Blocking hides their messages, stops their notifications and keeps them off the bridge. A report opens an email to the developer that you send yourself.

Messages travel radio to radio with no server, so there is nobody in the middle to moderate. Blocking and filtering happen on your phone.

## Block
1. Long-press a message from the person.
2. Tap the Block item with their name.
3. In the box that asks "Block …?", tap **Block**.

What you'll see: Their messages disappear from Wildcat. You get no notifications from them, and the bridge won't relay them.

You can also block from **People** (the **…** button), from a Meshtastic node's page (**Safety** › **Block**) and from a MeshCore contact's page.

## Report
1. Long-press the message and tap **Report…**.
2. Tap **Report**, or **Report and block**.
3. An email opens, addressed to the developer, with the message, the sender and the time filled in. Add what happened if you like, and send it.

Nothing is sent unless you send it. With no mail app set up, Wildcat shows **No mail app** and a **Copy report** button, so you can paste the report into any mail service.

## Unblock
1. Tap **≡**, then **Safety**.
2. Under **Blocked**, tap **Unblock** beside the person.

## What blocking does on each network
Meshtastic :: Hides the node's messages and notifications, and tells your connected node to ignore it too. Blocked nodes also leave your lists and maps.
MeshCore :: Hides their messages and notifications in Wildcat. Nothing is changed on your node, and they stay in **Contacts**. On a channel the match can be by name, so someone who renames their node may get through.
Reticulum :: New messages from that address are dropped before they are stored. Unblocking doesn't bring those back.

## Good to know
- Blocking is local. The other person isn't told, and other people still see their messages.
- A report goes to the developer of Wildcat, who can't remove anything from a radio network either. For threats or danger, contact your local emergency services.

Source: https://redthoroughbred.github.io/wildcat/how-to/block-and-report.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
