# Synth basics: what the knobs mean

Source: https://redthoroughbred.github.io/redsynth/guide/basics.html · Updated 2026-12-17 · RedSynth Pad

> Plain-text copy of a RedSynth Pad web page, made for pasting into an AI assistant. Pictures and sound clips are linked by URL; the words are the same as the web page.

Ten ideas, one at a time, each with a drawing and a sound. Read them in order and every knob in [Edit](https://redthoroughbred.github.io/redsynth/guide/sounds.html#edit) will make sense.

**The sounds** are RedSynth's own engine, the one in the app, rendered on a computer. Each starts from a plain sound (mostly one oscillator, filter open) and changes only what it shows. Their loudness is evened out so you can compare them. Headphones help for the low and the wide ones.

## 1. A sound is a wave

A sound is air moving back and forth. Draw that movement and you get a wave.

- **Pitch is how fast it repeats.** Twice as fast is one octave higher.
- **Loudness is how tall it is.** A taller wave pushes more air.

C3 repeats 131 times a second. C5 repeats 523 times: four times as fast, so two octaves up. In the second clip the note is the same; only the wave's height changes.

## 2. The four wave shapes

An oscillator makes the raw wave. Its shape decides the tone. Every shape is a mix of **harmonics**: the note itself, plus quieter copies at 2, 3, 4… times its speed.

**More harmonics sound brighter.** The bars show the first twelve of each shape.

### Sine

Only the note itself, no harmonics. Pure and soft, a bit like a flute or a whistle.

### Triangle

Only the odd harmonics (3×, 5×, 7×…), and they fade fast. Soft and round, a little brighter than a sine.

### Square

Only the odd harmonics, fading slowly. Hollow, a bit like a clarinet. The sound of old video games.

### Saw

Every harmonic, fading slowly. The brightest and buzziest: the classic synth strings and brass.

Measured on these four clips, the average height of the sound (its spectral centroid) is 131 Hz for the sine, 327 Hz for the triangle, 2,940 Hz for the square and 3,290 Hz for the saw. Brighter, by the numbers.

In the app: **Osc 1 Wave** and **Osc 2 Wave**, in the order Saw, Square, Triangle, Sine · [see them in Every knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html#c-sound-osc-1)

## 3. The filter

A filter takes harmonics away. Start bright, with a saw, and filter it darker. Three kinds you'll meet:

### Low-pass

Removes the top. Darker, muffled.

### High-pass

Removes the bottom. Thinner.

### Band-pass

Keeps a middle band. Nasal, like a phone.

**RedSynth's filter is a low-pass.** High-pass and band-pass are here so the words make sense when you meet them in other synths.

- **Cutoff** is where the cutting starts. Low is dark; high is bright.
- **Resonance** is a peak right at the cutoff. A little adds focus. A lot whistles.

Two kinds of low-pass, chosen by **Filter Type**:

- **SVF**: clean and precise. It cuts 12 dB per octave.
- **Ladder**: a transistor ladder like classic analog synths. Steeper (24 dB per octave), warmer, and it growls when you push **Drive**.

**Key Track** lets high notes open the filter more, like a real instrument.

In the app: the **Filter** card on the Sound page · [see them in Every knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html#c-sound-filter)

## 4. Envelopes: ADSR

An envelope shapes each note in time, from the moment you press the key to after you let go. It has four parts.

- **Attack**: how long it takes to rise. Short is a hit; long is a swell.
- **Decay**: how long it takes to fall to the held level.
- **Sustain**: the held level, while the key is down. A level, not a time.
- **Release**: how long it fades after you let go.

There are two envelopes. The **amp envelope** shapes loudness. The **filter envelope** shapes brightness: it opens the cutoff, as far as **Filter Env Amount** says, then lets it close.

In the app: the **Filter envelope** and **Amp envelope** cards · [see them in Every knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html#c-sound-filt-env)

## 5. LFO: a slow hand on a knob

**LFO** means low-frequency oscillator. It is a wave too, but slow, from 40 times a second down to once every 50 seconds. Usually too slow to hear as a note. Instead, it turns a knob back and forth for you.

- **Rate**: how fast it turns the knob.
- **Route**: which knob it turns. Each LFO has three routes.
- **Route Amount**: how far. Minus turns it the other way. On pitch, 100 % is a whole octave each way, so a vibrato needs only a few percent.

| Route          | You hear                                      | Listen |
|----------------|-----------------------------------------------|--------|
| Pitch          | Vibrato: the note wavers up and down.         |        |
| Level          | Tremolo: the note pulses louder and softer.   |        |
| Cutoff         | Wah, or a wobble: brighter, darker, brighter. |        |
| Pan            | The sound moves side to side. Use headphones. |        |
| Osc 2 fine     | Osc 2 drifts in and out of tune with Osc 1.   |        |
| FM             | The FM amount swells and fades.               |        |
| Delay feedback | The echoes grow and shrink.                   |        |

### The six LFO shapes

### Sine

Smooth and even. The usual vibrato.

### Triangle

Smooth, in straight lines.

### Saw

Ramps up, then drops. Minus Amount ramps down.

### Square

Jumps between two places. A trill, or a gate.

### Sample & hold

A new random value each cycle, held. The burbling computer.

### Smooth random

A new random target each cycle, glided to. A slow wander.

- **Sync**: on, the LFO locks to the tempo, and its length is a note: from a dotted whole note to a 1/32 triplet. Off, Rate is in hertz (times a second).
- **Trigger**: *Free* runs one wave for every note, so a chord wobbles together. *Key* starts it afresh with each note.
- **Fade In**: the movement starts gently and builds, like a singer's late vibrato.

In the app: the **LFO 1** and **LFO 2** cards on the Motion page · [see them in Every knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html#c-motion-lfo-1)

## 6. Two oscillators, sub, unison

Two oscillators at exactly the same pitch just sound louder. Tune one a few **cents** away (100 cents is a semitone) and their peaks drift in and out of line. The sound swells slowly and feels wider. That's **detune**.

- **Osc 2 Coarse** moves Osc 2 in semitones: +7 is a fifth up, −12 an octave down. **Fine** moves it in cents.
- **Sub**: a third oscillator one octave below Osc 1, square or sine. Weight you feel more than hear.
- **Unison**: up to seven copies of each oscillator, detuned from each other (**Unison Detune**) and spread left and right (**Unison Spread**). Thick and wide.

In the app: the **Oscillator 1**, **Oscillator 2** and **Sources** cards · [see them in Every knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html#c-sound-osc-2)

## 7. Noise, FM, ring mod, fold, drive

Five ways to add harmonics or grit before the filter. All are off until you turn them up.

### Noise

Hiss: every pitch at once, at random. A little is breath and air; a lot is wind. **White** is bright; **pink** darker, like rain.

### FM

Osc 2 shakes Osc 1’s pitch very fast. That makes new tones between the harmonics: bells and metal.

### Ring mod

Osc 1 times Osc 2. For two sines you hear their sum and their difference, not the notes themselves: metallic, bell-like.

### Fold

When the wave gets too tall it folds back on itself. Each fold adds harmonics: from a glow to a snarl.

### Drive

Pushes the wave harder into the filter until its tops round off. Warmth first, then grit.

In the app: the **Sources** card; Drive is on the **Filter** card · [see them in Every knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html#c-sound-sources)

## 8. The effects

After the notes come six effects, always in this order. Each has an on switch and a **Mix**: how much of the effect you hear against the dry sound.

### Crush

Fewer bits and a lower sample rate: lo-fi grit, like an old game console.

### Distortion

Squashes the wave’s peaks. *Warm* is tape-like, *Hard* edgy, *Fuzz* thick and broken.

### Chorus

Copies of the sound, slightly delayed and swaying: wide and shimmering.

### Phaser

Notches that sweep through the sound: a swoosh.

### Delay

Echoes. With Sync on they land on the beat; Ping-Pong bounces them left and right.

### Reverb

A room, from a closet to a cathedral. Decay is how long it rings.

In the app: the **Effects** page, one card each · [see them in Every knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html#c-effects-crush)

## 9. The four macros

A macro is one knob that turns several others at once. At zero it does nothing at all. Here is **Tone**:

### Tone · Brighter

Opens the filter (up to 3 octaves), lifts the resonance a little, and adds the wavefolder for glassy overtones.

### Space · Bigger

Brings in the reverb, longer and larger. From a quarter of the way up, the delay’s echoes join.

### Grit · Dirtier

Adds drive before the filter and fades in the distortion. From 40 % up, a crush joins.

### Wobble · Moving

A wobble on the cutoff in eighth notes at the tempo, with a little vibrato and tremolo.

In the app: the four knobs on every screen, and the **Macros** card on the Motion page · [see them in Every knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html#c-motion-macros)

## 10. Where the photo comes in

A photo plays through this same synth. In **Scan**, Osc 1 plays a row of your photo as its wave: a smooth row is a soft wave, a busy row a jagged one, brighter and buzzier, like a saw. When the photo comes in, it also sets the filter, envelopes and effects around it, once. **Strike** and **Space** go further: the photo becomes an object you hit, and it rings. Read [How a photo becomes a sound](https://redthoroughbred.github.io/redsynth/guide/photo.html#how), or watch it step by step in [How it works](https://redthoroughbred.github.io/redsynth/how.html).

In the app: the **Photo** page · [see them in Every knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html#c-photo-picture)

[BeforeSounds and the synth](https://redthoroughbred.github.io/redsynth/guide/sounds.html)[NextEvery knob](https://redthoroughbred.github.io/redsynth/guide/knobs.html)
