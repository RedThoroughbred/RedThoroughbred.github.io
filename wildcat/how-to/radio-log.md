# How do I see what my radios are doing?

Tap **≡** at the top right and choose **Radio log**. The newest line is on top. Tap **Copy all** to paste it into an email or a note.

## Steps
1. Tap **≡** at the top right of any tab.
2. Tap **Radio log**.
3. Read from the top: newest first.
4. Tap **Copy all** to copy every line.

What you'll see: Lines marked **>** for sent, **<** for received and **#** for a note. Meshtastic connection steps start with BLE.

## Keep raw packets
1. Tap **≡**.
2. Under **Developer**, turn on **Keep raw packets**.

From then on, new messages keep their bytes, so a message's packet view can show them. Saved messages get bigger. It is off by default.

## Good to know
- The log holds the last 300 lines and is not saved when the app closes.
- Some error messages say to look in the *Log tab*. They mean this screen.
- The log can hold node names and message details. Read it before you paste it anywhere public.

## If it doesn't work
### Nothing logged yet
Nothing has happened since the app opened. Connect a radio and look again.

Source: https://redthoroughbred.github.io/wildcat/how-to/radio-log.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
