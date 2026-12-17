#!/usr/bin/env python3
"""Writes redsynth/ideas.html ("Things you can do with RedSynth Pad") from IDEAS below.

The page shell (head, header, footer) is copied from redsynth/support.html so it stays
in step with the rest of the site. Every picture and film is one the site already
shows (redsynth/assets), made from the app's own screens and engine.

    python3 tools/build-ideas-redsynth.py && python3 tools/build-ai-docs.py tools/ai-docs-redsynth.json
"""
import html
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "redsynth"
BASE = "https://redthoroughbred.github.io/redsynth"
FILL = {
    "docs": BASE + "/llms-full.txt",
    "guide": BASE + "/guide/llms-full.txt",
    "how": BASE + "/how.md",
    "knobs": BASE + "/guide/knobs.md",
    "basics": BASE + "/guide/basics.md",
}

CATS = [
    ("start", "Your first ten minutes", "a photo in, a sound out, and where to look next"),
    ("photo", "Photos into instruments", "what a picture sets, and how to steer it"),
    ("play", "Playing it", "fingers, a trackpad, a keyboard"),
    ("make", "Beats, loops and samples", "the parts of a song, made on the pad"),
    ("space", "Spaces and Sculpt", "two or three photos as a room, and a brush for the sound"),
    ("mac", "Mac, GarageBand and Logic", "the same instrument as an Audio Unit"),
    ("learn", "Learn with an AI tutor", "the guide on this site, read with your AI"),
    ("ai", "Experiments: an AI at the controls", "not features of the app; things you can set up yourself"),
]

# shot = assets/<path> · film = assets/films/<name>-web.mp4 with its poster · art = text in an empty frame
# Prompts: [square brackets] are the reader's own details; {guide} etc. are filled in from FILL.
IDEAS = [
    dict(cat="start", id="first-minute", title="Your first photo, played in a minute",
         shot="guide/first-photo.webp", cap="A photo turned into a sound, with its four knobs",
         text="Pick any picture and the app takes it apart in front of you, then hands you a pad to play it on. Nothing to set up first.",
         steps=["Tap <b>Photo</b> and choose a picture (on a Mac, drop it on the window).",
                "Watch the breakdown: the app shows what it read from the photo.",
                "Play the pad, then turn <b>Tone</b>, <b>Space</b>, <b>Grit</b> and <b>Wobble</b>."],
         more="guide/#first",
         prompt="Read {guide} (the RedSynth Pad guide). I just installed RedSynth Pad on my [iPhone / iPad / Mac]. Walk me through my first ten minutes, one step at a time, and wait for me to say \"done\" before the next step."),
    dict(cat="start", id="find-a-sound", title="Find a sound by a word",
         shot="sounds-search.webp", cap="Searching the library for “glass”",
         text="Under the photo is a full synthesizer with 144 built-in sounds. Search them by a word, keep the ones you like in My sounds.",
         steps=["Open <b>Sounds</b> (on an iPhone, tap the sound's name).",
                "Search a word: glass, warm, bass, rain.",
                "Keep a sound you changed with <b>Save</b>."],
         more="guide/sounds.html#library",
         prompt="Read {guide} (the RedSynth Pad guide). I'm making [a slow lo-fi track]. Which kinds of built-in sounds should I try first, which of the four macros should I turn on each, and how do I keep my versions in My sounds?"),
    dict(cat="start", id="go-back", title="Go back to an earlier photo sound",
         shot="sounds-photos.webp", cap="Your photos, the newest first",
         text="Every photo you play is kept as you left it: its knobs, its line, its sculpt. The app keeps the newest 24; save one in My sounds to keep it for good.",
         steps=["Open <b>Sounds</b>.",
                "Under <b>Your photos</b>, tap the one you want.",
                "<b>All your photos</b> opens the rest."],
         more="guide/howto.html#your-photos",
         prompt="Read {guide} (the RedSynth Pad guide). Help me turn [10] photos from [a trip / my street / my garden] into a \"sound album\": which pad mode and instrument to try with each kind of photo, and how to keep the best ones in My sounds so they aren't pushed out after 24."),

    dict(cat="photo", id="seven", title="One photo, seven instruments",
         shot="r3-strike.webp", cap="A photo struck: its pattern becomes the tones that ring",
         text="The photo picks one of seven instruments from twelve things it measures: a ringing object, a plucked string, a ladder bass, a clean lead, a bowed string, an organ or a breathy flute. You can pick another.",
         steps=["Open the <b>How the photo plays</b> menu (it appears once a photo is in).",
                "Under <b>Strike</b>, choose what the photo strikes as.",
                "Hold a chord and switch between them."],
         more="guide/photo.html#roles",
         prompt="Read {how} (how RedSynth Pad turns a photo into an instrument). Here's a photo I'm about to use: [describe it: its colours, how busy it is, light or dark, strong lines]. Which of the seven instruments do you think it will pick, which other one should I try on it, and why?"),
    dict(cat="photo", id="shoot-for-sound", title="Take photos for the sound in your head",
         shot="r3-read.webp", cap="Each row of the photo becomes a wave",
         text="It doesn't find a hidden sound in a picture: each part of the photo sets one part of the instrument. Once you know which part sets what, you can go out and shoot for a sound.",
         steps=["Read <a href=\"how.html\">How it works</a> once.",
                "Shoot a few photos with one idea in mind: busy, smooth, warm, cold.",
                "Play them side by side and listen for the difference."],
         more="how.html",
         prompt="Read {how} (how RedSynth Pad turns a photo into an instrument). I want a sound that is [soft and warm, like a pad under a song]. Based on what each part of a photo sets, describe 5 photos I could take around [my house] to get close, and say why each should work."),
    dict(cat="photo", id="filters", title="Same photo, six filters",
         shot="breakdown-tiles.jpg", cap="The breakdown: what the app reads from a photo",
         text="A filter changes the picture and so the instrument: Original, Cartoon, Sketch, Dream, Spectrum or Thermal. Each says in a line what you'll hear.",
         steps=["Open the <b>Photo</b> menu (on an iPhone, the photo button) → <b>Filter</b>.",
                "Pick one; the photo is shown the way it's played.",
                "In a space, each photo has a filter of its own."],
         more="guide/howto.html#filters",
         prompt="Read {guide} (the RedSynth Pad guide). Explain what each of the six photo filters does to the sound, then give me a 5-minute listening exercise: hold one chord and switch filters in an order that makes the differences easy to hear."),
    dict(cat="photo", id="line", title="Make the line move by itself",
         shot="line-slant.webp", cap="The scan line on a slant, and the Line panel",
         text="In Scan, a line reads the photo as a wave: down the rows, across the columns or on a slant, held or moving by itself in eight ways, free or to the beat.",
         steps=["Play the photo as <b>Scan</b> (a new photo starts as Strike: tap <b>Switch to Scan</b>).",
                "Tap the <b>Line</b> pill in the photo's corner.",
                "Pick <b>Down</b>, <b>Across</b> or <b>Slant</b>, then a move and its speed."],
         more="guide/recipes.html#line",
         prompt="Read {guide} (the RedSynth Pad guide). Explain the scan line: which way it can run, the ways it moves by itself, and free vs to the beat. Then give me three settings to try for [a slowly changing drone under a song]."),

    dict(cat="play", id="lanes", title="A melody in Lanes",
         film="film-02-bridge-lanes", cap="A bridge on an iPhone, played in Lanes",
         text="Lanes are single notes in a key, in columns: across is the note, up is brighter. Slide between them and bend.",
         steps=["Choose <b>Lanes</b>.",
                "Set the key and octave in the key bar.",
                "Slide a finger across for a glide."],
         more="guide/pad.html#lanes",
         prompt="Read {guide} (the RedSynth Pad guide). Teach me to play [a simple melody I know, e.g. a nursery tune] on RedSynth Pad's Lanes in [C major]: which key and octave to set, and which lane each note is, step by step."),
    dict(cat="play", id="chords", title="Chords without knowing chords",
         film="film-04-planet-chords", cap="Tap a cell and the photo plays the chord",
         text="Chords puts a whole chord under each finger, in the key you pick. The photo is the instrument that plays them.",
         steps=["Choose <b>Chords</b>.",
                "Pick a key; the cells name their chords.",
                "Tap, hold, and try the same progression on another photo."],
         more="guide/recipes.html#chords",
         prompt="Read {guide} (the RedSynth Pad guide). I don't know music theory. Using RedSynth Pad's Chords mode in [G major], give me 3 chord progressions to tap (by the chord names the cells show), the mood of each, and a rhythm to tap them in."),
    dict(cat="play", id="trackpad", title="A Mac trackpad becomes the pad",
         film="film-01-sunglasses-mac", cap="The same instrument on a Mac",
         text="On a Mac the whole trackpad is the pad, several fingers at once. On a Force Touch trackpad, pressing deeper swells the note.",
         steps=["Rest the pointer over the pad.",
                "Better: <b>Hold the pointer</b> (⌘⇧T). Esc frees it.",
                "Play with two or three fingers."],
         more="guide/howto.html#touch",
         prompt="Read {guide} (the RedSynth Pad guide). Explain how to play RedSynth Pad on my Mac's trackpad: Hold the pointer, how hard a note plays, Force Touch, and three exercises to get comfortable in 10 minutes."),
    dict(cat="play", id="touch-fx", title="Effects under a finger while keys play",
         shot="guide/mode-pad-touch-fx.webp", cap="Touch FX: an effect that lives under your finger",
         text="Touch FX turns the pad into one big effect control. Play keys or a loop with one hand and shape the sound with the other.",
         steps=["Play something: a keyboard, or a loop.",
                "Choose <b>Touch FX</b>: six tiles, Filter, Delay, Repeat, Gate, Crush and Reverb.",
                "Pick one, then touch and move on the pad."],
         more="guide/recipes.html#touchfx",
         prompt="Read {guide} (the RedSynth Pad guide). I have a MIDI keyboard and an [iPad / Mac]. How do I play keys with one hand while I shape the sound on Touch FX with the other, and what should I try first?"),
    dict(cat="play", id="keyboard", title="Plug in a keyboard, nothing to set up",
         shot="instrument-mac.jpg", cap="RedSynth Pad on a Mac; the strip under the pad lights the keys",
         text="Any MIDI keyboard your device sees just plays: velocity, pitch and mod wheels, a sustain pedal. Channel 10 plays the drums, channel 11 the sample slots, and MPE gives each finger its own bend.",
         steps=["Plug in a USB keyboard (Bluetooth: see the guide).",
                "Play: the strip names the chord.",
                "Turn on <b>MPE Zone</b> for an MPE controller."],
         more="guide/hosts.html#midi",
         prompt="Read {guide} (the RedSynth Pad guide). My MIDI keyboard is [model, with or without pads and knobs]. Tell me what works with RedSynth Pad out of the box (keys, wheels, pedal, channel 10 drums, channel 11 sample slots, MPE), and a simple setup to play drums on its pads and the photo on its keys."),
    dict(cat="play", id="colours", title="Light the pad your way",
         shot="pad-colours-picker.webp", cap="The pad's colours: nine schemes",
         text="Nine colour schemes for the pad's light, from the photo's own colours to amber, ice or phosphor, with a glow and a trail you set.",
         steps=["Open the pad's colours.",
                "Pick a scheme: Photo, One colour, Gradient and six more.",
                "Turn the glow and trail up for a dark room."],
         more="guide/pad.html#colours",
         prompt="Read {guide} (the RedSynth Pad guide). I'm going to play RedSynth Pad [on an iPad, for friends, in a dim room]. Suggest pad colour settings, a pad mode and three photos that would look and sound good together."),

    dict(cat="make", id="beat", title="Record a beat and play over it",
         shot="loop-editor.jpg", cap="The Loop Editor with a recorded part",
         text="Nine synthesized drums, a loop deck and a Loop Editor. Record a drum loop, put it on the grid, and play the photo over it.",
         steps=["<b>Loops</b> → Loop Editor → <b>New</b> → Drums, 1 or 2 bars.",
                "Record, switch to <b>Drums</b> and play; each pass adds on top.",
                "<b>Assign to a cell</b>, then play over it."],
         more="guide/recipes.html#beat",
         prompt="Read {guide} (the RedSynth Pad guide). Walk me through recording a 2-bar beat in Drums, putting it on the Loops grid, then recording a melody loop over it. One step at a time; wait for me to say \"done\"."),
    dict(cat="make", id="chops", title="Chop your voice across sixteen pads",
         shot="sample-editor.jpg", cap="The Sample Editor, slicing a beat",
         text="Record or import a sample, slice it, and fill the sixteen pads of Samples. Your voice, a beat or a field recording becomes an instrument.",
         steps=["<b>Samples</b> → record (the device asks for the microphone) or import.",
                "Slice it and fill the pads.",
                "Play it, or record it as a loop."],
         more="guide/recipes.html#chops",
         prompt="Read {guide} (the RedSynth Pad guide). I want to record myself saying [a short phrase] and chop it across the 16 sample pads. Explain recording vs importing, slicing, and how to play the slices as a beat."),
    dict(cat="make", id="send", title="Send a sound to a friend",
         art="Bridge planet.redsynth", cap="One file, named after the sound",
         text="A sound you made goes as one <code>.redsynth</code> file by AirDrop, Messages, Mail or Files. It carries the sound's photos inside, so send it to people you'd show the photo to.",
         steps=["<b>Save</b> → <b>Send this sound…</b>.",
                "They tap it (iPhone, iPad) or double-click it (Mac).",
                "It joins their My sounds and plays."],
         more="guide/recipes.html#send",
         prompt="Read {guide} (the RedSynth Pad guide). I want to send a sound I made to a friend who also has RedSynth Pad. Explain Send this sound…, what the .redsynth file carries, and how they open it on iPhone, iPad or Mac."),

    dict(cat="space", id="space", title="Two photos become a room",
         film="film-03-space", cap="A space from photos, played on an iPhone",
         text="Add a second photo and the two become a 3D space: a block you strike, with a loop of light you move through it by hand.",
         steps=["Play one photo, then add a second.",
                "Strike the block and listen to the room.",
                "Move the loop of light through it by hand."],
         more="guide/space.html#make",
         prompt="Read {guide} and {how} (RedSynth Pad's guide and how it works). Explain Space in plain words (what the block is, what striking it does, the loop of light), then suggest 3 pairs of photos that would make interesting rooms, and why."),
    dict(cat="space", id="three", title="Stack three photos into one space",
         shot="space-three.webp", cap="A sunset, an aurora and dunes as one space",
         text="Up to three photos make one space, each with its own filter. The loop of light runs through the cloud between them.",
         steps=["Make a space from two photos.",
                "Add a third.",
                "Give each photo a filter of its own."],
         more="guide/recipes.html#space",
         prompt="Read {guide} (the RedSynth Pad guide). I want a space for [a slow ambient intro]. Suggest three kinds of photos to stack, a filter for each, and how to play the space for 30 seconds without it sounding busy."),
    dict(cat="space", id="sculpt-photo", title="Paint on a photo and hear every stroke",
         shot="sculpt-photo.webp", cap="Sculpt: the photo, painted on",
         text="Sculpt is a brush for the sound. On one photo you paint colours and ripples that become tones, and you hear each stroke as you make it.",
         steps=["Tap <b>Sculpt</b> (the brush).",
                "Paint colours or ripples while a note rings.",
                "Undo goes one stroke at a time; <b>Back to the photo</b> takes every touch off."],
         more="guide/recipes.html#sculpt",
         prompt="Read {guide} (the RedSynth Pad guide). Give me a 10-minute Sculpt exercise on one photo: what each brush does to the sound, what to listen for after each stroke, and how to undo."),
    dict(cat="space", id="sculpt-space", title="Paint materials into a space",
         shot="sculpt-space.webp", cap="A space with materials painted into it",
         text="In a space, Sculpt paints five materials into the block, down to one point of a 64 × 64 × 64 block, and the block's model is solved again after each stroke.",
         steps=["Make a space, then tap <b>Sculpt</b>.",
                "Pick a material and paint into the block.",
                "Strike it and listen."],
         more="guide/space.html#sculpt",
         prompt="Read {guide} (the RedSynth Pad guide). Explain the materials I can paint into a space with Sculpt and what each does to the sound. Then suggest a room to build for [a bell-like intro]."),

    dict(cat="mac", id="garageband", title="A photo instrument in GarageBand",
         shot="audio-unit.jpg", cap="The same instrument, as an Audio Unit",
         text="RedSynth Pad is also an AUv3 Audio Unit. Load it on a Software Instrument track, give it a photo, and record. The photo is saved inside the song.",
         steps=["Open RedSynth Pad once, then GarageBand.",
                "A <b>Software Instrument</b> track → Smart Controls (B) → the instrument slot → <b>AU Instruments › RedSynth › RedSynth Pad</b>.",
                "Give it a photo and play."],
         more="photo-instrument-in-logic-pro-or-garageband.html",
         prompt="Read {docs} (RedSynth Pad's docs). Walk me through loading RedSynth Pad as an Audio Unit in GarageBand on my [Mac / iPad], giving it a photo, and recording 8 bars. What is saved with my song?"),
    dict(cat="mac", id="automate", title="Record a knob's movement in Logic Pro",
         shot="au-panel.jpg", cap="The plugin's panel in a music app",
         text="Every control can be automated by the host, so a knob can move by itself across a song: Space opening up in a chorus, Grit on a drop.",
         steps=["Load the Audio Unit on a track.",
                "Turn on automation and pick a control.",
                "Draw or record its movement."],
         more="guide/hosts.html#automate",
         prompt="Read {guide} (the RedSynth Pad guide). In Logic Pro, how do I record automation of a RedSynth Pad control (for example Space) over 16 bars, and which controls are best to automate for a build-up?"),

    dict(cat="learn", id="sound-design", title="Design a sound with an AI, control by control",
         shot="editor-mac.webp", cap="Edit: every control of the sound",
         text="Edit has 176 controls on six pages, with the same names as the guide's Every knob page. Hand that page to an AI and ask for a sound.",
         steps=["Open <b>Edit</b> (its own window on a Mac).",
                "Search a control by name.",
                "Save what you made in My sounds."],
         more="guide/knobs.html",
         prompt="Read {knobs} (every control in RedSynth Pad's Edit, with ranges). Give me settings, page by page, for [a warm brass pad], using only controls on that page, and tell me which three to move first if it's too bright."),
    dict(cat="learn", id="basics", title="Learn synthesis, one idea a day",
         art="Wave · filter · envelope · LFO", cap="Synth basics, each with a drawing and a sound",
         text="The guide's Synth basics page explains what the knobs mean, one idea at a time, with a drawing and a sound for each. An AI can turn it into a short course around the app.",
         steps=["Read <a href=\"guide/basics.html\">Synth basics</a>.",
                "Try each idea in Edit.",
                "Ask your AI to quiz you."],
         more="guide/basics.html",
         prompt="Read {basics} (synth basics: what the knobs mean). Be my synth tutor for 10 days: one idea a day from that page, a 5-minute exercise in RedSynth Pad for it, and one question to check I got it."),
    dict(cat="learn", id="fixes", title="Fix it in a minute",
         art="No sound? Start here.", cap="Fixes, questions and words, in the guide",
         text="Most problems have a one-line fix in the guide: no sound, the trackpad doesn't play, a music app doesn't list the plugin.",
         steps=["Open <a href=\"guide/help.html\">Fixes, questions, words</a>.",
                "Start at the top.",
                "Still stuck: write to the developer from Support."],
         more="guide/help.html",
         prompt="Read {guide} (the RedSynth Pad guide). Something's wrong: [describe it: no sound / the trackpad doesn't play / GarageBand doesn't list it]. Go through the fixes in the guide with me, most likely first, one at a time."),

    dict(cat="ai", id="ai-midi", title="An AI that plays it over MIDI", tag="Experiment",
         art="AI → virtual MIDI → RedSynth Pad", cap="Not in the app: a script you set up",
         text="RedSynth Pad plays whatever MIDI it hears. On a Mac, a short script and a virtual MIDI port let an AI assistant write notes and play them into the app or into the Audio Unit in Logic, in time with your song. It has been tried here: an AI wrote short melodies and played them into the Audio Unit in Logic.",
         steps=["Turn on the IAC Driver in Audio MIDI Setup.",
                "Ask your AI for a small script that plays a melody to it.",
                "Point the RedSynth Pad track at that port."],
         more="guide/hosts.html#midi",
         prompt="Read {guide} (the RedSynth Pad guide). I'm on a Mac with RedSynth Pad as an Audio Unit in [Logic Pro / GarageBand]. Help me turn on the IAC Driver in Audio MIDI Setup and write a short [Python] script that plays a melody you write into it, then route it to the RedSynth Pad track. Start with 8 bars in [A minor] at [90] BPM."),
    dict(cat="ai", id="ai-computer", title="An AI at the Mac's controls", tag="Experiment",
         art="An AI that sees the screen and clicks", cap="Computer use: an assistant operating the app",
         text="Some AI assistants can see a Mac's screen and click and type (computer use). They can open RedSynth Pad, drop in a photo, switch instruments and tell you what changed. It's slow and it sees what's on your screen, so close anything private first.",
         steps=["Give the assistant access to RedSynth Pad only.",
                "Ask for one small job at a time.",
                "Stay at the Mac and stop it if it wanders."],
         more="ideas.html#ai",
         prompt="Read {docs} (RedSynth Pad's docs). You can see and use my Mac's screen. Open RedSynth Pad, play the photo [name] from my Pictures folder, and try each of the seven instruments on it from the How the photo plays menu. After each one, tell me what changed on screen. Don't save, send or delete anything."),
]


def fill(text: str) -> str:
    return text.format(**FILL)


def prompt_html(text: str) -> str:
    t = html.escape(fill(text), quote=False)
    return re.sub(r"\[([^\]]+)\]", r"<mark>[\1]</mark>", t)


def media(i: dict) -> str:
    if i.get("film"):
        n = i["film"]
        return ('<div class="idea-media"><video controls playsinline preload="none" '
                f'poster="assets/films/{n}-poster.jpg" aria-label="{html.escape(i["cap"])}">'
                f'<source src="assets/films/{n}-web.mp4" type="video/mp4"></video></div>')
    if i.get("shot"):
        return (f'<div class="idea-media"><img src="assets/{i["shot"]}" alt="{html.escape(i["cap"])}" '
                'loading="lazy" decoding="async"></div>')
    return f'<div class="idea-media soon" aria-hidden="true">{html.escape(i["art"])}</div>'


def card(n: int, i: dict) -> str:
    tag = f' <span class="tag">{i["tag"]}</span>' if i.get("tag") else ""
    steps = "".join(f"<li>{s}</li>" for s in i["steps"])
    # The figure comes after the text in the page, so the Markdown copy reads heading first;
    # CSS (order:-1) still shows it on top of the card.
    return f'''<article class="idea" id="{i["id"]}" data-cat="{i["cat"]}">
<div class="idea-body">
<h3><span class="n">{n:02d}</span> {i["title"]}{tag}</h3>
<p>{i["text"]}</p>
<ol>{steps}</ol>
<a class="more" href="{i["more"]}">How, step by step →</a>
<div class="prompt"><div class="prompt-h"><span>Prompt for your AI</span><button type="button" class="ai-btn" data-copy-text>Copy</button></div><pre>{prompt_html(i["prompt"])}</pre></div>
</div>
<figure class="idea-fig">{media(i)}<figcaption>{html.escape(i["cap"])}</figcaption></figure>
</article>'''


def page() -> str:
    shell = (SITE / "support.html").read_text()
    head, rest = shell.split('<main id="main"', 1)
    foot = rest[rest.index("</main>") + len("</main>"):]
    title = "Things you can do with RedSynth Pad"
    desc = ("Ideas for RedSynth Pad, each with a picture or film and a ready prompt to paste into an AI "
            "assistant with the app's docs: photos into instruments, beats, spaces, Sculpt, GarageBand, and AI experiments.")
    head = re.sub(r"<title>.*?</title>", f"<title>{title} · RedSynth Pad</title>", head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', head)
    head = head.replace("redsynth/support.html", "redsynth/ideas.html").replace("redsynth/support.md", "redsynth/ideas.md")
    head = head.replace(' aria-current="page"', "")
    n = 0
    body = []
    for key, name, sub in CATS:
        items = [i for i in IDEAS if i["cat"] == key]
        cards = []
        for i in items:
            n += 1
            cards.append(card(n, i))
        body.append(f'<section class="ideas-cat" data-cat="{key}">\n<h2 class="ideas-cat-h">{name}</h2>\n<p>{sub}</p>\n'
                     f'<div class="idea-grid">\n' + "\n".join(cards) + "\n</div>\n</section>")
    chips = '<button type="button" data-filter="all" aria-pressed="true">All {}</button>'.format(len(IDEAS)) + "".join(
        f'<button type="button" data-filter="{k}" aria-pressed="false">{name}</button>' for k, name, _ in CATS)
    main = f'''<main id="main" class="plain ideas-page">
<h1>Things you can do with RedSynth Pad</h1>
<p class="lede">{len(IDEAS)} ideas, from your first photo to a song in Logic. Each has a picture or a film from the app, the steps, and a prompt to paste into an AI assistant with these docs, so it can coach you through it.</p>
<!-- ai-share --><!-- /ai-share -->

<h2 id="ai">Four ways to use AI with RedSynth Pad</h2>
<div class="ways">
<div class="way"><i>01</i><b class="t">Copy for AI</b>Every docs page has a <b>Copy for AI</b> button. It copies the page as plain text; paste it into any assistant and ask.</div>
<div class="way"><i>02</i><b class="t">All the docs, one file</b>Give an assistant <a href="llms-full.txt">llms-full.txt</a> (the site) or <a href="guide/llms-full.txt">guide/llms-full.txt</a> (the guide). Tools that look for <a href="llms.txt">llms.txt</a> find the index there.</div>
<div class="way"><i>03</i><b class="t">Ready prompts</b>Each idea below ends in a prompt that already links the right docs. Fill in the <mark>[brackets]</mark> with your own details.</div>
<div class="way"><i>04</i><b class="t">An AI at the controls</b>RedSynth Pad has no AI inside and no network access. You can still let an AI play it over MIDI, or operate it on a Mac: see the <a href="#ai-midi">experiments</a>.</div>
</div>
<p class="note-box">These pages send nothing about you. <b>Copy for AI</b> puts text on your clipboard; <b>Open in Claude</b> opens a new chat with the page's address in the prompt. RedSynth Pad has no Siri or Shortcuts actions yet.</p>

<nav class="idea-filter" aria-label="Show ideas">{chips}</nav>
{chr(10).join(body)}
</main>'''
    return head + main + foot


if __name__ == "__main__":
    out = page()
    (SITE / "ideas.html").write_text(out)
    print(f"wrote redsynth/ideas.html: {len(IDEAS)} ideas, {len(out):,} bytes")
