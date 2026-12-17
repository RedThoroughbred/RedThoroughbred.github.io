# Every knob

Source: https://redthoroughbred.github.io/redsynth/guide/knobs.html · Updated 2026-12-17 · RedSynth Pad

> Plain-text copy of a RedSynth Pad web page, made for pasting into an AI assistant. Pictures and sound clips are linked by URL; the words are the same as the web page.

All 176 controls in [Edit](https://redthoroughbred.github.io/redsynth/guide/sounds.html#edit), on the same pages and cards as the app, with the same names. The middle column is the line the app shows under a control with **Help** on.

New to synths? [Synth basics](https://redthoroughbred.github.io/redsynth/guide/basics.html) explains the ideas with drawings and sounds. Each row links to its idea.

Find a control: cutoff, delay, attack…

Nothing matches. Try another word.

**Range** is from the lowest to the highest setting. **Double-tap** (double-click on a Mac) puts a control back to the value shown. A sound sets its own values; double-tap goes to the control's default, not the sound's.

## Sound · 38 controls

The oscillators, the filter, the envelopes and how notes play.

### Oscillator 15

| Control | Range | What it does | The idea |
|----|----|----|----|
| Osc 1 Wave | Saw · Square · Triangle · Sinedouble-tap: Saw | The first oscillator's shape. Saw is full, square hollow, triangle soft, sine pure. | [Wave shapes](https://redthoroughbred.github.io/redsynth/guide/basics.html#shapes) |
| Osc 1 Level | 0 % to 100 %double-tap: 100 % | How much of Osc 1 is in the mix. All the way down and you hear only Osc 2 and the sub. | [Oscillators](https://redthoroughbred.github.io/redsynth/guide/basics.html#oscs) |
| Osc 1 Picture | Off · Ondouble-tap: Off | On: Osc 1 plays the photo instead of a wave. Each row of the picture is a different tone. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Sub Wave | Square · Sinedouble-tap: Square | The sub oscillator's shape, an octave under Osc 1: square has edge, sine is pure weight. | [Oscillators](https://redthoroughbred.github.io/redsynth/guide/basics.html#oscs) |
| Sub Level | 0 % to 100 %double-tap: 0 % | A deep octave under the note. Turn it up for weight you feel more than hear. | [Oscillators](https://redthoroughbred.github.io/redsynth/guide/basics.html#oscs) |

### Oscillator 24

| Control | Range | What it does | The idea |
|----|----|----|----|
| Osc 2 Wave | Saw · Square · Triangle · Sinedouble-tap: Square | The second oscillator's shape. Mix it with Osc 1 for a thicker, richer tone. | [Wave shapes](https://redthoroughbred.github.io/redsynth/guide/basics.html#shapes) |
| Osc 2 Coarse | -24 st to +24 stdouble-tap: +0 st | Osc 2's pitch in semitones. −12 is an octave down, +7 a fifth up, 0 the same note. | [Oscillators](https://redthoroughbred.github.io/redsynth/guide/basics.html#oscs) |
| Osc 2 Fine | -100.0 ct to +100.0 ctdouble-tap: +7.0 ct | Osc 2's pitch in cents. A few cents off Osc 1 gives a slow, rich shimmer. | [Oscillators](https://redthoroughbred.github.io/redsynth/guide/basics.html#oscs) |
| Osc 2 Level | 0 % to 100 %double-tap: 60 % | How much of Osc 2 is in the mix. Down: just Osc 1. Up: the two blend into one tone. | [Oscillators](https://redthoroughbred.github.io/redsynth/guide/basics.html#oscs) |

### Filter6

| Control | Range | What it does | The idea |
|----|----|----|----|
| Filter Type | SVF · Ladderdouble-tap: SVF | SVF is clean and precise. Ladder is warmer and growls when pushed, like a classic synth. | [The filter](https://redthoroughbred.github.io/redsynth/guide/basics.html#filter) |
| Cutoff | 20 Hz to 20.0 kHzdouble-tap: 2.0 kHz | How bright the sound is. Lower = darker, muffled; higher = brighter, buzzier. | [The filter](https://redthoroughbred.github.io/redsynth/guide/basics.html#filter) |
| Resonance | 0 % to 100 %double-tap: 20 % | A peak at the cutoff. Up a little adds focus; up high it whistles and squelches. | [The filter](https://redthoroughbred.github.io/redsynth/guide/basics.html#filter) |
| Drive | 0 % to 100 %double-tap: 0 % | Pushes the sound harder into the filter. Adds warmth, then grit and growl. | [Drive](https://redthoroughbred.github.io/redsynth/guide/basics.html#extras) |
| Filter Env Amount | -100 % to 100 %double-tap: 50 % | How far the filter envelope opens the filter. More = each note starts bright, then dims. | [Envelopes](https://redthoroughbred.github.io/redsynth/guide/basics.html#envelopes) |
| Key Track | 0 % to 100 %double-tap: 30 % | Lets high notes be brighter than low ones, like a real instrument. 0 = same tone everywhere. | [The filter](https://redthoroughbred.github.io/redsynth/guide/basics.html#filter) |

### Filter envelope4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Filter Attack | 1.0 ms to 5.00 sdouble-tap: 5.0 ms | How long the brightness takes to rise after a key press. Short = instant, long = a swell. | [Envelopes](https://redthoroughbred.github.io/redsynth/guide/basics.html#envelopes) |
| Filter Decay | 5.0 ms to 10.00 sdouble-tap: 300 ms | How long the brightness takes to settle after the attack. Short = a snap, long = a slow fade. | [Envelopes](https://redthoroughbred.github.io/redsynth/guide/basics.html#envelopes) |
| Filter Sustain | 0 % to 100 %double-tap: 20 % | How bright the note stays while you hold the key, after the decay. | [Envelopes](https://redthoroughbred.github.io/redsynth/guide/basics.html#envelopes) |
| Filter Release | 5.0 ms to 10.00 sdouble-tap: 300 ms | How long the brightness takes to fade after you let go. | [Envelopes](https://redthoroughbred.github.io/redsynth/guide/basics.html#envelopes) |

### Amp envelope4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Amp Attack | 1.0 ms to 5.00 sdouble-tap: 5.0 ms | How fast a note starts. Short = a pluck or a hit, long = a swell that breathes in. | [Envelopes](https://redthoroughbred.github.io/redsynth/guide/basics.html#envelopes) |
| Amp Decay | 5.0 ms to 10.00 sdouble-tap: 200 ms | How long the note takes to fall to its held level. Short = punchy, long = a slow settle. | [Envelopes](https://redthoroughbred.github.io/redsynth/guide/basics.html#envelopes) |
| Amp Sustain | 0 % to 100 %double-tap: 80 % | How loud the note stays while you hold the key. 0 = it dies away even if you hold it. | [Envelopes](https://redthoroughbred.github.io/redsynth/guide/basics.html#envelopes) |
| Amp Release | 5.0 ms to 10.00 sdouble-tap: 400 ms | How long the note rings after you let go. Short = tight, long = a tail that hangs. | [Envelopes](https://redthoroughbred.github.io/redsynth/guide/basics.html#envelopes) |

### Voice5

| Control | Range | What it does | The idea |
|----|----|----|----|
| Voice Mode | Poly · Mono · Legatodouble-tap: Poly | Poly plays chords. Mono plays one note at a time. Legato: one note, slurred when you overlap. |  |
| Glide | Off to 3.00 sdouble-tap: Off | Slides from the last note to the new one. Off = jumps; longer = a slower slide. |  |
| Glide Mode | Always · Overlappingdouble-tap: Always | Always: every note slides. Overlapping: only when you play the next note before letting go. |  |
| Velocity to Cutoff | 0.00 oct to 4.00 octdouble-tap: 3.00 oct | How much harder playing brightens the sound. 0 = every touch the same tone. | [The filter](https://redthoroughbred.github.io/redsynth/guide/basics.html#filter) |
| Velocity to Level | 0 % to 200 %double-tap: 100 % | How much harder playing makes it louder. 0 = every touch the same volume. | [Loudness](https://redthoroughbred.github.io/redsynth/guide/basics.html#wave) |

### Global2

| Control | Range | What it does | The idea |
|----|----|----|----|
| Master | -60.00 dB to 6.00 dBdouble-tap: -6.00 dB | The overall volume. Turn down if the meter hits the top or the Soft Clip is working hard. |  |
| Soft Clip | Off · Ondouble-tap: On | Keeps the output from going over the top: squashes peaks softly instead of crackling. Keep it on. |  |

### Sources8

| Control | Range | What it does | The idea |
|----|----|----|----|
| Noise Level | 0 % to 100 %double-tap: 0 % | Adds hiss to the sound. A little gives air and breath; a lot makes wind and risers. | [Noise, FM, ring, fold](https://redthoroughbred.github.io/redsynth/guide/basics.html#extras) |
| Noise Type | White · Pinkdouble-tap: White | White noise is bright hiss; pink is darker, more like wind or rain. | [Noise, FM, ring, fold](https://redthoroughbred.github.io/redsynth/guide/basics.html#extras) |
| Unison Copies | 1 copy to 7 copiesdouble-tap: 1 copy | How many copies of the note play at once. More copies = a thicker, wider sound. | [Oscillators](https://redthoroughbred.github.io/redsynth/guide/basics.html#oscs) |
| Unison Detune | 0.0 ct to 100.0 ctdouble-tap: 20.0 ct | How far apart the copies are tuned. More = a wider, lusher shimmer; too much goes sour. | [Oscillators](https://redthoroughbred.github.io/redsynth/guide/basics.html#oscs) |
| Unison Spread | 0 % to 100 %double-tap: 50 % | How far the copies spread left and right. 0 = mono, 100 = all across the stereo field. | [Oscillators](https://redthoroughbred.github.io/redsynth/guide/basics.html#oscs) |
| FM Amount | 0 % to 100 %double-tap: 0 % | Osc 2 shakes Osc 1's pitch very fast. A little = bell-like, metallic; a lot = harsh and clangy. | [Noise, FM, ring, fold](https://redthoroughbred.github.io/redsynth/guide/basics.html#extras) |
| Ring Mod Level | 0 % to 100 %double-tap: 0 % | Osc 1 times Osc 2: metallic, bell-like tones that follow the two tunings. | [Noise, FM, ring, fold](https://redthoroughbred.github.io/redsynth/guide/basics.html#extras) |
| Fold Amount | 0 % to 100 %double-tap: 0 % | Folds the wave over on itself. Adds bite and harmonics, from a glow to a snarl. | [Noise, FM, ring, fold](https://redthoroughbred.github.io/redsynth/guide/basics.html#extras) |

## Motion · 34 controls

The two LFOs, the macros and what your hands do.

### Expression4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Slide to Cutoff | 0.00 oct to 4.00 octdouble-tap: 2.00 oct | How much sliding a finger up (CC 74) brightens its note. | [The filter](https://redthoroughbred.github.io/redsynth/guide/basics.html#filter) |
| Press to Cutoff | 0.00 oct to 4.00 octdouble-tap: 2.00 oct | How much pressing harder brightens the note. | [The filter](https://redthoroughbred.github.io/redsynth/guide/basics.html#filter) |
| Press to Level | 0 % to 100 %double-tap: 50 % | How much pressing harder swells the note's volume. | [Loudness](https://redthoroughbred.github.io/redsynth/guide/basics.html#wave) |
| Mod Wheel to Cutoff | 0.00 oct to 4.00 octdouble-tap: 4.00 oct | How far the mod wheel opens the filter. Up: the wheel makes the sound brighter. | [The filter](https://redthoroughbred.github.io/redsynth/guide/basics.html#filter) |

### LFO 113

| Control | Range | What it does | The idea |
|----|----|----|----|
| LFO 1 Shape | Sine · Triangle · Saw · Square · Sample & hold · Smooth randomdouble-tap: Sine | The shape of the slow wave that moves things: smooth (sine), sharp (saw, square) or random. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Sync | Off · Ondouble-tap: Off | On: the wobble locks to the beat as a note length. Off: it runs at a speed in Hz. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Rate | 0.02 Hz to 40.0 Hzdouble-tap: 5.00 Hz | How fast the wobble goes. Slow = a drift, fast = a vibrato or a tremolo. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Note | 18 note lengths: 1/1 dotted to 1/32 tripletdouble-tap: 1/8 note | The wobble's length in beats when Sync is on: 1/4 is once a beat, 1/16 is fast. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Trigger | Free · Keydouble-tap: Free | Free: one wave runs for every note. Key: each note starts the wave afresh. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Fade In | Off to 5.00 sdouble-tap: Off | The wobble starts gently and builds over this time. Off: full depth at once. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| Mod Wheel to LFO 1 | 0 % to 100 %double-tap: 0 % | How much the mod wheel deepens this wobble. Up: push the wheel for more movement. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Route 1 | Off · Pitch · Cutoff · Level · Pan · Osc 2 fine · FM · Delay feedbackdouble-tap: Pitch | What this wobble moves: pitch (vibrato), cutoff (wah), level (tremolo), pan, tuning, FM. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Route 1 Amount | -100.0 % to 100.0 %double-tap: 0.0 % | How far the wobble moves its target. Small = subtle, big = obvious. Minus flips it. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Route 2 | Off · Pitch · Cutoff · Level · Pan · Osc 2 fine · FM · Delay feedbackdouble-tap: Cutoff | What this wobble moves: pitch (vibrato), cutoff (wah), level (tremolo), pan, tuning, FM. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Route 2 Amount | -100.0 % to 100.0 %double-tap: 0.0 % | How far the wobble moves its target. Small = subtle, big = obvious. Minus flips it. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Route 3 | Off · Pitch · Cutoff · Level · Pan · Osc 2 fine · FM · Delay feedbackdouble-tap: Level | What this wobble moves: pitch (vibrato), cutoff (wah), level (tremolo), pan, tuning, FM. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 1 Route 3 Amount | -100.0 % to 100.0 %double-tap: 0.0 % | How far the wobble moves its target. Small = subtle, big = obvious. Minus flips it. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |

### LFO 213

| Control | Range | What it does | The idea |
|----|----|----|----|
| LFO 2 Shape | Sine · Triangle · Saw · Square · Sample & hold · Smooth randomdouble-tap: Triangle | The second slow wave's shape: smooth (sine, triangle), sharp (saw, square) or random. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Sync | Off · Ondouble-tap: Off | On: LFO 2 locks to the beat as a note length. Off: it runs at a speed in Hz. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Rate | 0.02 Hz to 40.0 Hzdouble-tap: 0.50 Hz | How fast LFO 2 goes. Slow = a drift, fast = a vibrato or a tremolo. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Note | 18 note lengths: 1/1 dotted to 1/32 tripletdouble-tap: 1/1 note | LFO 2's length in beats when Sync is on: 1/1 is a bar, 1/8 quick. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Trigger | Free · Keydouble-tap: Free | Free: one wave runs for every note. Key: each note starts the wave afresh. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Fade In | Off to 5.00 sdouble-tap: Off | LFO 2 starts gently and builds over this time. Off: full depth at once. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| Mod Wheel to LFO 2 | 0 % to 100 %double-tap: 0 % | How much the mod wheel deepens LFO 2. Up: push the wheel for more movement. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Route 1 | Off · Pitch · Cutoff · Level · Pan · Osc 2 fine · FM · Delay feedbackdouble-tap: Cutoff | What LFO 2 moves: pitch (vibrato), cutoff (wah), level (tremolo), pan, tuning, FM. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Route 1 Amount | -100.0 % to 100.0 %double-tap: 0.0 % | How far LFO 2 moves its target. Small = subtle, big = obvious. Minus flips it. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Route 2 | Off · Pitch · Cutoff · Level · Pan · Osc 2 fine · FM · Delay feedbackdouble-tap: Pan | What LFO 2 moves: pitch (vibrato), cutoff (wah), level (tremolo), pan, tuning, FM. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Route 2 Amount | -100.0 % to 100.0 %double-tap: 0.0 % | How far LFO 2 moves its target. Small = subtle, big = obvious. Minus flips it. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Route 3 | Off · Pitch · Cutoff · Level · Pan · Osc 2 fine · FM · Delay feedbackdouble-tap: Osc 2 fine | What LFO 2 moves: pitch (vibrato), cutoff (wah), level (tremolo), pan, tuning, FM. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |
| LFO 2 Route 3 Amount | -100.0 % to 100.0 %double-tap: 0.0 % | How far LFO 2 moves its target. Small = subtle, big = obvious. Minus flips it. | [LFO](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |

### Macros4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Macro Tone | 0 % to 100 %double-tap: 0 % | Tone: one knob for brightness. Up opens the filter and adds edge; down is darker and softer. | [Macros](https://redthoroughbred.github.io/redsynth/guide/basics.html#macros) |
| Macro Space | 0 % to 100 %double-tap: 0 % | Space: one knob for room. Up brings in echoes and reverb, wider and further away. | [Macros](https://redthoroughbred.github.io/redsynth/guide/basics.html#macros) |
| Macro Grit | 0 % to 100 %double-tap: 0 % | Grit: one knob for dirt. Up adds drive, distortion and crunch. | [Macros](https://redthoroughbred.github.io/redsynth/guide/basics.html#macros) |
| Macro Wobble | 0 % to 100 %double-tap: 0 % | Wobble: one knob for movement. Up makes the sound move, shimmer and wobble. | [Macros](https://redthoroughbred.github.io/redsynth/guide/basics.html#macros) |

## Effects · 34 controls

The chain after the voices, in order, and the sampler.

### Crush4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Crush On | Off · Ondouble-tap: Off | Bit crusher: lo-fi grit, like an old game console or a cheap sampler. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Crush Bits | 1.0 bits to 16.0 bitsdouble-tap: 8.0 bits | Fewer bits = rougher, noisier, more broken. 16 is clean, 4 is destroyed. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Crush Rate | 200.0 Hz to 48.0 kHzdouble-tap: 11.0 kHz | A lower rate makes it duller and adds ringing aliasing, like an old sampler. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Crush Mix | 0 % to 100 %double-tap: 100 % | How much of the crushed sound you hear against the clean one. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |

### Distortion5

| Control | Range | What it does | The idea |
|----|----|----|----|
| Distortion On | Off · Ondouble-tap: Off | Distortion: from warm saturation to fuzz. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Distortion Type | Warm · Hard · Fuzzdouble-tap: Warm | Warm is tape-like, Hard is clipped and edgy, Fuzz is thick and broken. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Distortion Drive | 0 % to 100 %double-tap: 40 % | How hard it is pushed. A little warms the tone; a lot makes it snarl. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Distortion Tone | 0 % to 100 %double-tap: 60 % | Darker or brighter after the distortion. Lower tames the fizz. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Distortion Mix | 0 % to 100 %double-tap: 100 % | How much of the distorted sound you hear against the clean one. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |

### Chorus4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Chorus On | Off · Ondouble-tap: Off | Chorus: doubles the sound with a slow wobble for a wide, shimmering, 80s feel. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Chorus Rate | 0.05 Hz to 5.00 Hzdouble-tap: 0.50 Hz | How fast the chorus wobbles. Slow is a gentle shimmer, fast a warble. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Chorus Depth | 0 % to 100 %double-tap: 50 % | How much the chorus wobbles. More = wider and more watery. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Chorus Mix | 0 % to 100 %double-tap: 50 % | How much chorus you hear. Around half is the classic sound. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |

### Phaser5

| Control | Range | What it does | The idea |
|----|----|----|----|
| Phaser On | Off · Ondouble-tap: Off | Phaser: a sweeping, swooshing notch that moves through the sound. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Phaser Rate | 0.02 Hz to 5.00 Hzdouble-tap: 0.30 Hz | How fast the phaser sweeps. Very slow is a drift; faster is a swirl. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Phaser Depth | 0 % to 100 %double-tap: 70 % | How far the sweep travels. More = a deeper swoosh. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Phaser Feedback | 0 % to 75 %double-tap: 40 % | Sharpens the phaser's notches. Higher = a more pronounced, resonant sweep. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Phaser Mix | 0 % to 100 %double-tap: 50 % | How much phaser you hear. Half is the classic sound. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |

### Delay8

| Control | Range | What it does | The idea |
|----|----|----|----|
| Delay On | Off · Ondouble-tap: Off | Delay: echoes of what you play. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Delay Sync | Off · Ondouble-tap: On | On: echoes land on the beat (Note). Off: a time in milliseconds (Time). | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Delay Time | 1.0 ms to 3.00 sdouble-tap: 375 ms | The gap between echoes when Sync is off. Short = slapback, long = spacious. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Delay Note | 18 note lengths: 1/1 dotted to 1/32 tripletdouble-tap: 1/8 dotted | The echo gap as a note length at the tempo: 1/8 dotted is the classic bounce. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Delay Ping-Pong | Off · Ondouble-tap: On | On: the echoes bounce left, right, left. Off: they stay in the middle. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Delay Feedback | 0 % to 95 %double-tap: 35 % | How many echoes you hear. Low = one or two; high = they go on and on. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Delay Tone | 0 % to 100 %double-tap: 40 % | Darker or brighter echoes. Lower makes each repeat duller, like tape. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Delay Mix | 0 % to 100 %double-tap: 25 % | How loud the echoes are against the dry sound. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |

### Reverb6

| Control | Range | What it does | The idea |
|----|----|----|----|
| Reverb On | Off · Ondouble-tap: Off | Reverb: puts the sound in a room, from a closet to a cathedral. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Reverb Size | 0 % to 100 %double-tap: 60 % | How big the room is. Small is tight and close; big is a hall. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Reverb Decay | 300 ms to 20.00 sdouble-tap: 2.50 s | How long the room rings after a note. Short = a splash, long = a wash. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Reverb Damping | 0 % to 100 %double-tap: 40 % | Soaks up the reverb's highs. More = a warmer, softer tail. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Reverb Pre-delay | 0.0 ms to 250 msdouble-tap: 10.0 ms | A gap before the reverb starts. More keeps the note clear in front of its room. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |
| Reverb Mix | 0 % to 100 %double-tap: 25 % | How much of the room you hear. A little adds space; a lot drowns the note. | [Effects](https://redthoroughbred.github.io/redsynth/guide/basics.html#effects) |

### Sampler2

| Control | Range | What it does | The idea |
|----|----|----|----|
| Sampler Level | -60.00 dB to 6.00 dBdouble-tap: 0.00 dB | The volume of the sample bank (RedPad's samples on channel 11). |  |
| Samples to FX | 0 % to 100 %double-tap: 100 % | How much of the samples goes through the effects. 0 = dry, 100 = fully in the mix. |  |

## Photo · 27 controls

How the photo is played: the line, the strike, the space.

### The photo27

| Control | Range | What it does | The idea |
|----|----|----|----|
| Scan | 0 % to 100 %double-tap: 50 % | Which row of the photo you hear, top to bottom. Move it to play the picture like a slider. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Scan Motion | Off · LFO 1 · LFO 2 · Filter Env · Amp Envdouble-tap: Off | What moves the scan line by itself: an LFO drifts it, an envelope sweeps it each note. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Scan Motion Amount | -100.0 % to 100.0 %double-tap: 0.0 % | How far the scan line moves on its own. 0 = it stays where you put it. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Picture Width | 0 % to 100 %double-tap: 0 % | Left and right ears read different rows of the photo. Up = a wider, stereo picture. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Picture Chord | 0 % to 100 %double-tap: 0 % | The unison copies take the photo's colours as a chord: major if warm, minor if cool. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Picture Light | 0 % to 100 %double-tap: 0 % | Dark rows play quietly, bright rows loud, so the photo's light shapes the volume. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Picture Grain | 0 % to 100 %double-tap: 0 % | Busy, textured rows add noise; smooth rows stay clean. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Picture Follow | 0 % to 100 %double-tap: 0 % | The scan line lingers on the detailed parts of the photo as it moves. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Photo Engine | Classic · Struck · Spacedouble-tap: Classic | Classic: each row is a wave. Struck: an object you hit, that sings. Space: two photos as a block you strike. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Strike | 0 % to 100 %double-tap: 70 % | How much of the hit you hear: the ringing tones and the mallet. Down = only the sing. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Sing | 0 % to 100 %double-tap: 60 % | How much of the held tone: the photo's columns read left to right under the strike. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Shimmer | 0 % to 100 %double-tap: 0 % | Grains cut from the photo, sparkling over the tone. Busy photos set this up; calm ones not. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Vowel | 0 % to 100 %double-tap: 100 % | How strongly the colour shapes the tone like a vowel: pink a bright 'ee', green a round 'oo', others between. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Bloom | 0.0 ms to 2.00 sdouble-tap: 200 ms | How long the sing takes to swell in under the strike. Short = at once, long = it grows. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Photo Role | Struck · Pluck · Ladder bass · Clean · Bowed string · Organ · Flutedouble-tap: Struck | What the photo becomes: struck, a string, a bass, a lead, a bowed string, an organ or a flute. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space X | 0 % to 100 %double-tap: 50 % | Where the loop and the mallet are, left to right across the front photo. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Y | 0 % to 100 %double-tap: 50 % | Where the loop and the mallet are, top to bottom of the front photo. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Z | 0 % to 100 %double-tap: 50 % | How deep the loop sits in the second photo: 0 at the front, 100 at the back. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Size | 0 % to 100 %double-tap: 50 % | How big the loop is. Small reads one spot, pure and soft; big crosses more of the space, brighter. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Body | 0 % to 100 %double-tap: 50 % | How much of the held tone goes through the block, so the block's own notes colour it. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Drift | 0 % to 100 %double-tap: 100 % | How far the loop travels by itself while you hold a key. 0 = it stays under your finger. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Shape | Ring · Circle · Eight · Knotdouble-tap: Ring | The loop's shape. Ring is the photos' own; Circle is plainer, Eight hollow, Knot the busiest. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Tilt | -100 % to 100 %double-tap: 0 % | Tips the loop out of its own plane, so it cuts through different matter. 0 = the photos' own tilt. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Hit X | -100 % to 100 %double-tap: 0 % | Moves where the mallet lands, left or right of the photos' own spot. 0 = their spot. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Hit Y | -100 % to 100 %double-tap: 0 % | Moves where the mallet lands, up or down from the photos' own spot. 0 = their spot. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Space Hit Z | -100 % to 100 %double-tap: 0 % | Moves where the mallet lands, nearer or deeper than the photos' own spot. 0 = their spot. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |
| Scan Direction | Down · Across · Diagonaldouble-tap: Down | Which way the scan line crosses the photo: down the rows, across the columns, or on a slant. Classic only. | [The photo](https://redthoroughbred.github.io/redsynth/guide/basics.html#photo) |

## Drums · 38 controls

The drum kit on channel 10. A kit, not part of the sound.

### Drums2

| Control | Range | What it does | The idea |
|----|----|----|----|
| Kit Level | -60.00 dB to 6.00 dBdouble-tap: 0.00 dB | The whole drum kit's volume against the synth. |  |
| Drums to FX | 0 % to 100 %double-tap: 100 % | How much of the drums goes through the effects. 0 = dry drums, 100 = fully in the mix. |  |

### Boom4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Boom Level | 0 % to 100 %double-tap: 85 % | How loud the Boom is in the kit. |  |
| Boom Tune | -12.0 st to +12.0 stdouble-tap: +0.0 st | The Boom's pitch, in semitones. Down is deeper, up is tighter. |  |
| Boom Decay | 50.0 ms to 2.00 sdouble-tap: 480 ms | How long the Boom rings. Short = tight, long = boomy. |  |
| Boom Punch | 0 % to 100 %double-tap: 45 % | Boom Punch: More = a harder, clickier hit at the start. |  |

### Long Boom4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Long Boom Level | 0 % to 100 %double-tap: 70 % | How loud the Long Boom is in the kit. |  |
| Long Boom Pitch | A0 to A2double-tap: A1 | The Long Boom's note. A1 is a deep drop; higher is tighter. |  |
| Long Boom Decay | 150 ms to 6.00 sdouble-tap: 1.60 s | How long the Long Boom rings. Short = tight, long = boomy. |  |
| Long Boom Drive | 0 % to 100 %double-tap: 25 % | Long Boom Drive: More = a dirtier, heavier sub drop. |  |

### Snap4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Snap Level | 0 % to 100 %double-tap: 80 % | How loud the Snap is in the kit. |  |
| Snap Tune | -12.0 st to +12.0 stdouble-tap: +0.0 st | The Snap's pitch, in semitones. Down is deeper, up is tighter. |  |
| Snap Decay | 40.0 ms to 1.00 sdouble-tap: 220 ms | How long the Snap rings. Short = tight, long = boomy. |  |
| Snap Snappy | 0 % to 100 %double-tap: 55 % | Snap Snappy: More = more crack and noise in the hit. |  |

### Clap4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Clap Level | 0 % to 100 %double-tap: 75 % | How loud the Clap is in the kit. |  |
| Clap Tune | -12.0 st to +12.0 stdouble-tap: +0.0 st | The Clap's pitch, in semitones. Down is deeper, up is tighter. |  |
| Clap Decay | 60.0 ms to 1.50 sdouble-tap: 320 ms | How long the Clap rings. Short = tight, long = boomy. |  |
| Clap Spread | 0 % to 100 %double-tap: 50 % | Clap Spread: More = looser, like more hands. |  |

### Closed hat4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Tick Level | 0 % to 100 %double-tap: 70 % | How loud the Tick is in the kit. |  |
| Tick Tune | -12.0 st to +12.0 stdouble-tap: +0.0 st | The Tick's pitch, in semitones. Down is deeper, up is tighter. |  |
| Tick Decay | 10.0 ms to 400 msdouble-tap: 55.0 ms | How long the Tick rings. Short = tight, long = boomy. |  |
| Tick Bright | 0 % to 100 %double-tap: 50 % | Tick Bright: More = a sharper, lighter tick. |  |

### Open hat4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Tss Level | 0 % to 100 %double-tap: 60 % | How loud the Tss is in the kit. |  |
| Tss Tune | -12.0 st to +12.0 stdouble-tap: +0.0 st | The Tss's pitch, in semitones. Down is deeper, up is tighter. |  |
| Tss Decay | 60.0 ms to 3.00 sdouble-tap: 450 ms | How long the Tss rings. Short = tight, long = boomy. |  |
| Tss Bright | 0 % to 100 %double-tap: 50 % | Tss Bright: More = a brighter, hissier open hat. |  |

### Tom4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Tom Level | 0 % to 100 %double-tap: 80 % | How loud the Tom is in the kit. |  |
| Tom Tune | -12.0 st to +12.0 stdouble-tap: +0.0 st | The Tom's pitch, in semitones. Down is deeper, up is tighter. |  |
| Tom Decay | 60.0 ms to 2.00 sdouble-tap: 420 ms | How long the Tom rings. Short = tight, long = boomy. |  |
| Tom Sweep | 0 % to 100 %double-tap: 35 % | Tom Sweep: More = a bigger pitch drop in each hit. |  |

### Bell4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Bell Level | 0 % to 100 %double-tap: 60 % | How loud the Bell is in the kit. |  |
| Bell Tune | -12.0 st to +12.0 stdouble-tap: +0.0 st | The Bell's pitch, in semitones. Down is deeper, up is tighter. |  |
| Bell Decay | 30.0 ms to 1.50 sdouble-tap: 280 ms | How long the Bell rings. Short = tight, long = boomy. |  |
| Bell Bright | 0 % to 100 %double-tap: 50 % | Bell Bright: More = a sharper, ringier bell. |  |

### Rim4

| Control | Range | What it does | The idea |
|----|----|----|----|
| Rim Level | 0 % to 100 %double-tap: 70 % | How loud the Rim is in the kit. |  |
| Rim Tune | -12.0 st to +12.0 stdouble-tap: +0.0 st | The Rim's pitch, in semitones. Down is deeper, up is tighter. |  |
| Rim Decay | 10.0 ms to 300 msdouble-tap: 70.0 ms | How long the Rim rings. Short = tight, long = boomy. |  |
| Rim Click | 0 % to 100 %double-tap: 40 % | Rim Click: More = a sharper click at the start. |  |

## Setup · 5 controls

Your controller and the clock. No sound saves these.

### Global2

| Control | Range | What it does | The idea |
|----|----|----|----|
| Bend Range | 0 st to 24 stdouble-tap: 2 st | How far the pitch wheel bends, in semitones. 2 is a classic bend, 12 a whole octave. |  |
| Tempo | 20.0 BPM to 300.0 BPMdouble-tap: 120.0 BPM | The beat the synced delay and LFOs follow when no clock is running. Setup, not part of a sound. | [Sync to tempo](https://redthoroughbred.github.io/redsynth/guide/basics.html#lfo) |

### Expression2

| Control | Range | What it does | The idea |
|----|----|----|----|
| MPE Zone | Off · Lower · Upperdouble-tap: Off | For a trackpad or an MPE controller: each finger gets its own bend, slide and press. |  |
| Note Bend | 0 st to 96 stdouble-tap: 48 st | How far a finger can bend its own note with MPE on, in semitones. |  |

### Drums1

| Control | Range | What it does | The idea |
|----|----|----|----|
| Drum Channel | Channel 10 · Offdouble-tap: Channel 10 | Which MIDI channel plays the drum kit. Channel 10 is the usual one; Off for no drums. |  |

[BeforeSynth basics](https://redthoroughbred.github.io/redsynth/guide/basics.html)[NextGarageBand and MIDI](https://redthoroughbred.github.io/redsynth/guide/hosts.html)
