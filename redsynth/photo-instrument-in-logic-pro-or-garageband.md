# A photo as an instrument in Logic Pro or GarageBand

Source: https://redthoroughbred.github.io/redsynth/photo-instrument-in-logic-pro-or-garageband.html · Updated 2026-12-17 · RedSynth Pad

> Plain-text copy of a RedSynth Pad web page, made for pasting into an AI assistant. Pictures and sound clips are linked by URL; the words are the same as the web page.

RedSynth Pad is an Audio Unit instrument, so it loads on a Software Instrument track in Logic Pro or GarageBand on a Mac, and the photo you gave it is the instrument. Open the app once first, so the Mac knows the plugin exists.

![The RedSynth Pad plugin's compact panel in a music app on a Mac: a photo with its line, a few buttons and the four knobs](https://redthoroughbred.github.io/redsynth/assets/au-panel.jpg)

The plugin's panel, inside a music app.

## First: open the app once

The plugin lives inside the app. Opening RedSynth Pad once tells your Mac that the plugin exists. After that, music apps can find it as **RedSynth Pad**, made by **RedSynth**. If a music app was already open, quit it and open it again.

## Logic Pro on a Mac

1.  Create a project and add a Software Instrument track.
2.  Click the track's instrument slot.
3.  Choose **AU Instruments**, then **RedSynth**, then **RedSynth Pad**.
4.  Click the plugin's name to open its window, choose or drop in a photo, and play.

## GarageBand on a Mac

1.  Create a project and add a Software Instrument track.
2.  Open Smart Controls (press B).
3.  In the plug-in area on the left, click the instrument slot.
4.  Choose **AU Instruments**, then **RedSynth**, then **RedSynth Pad**.
5.  Click the plugin's name to open its window, and play.

If you don't see AU Instruments, look in GarageBand, Settings, Audio/MIDI for **Enable Audio Units** and tick it.

## Using the photo

- You can drop a photo on the plugin's window on a Mac. Drop two or three together and they become one sound, a space.
- The plugin has a Pad button that swaps the photo for the pad, so you can play the photo by touch or trackpad inside the music app.
- The photo, or the two or three photos of a space, and every control are saved inside your project. The song opens with its instrument, even on another device with RedSynth Pad installed. Reopening a project doesn't replay the breakdown.
- The app's built-in sounds appear as the plugin's presets.

## Recording and automation

Everything you can turn is a parameter your music app can see and automate. The most useful to record are the four macros (Tone, Space, Grit and Wobble), Scan, which is the scan line travelling through the photo, the space's loop, Cutoff and any effect's mix. The Touch FX effects are parameters too.

Inside a music app, RedSynth Pad follows the song's tempo. Synced delay, LFOs, the Touch FX delay and gate, sample loops and your own loops all keep the beat. One limit today: loops launch on RedSynth Pad's own bar line, which may not be the song's bar line, so start them by ear or record their output.

## What has been tested, and the limits

- It has been tested in GarageBand and Logic Pro on the Mac. It passes Apple's Audio Unit validation tool.
- On iPhone and iPad, no music app has been tested yet. Other Audio Unit hosts on the Mac have not been tried yet either.
- Apps that only load VST or CLAP plugins can't load it.
- There is no microphone inside a music app, because Apple doesn't let plugins record. Record samples in the app.
- GarageBand may send everything on one channel, so the drum kit and the samples might not be reachable from GarageBand's own keyboard. The plugin's own pad plays them, in its Drums and Samples modes.

## The app

RedSynth Pad turns a photo into a synthesizer you play with your fingers, on iPhone (iOS 18 or later), iPad (iPadOS 18 or later) and Mac (macOS 15 or later, Apple silicon). The Audio Unit comes with the same purchase: \$9.99 once, no subscription. GarageBand and Logic Pro are Apple's apps and are not included. [RedSynth Pad on the App Store](https://apps.apple.com/app/id6834988862).

More: [GarageBand and MIDI](https://redthoroughbred.github.io/redsynth/guide/hosts.html) in the guide, and [how to turn a photo into a sound](https://redthoroughbred.github.io/redsynth/photo-to-sound.html).
