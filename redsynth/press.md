# RedSynth Pad press kit

Source: https://redthoroughbred.github.io/redsynth/press.html · Updated 2026-12-17 · RedSynth Pad

> Plain-text copy of a RedSynth Pad web page, made for pasting into an AI assistant. Pictures and sound clips are linked by URL; the words are the same as the web page.

RedSynth Pad is out now on the [App Store](https://apps.apple.com/app/id6834988862), for iPhone, iPad and Mac. Everything here may be used in coverage. For a review copy, [write to Seth](https://redthoroughbred.github.io/redsynth/press.html#contact).

## In one sentence

RedSynth Pad turns a photo into a synthesizer you play with your fingers, on iPhone, iPad and Mac, and inside GarageBand.

## The pitch

RedSynth Pad is a synthesizer that takes its sound from a photo. Choose a picture and the app takes it apart in front of you: its patterns become the tones that ring when you strike it, its columns become the tone that sings while you hold a note, its colour becomes a hint of a vowel, and its five main colours light the window. Then you play it with your fingers, on an iPhone's or iPad's screen or a Mac's trackpad, over lanes of a scale, chords, drums, the photo itself, or a one-finger effect pad. Or from a MIDI keyboard with no trackpad at all, or keys and the trackpad's effect pad at the same time. A drum kit, a sampler and a loop deck make loops and beats.

It doesn't find a hidden sound in a photo: it's a mapping designed for the app, where each part of the picture sets one part of an instrument. The struck tones are modal synthesis, and a space is a model block whose vibrations are solved.

Add a second photo and the two become a 3D space: a block you strike, with a loop of light you move through it by hand. Then Sculpt opens the sound itself: paint on a photo, or paint materials into the block, and hear every stroke as you make it.

It is one purchase for iPhone, iPad and Mac with no subscription, and the same instrument ships as an AUv3 Audio Unit for Audio Unit hosts on both, checked so far in GarageBand and Logic Pro on the Mac. It collects no data and has no network access. It was made by one person in Kentucky, on a sound engine written from scratch in Rust.

## Key facts

|  |  |
|----|----|
| Name | RedSynth Pad |
| What | A photo becomes a synthesizer, with a touch and trackpad pad, and an AUv3 Audio Unit |
| Platforms | iOS 18 or later (iPhone); iPadOS 18 or later; macOS 15 or later on Apple silicon |
| Price | \$9.99, one purchase for iPhone, iPad and Mac (Universal Purchase), Family Sharing |
| Model | No subscription, no in-app purchases, no account, no data collected |
| Hosts | A standard AUv3 instrument for Audio Unit hosts on iPhone, iPad and Mac; checked so far in GarageBand and Logic Pro on the Mac |
| How a photo plays | Scan (a line reads the photo as a wave: down the rows, across the columns or on a slant, held or moving by itself in eight ways, free or to the beat), Strike (an object that rings and sings), Space (two or three photos as a 3D block) |
| Strike it as | One photo as one of seven instruments: a ringing object, a plucked string, a ladder bass, a clean lead, a bowed string, an organ or a breathy flute. The photo picks one from its twelve measures; you can pick another |
| Pad | Lanes, Chords, Drums, Photo, Touch FX, Loops, Samples; ten fingers and Apple Pencil pressure on iPad, the same pad in your hand on iPhone; the trackpad with Force Touch on a Mac; nine colour schemes for its light |
| Synth | 16 voices; two oscillators and a sub; state-variable and transistor-ladder filters; drive, unison, FM, ring mod, wavefolder, noise; two LFOs; six effects; nine synthesized drums; a 16-slot sampler; four macros; 144 built-in sounds; Edit, every control of the sound on six pages with a search (its own window on a Mac, a panel beside the pad on iPad, a sheet under the pad on iPhone) |
| Sculpt | A brush on one photo (colours, ripples that become tones) or on a space (five materials, down to one point of a 64 × 64 × 64 block); an eyedropper; a glass over a fine brush; the block's tones shown as shapes. The block's model is solved exactly after each stroke, in about 1.2 s on an M4 Mac |
| Also in the app | Photo sounds kept on the device (the newest 24), so choosing a built-in sound never loses one; a twenty-second photo breakdown in one 3D scene; a filter for each photo (Cartoon, Sketch, Dream, Spectrum, Thermal); two or three photos dropped together become a space; the space as Play view's stage |
| Worked-out numbers | At least 10^(28,275) different sculpts can be saved from one set of photos, though most would sound alike (a lower bound, computed, not listened to). Please quote it with those words |
| Developer | Seth Egger, Walton, Kentucky. Also WattBench, Wildcat Mesh and Repot: Plant Care |
| Availability | On the [App Store](https://apps.apple.com/app/id6834988862) for iPhone, iPad and Mac since December 15, 2026 |

## How a photo becomes a sound

- **Patterns become tones.** The app finds the repeating patterns in the picture. Each one becomes a tone that rings when the object is struck, up to forty.
- **Columns become the voice.** Read left to right, the picture's columns are the tone that sings while a note is held.
- **Colour becomes a hint of a vowel.** One resonance set by the photo's average colour: pink sings a bright "ee", green a round "oo".
- **Every pixel signs it.** A signature worked out from every pixel sets the fine details. Change a pixel and they change; the same photo always makes the same instrument.
- **The palette becomes light.** Five colours from the photo are laid round the circle of fifths, so a sweet chord sits on one side of the wheel and a tense one spans it. Scriabin's colour keyboard used the same circle-of-fifths idea.

## The story

Seth Egger is a musician and painter who writes software. RedSynth began as a synthesizer he built for himself and played from a trackpad. A small experiment that turned a photo into knob settings sounded good, so the photo became the instrument.

Seth builds his apps with Claude Code as his coding partner. The product calls are his.

## Film

Three pictures taken apart, each with the sound the engine makes from it (44 s). This is the shorter cut of the breakdown; the app now plays a twenty-second one, shown in the stills below. [Download the MP4](https://redthoroughbred.github.io/redsynth/assets/breakdown.mp4). Also: [two photos becoming a space](https://redthoroughbred.github.io/redsynth/assets/space-arrival.mp4) (11 s, silent).

## Pictures

Tap one to download it. They were drawn by the app's own engine and renderer at App Store sizes. The demo pictures in them were made with maths, so they're free to print.

[![Sculpt: a material painted into a space](https://redthoroughbred.github.io/redsynth/assets/press/sculpt-space.jpg)Sculpt: a material painted into a space](https://redthoroughbred.github.io/redsynth/assets/press/sculpt-space.jpg)[![Sculpt: one of the block's tones as a shape](https://redthoroughbred.github.io/redsynth/assets/press/sculpt-tone.jpg)Sculpt: one tone as a shape](https://redthoroughbred.github.io/redsynth/assets/press/sculpt-tone.jpg)[![Space: three photos (Mac)](https://redthoroughbred.github.io/redsynth/assets/shots/press/space-three.jpg)Space: three photos (Mac)](https://redthoroughbred.github.io/redsynth/assets/shots/press/space-three.jpg)[![The breakdown: the strike](https://redthoroughbred.github.io/redsynth/assets/press/breakdown-strike.jpg)The breakdown: the strike](https://redthoroughbred.github.io/redsynth/assets/press/breakdown-strike.jpg)[![Space: two photos as a room](https://redthoroughbred.github.io/redsynth/assets/press/space-1.jpg)Space: two photos as a room](https://redthoroughbred.github.io/redsynth/assets/press/space-1.jpg)[![Space, turned](https://redthoroughbred.github.io/redsynth/assets/press/space-2.jpg)Space, turned](https://redthoroughbred.github.io/redsynth/assets/press/space-2.jpg)[![Space: a strike](https://redthoroughbred.github.io/redsynth/assets/press/space-strike.jpg)Space: a strike](https://redthoroughbred.github.io/redsynth/assets/press/space-strike.jpg)[![The instrument (Mac)](https://redthoroughbred.github.io/redsynth/assets/shots/press/mac-instrument.jpg)The instrument (Mac)](https://redthoroughbred.github.io/redsynth/assets/shots/press/mac-instrument.jpg)[![Photo pad (iPad)](https://redthoroughbred.github.io/redsynth/assets/shots/press/ipad-pad-photo.jpg)Photo pad (iPad)](https://redthoroughbred.github.io/redsynth/assets/shots/press/ipad-pad-photo.jpg)[![Play view (Mac)](https://redthoroughbred.github.io/redsynth/assets/press/mac-02-play-view.jpg)Play view (Mac)](https://redthoroughbred.github.io/redsynth/assets/press/mac-02-play-view.jpg)[![Lanes (iPad)](https://redthoroughbred.github.io/redsynth/assets/shots/press/ipad-pad-lanes.jpg)Lanes (iPad)](https://redthoroughbred.github.io/redsynth/assets/shots/press/ipad-pad-lanes.jpg)[![Chords (iPad)](https://redthoroughbred.github.io/redsynth/assets/shots/press/ipad-pad-chords.jpg)Chords (iPad)](https://redthoroughbred.github.io/redsynth/assets/shots/press/ipad-pad-chords.jpg)[![Drums (iPad)](https://redthoroughbred.github.io/redsynth/assets/shots/press/ipad-pad-drums.jpg)Drums (iPad)](https://redthoroughbred.github.io/redsynth/assets/shots/press/ipad-pad-drums.jpg)[![A photo arriving (Mac)](https://redthoroughbred.github.io/redsynth/assets/press/mac-08-drop.jpg)A photo arriving (Mac)](https://redthoroughbred.github.io/redsynth/assets/press/mac-08-drop.jpg)[![App icon, 1024 px](https://redthoroughbred.github.io/redsynth/assets/press/icon-1024.png)App icon, 1024 px](https://redthoroughbred.github.io/redsynth/assets/press/icon-1024.png)

## Words to use, and not

- The name is **RedSynth Pad**, two words then Pad.
- "Works in GarageBand" is right; it has been checked there on the Mac. Please don't name other music apps as tested. It is not made or endorsed by Apple.

## Contact

Seth Egger · [redthoroughbreds@gmail.com](mailto:redthoroughbreds@gmail.com?subject=RedSynth%20Pad%20press)

Review copies: promo codes, on request.
