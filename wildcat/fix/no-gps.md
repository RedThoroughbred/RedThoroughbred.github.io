# Why does Wildcat Mesh say location is off or keep waiting for GPS?

Allow location for Wildcat Mesh in the iPhone's Settings (While Using the App), then go outdoors and give the phone a moment. Games that need a position wait until the fix is good enough.

## Allow location
1. Open the iPhone's Settings.
2. Find Wildcat Mesh in the list of apps.
3. Tap Location and choose While Using the App.
4. Leave Precise Location on. Games that measure tens of metres need it.

## Get a fix
1. Go outside, or stand by a window.
2. Keep the app open on the screen that needs it for half a minute.
3. If nothing changes, check that Location Services is on for the whole phone under Settings › Privacy & Security.

## What needs location
| Part | Why |
| **Daily Fox** | Picks a fox near you and knows when you are within 100 m. |
| **Geo Gifts** | Opens a gift when you stand on the spot. |
| **Solo hunt** | Works out a bearing from your walk. The hunt works without it. |
| Coverage walks | Pins each reading to where you stood. |
| Set a node's position from the phone | Only when you ask. Your node then broadcasts it. |

Chat, the bridge and joining a Fox Hunt don't need your location.

## What the app's messages mean
### This uses your location to work out where you are. iOS asks next.
The app hasn't asked yet. Tap **Continue**, then allow it.

### Location is off for Wildcat, so this part isn't available. Everything else works without it.
You chose not to allow it. Change it in Settings as above.

### Location is restricted on this phone (Screen Time or a device profile), so this part isn't available.
A parent or an organisation controls this setting. It can't be changed from the app.

### Waiting for GPS…
Daily Fox has permission but no fix yet. Go outdoors.

### Waiting for a good GPS fix…
A coverage walk is paused until the fix improves.

### Wildcat couldn't get this phone's location.
Shown when setting a MeshCore node's position from the phone. Allow location, or type the position by hand.

## Good to know
- This is about the phone's GPS. Whether your *node* shares its own position is a separate setting: see [set a node's position](https://redthoroughbred.github.io/wildcat/how-to/set-node-position.html).
- Location is used on the phone. The app has no server to send it to.

Source: https://redthoroughbred.github.io/wildcat/fix/no-gps.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
