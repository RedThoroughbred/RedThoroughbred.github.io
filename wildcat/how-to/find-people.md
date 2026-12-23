# How do I see everyone my radios know?

On the **Messages** tab, tap **People**. Each card shows a name, the networks they are on, and when they were last heard, with a button to message them on either network.

## Steps
1. Open the **Messages** tab.
2. Tap the **People** chip, at the end of the row of filters.
3. Tap **Meshtastic** or **MeshCore** on a card to open a direct chat on that network.

What you'll see: A count such as "12 people" and how many are on both networks. Each card has the name, the tags **MT** and **MC**, their IDs and "heard 5 minutes ago". The list is sorted by who was heard most recently.

## How two radios become one person
Wildcat merges a Meshtastic node and a MeshCore contact when the first word of their names is the same (three letters or more, capitals ignored). It is a match by name, not proof of identity: two different people who both start their name with the same word will share a card.

## Good to know
- The **…** button on a card blocks that person on both networks.
- A network's button is greyed out while that radio isn't connected.
- People you blocked and your own nodes aren't listed. Reticulum people are on the Reticulum tab.

Source: https://redthoroughbred.github.io/wildcat/how-to/find-people.html
Checked against Wildcat Mesh 2.0.1 for iPhone.
