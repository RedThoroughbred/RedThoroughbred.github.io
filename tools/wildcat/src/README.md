# Wildcat Mesh site: how-tos, troubleshooting, guide, glossary

Build: `python3 tools/wildcat/build.py` (check only: `--check`). Python standard library, nothing to install.
It writes `wildcat/how-to/`, `wildcat/fix/`, `wildcat/guide/`, `wildcat/glossary.html`, turns `wildcat/guide.html`
into a door to the chapters, keeps the menu on `index.html` and `privacy.html` in step, and updates `sitemap.xml`.
It stops with a list if a link, an anchor or a button name is wrong.

Moving to a domain: set `WILDCAT_BASE=https://example.com` when building. Only canonical and share links use it;
every link between pages is relative.

## A page
`src/howto/<slug>.txt`, `src/fix/<slug>.txt`, `src/guide/<slug>.txt`. Header lines, a line `---`, then the body.

    title:   the question, as someone would search for it
    desc:    one sentence, 165 characters at most
    answer:  the answer, shown first on the page
    one:     the short path, shown in the index
    needs:   what you need before you start
    nets:    mt mc rn            topic: Connect | Chat | Games | Nodes | Fix
    order:   place within its topic        keys: extra search words
    img:     /assets/x.jpg | alt text | caption        (a real screen of the shipped app only)
    related: other-slug fix:a-fix-slug
    short:, old:   chapters only: menu name, and the old guide.html anchors that should land here

Body: `## Heading`, `1.` steps, `- ` bullets, `!see` what you'll see, `!tip`, `!warn`, `? question` then the
answer on the next line, `| a | b |` tables (first row is the header), `[text](/how-to/slug.html)`.

## Button names
`**Name**` is a name the app shows, and the build checks it against `ui-strings.txt`, which
`ui_strings.py` makes from the shipped source. After an app release: run `ui_strings.py` on the new release,
rebuild, fix what it lists. A name it cannot find goes in `ui-allow.txt` with a note saying where it is in the code.
For bold that is not a button name, write `__like this__`.

The rule: document only what the shipped app does today.
