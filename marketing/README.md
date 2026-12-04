# marketing

Sources for the youi intro video and the concept sketches. Everything is plain HTML, recorded or screenshotted with a headless browser, so it can be changed and rendered again.

## Intro video

`intro/intro.html` is the video itself, written as HTML. `render(t)` draws the frame at second `t`, and nothing else moves the page, so every frame comes out the same each time. Open the file with `#play` at the end of the address to watch it in a browser.

```
cd intro
python3 render.py                    # -> out/youi-intro.mp4 (1920x1080, 30 fps, 48 s)
python3 render.py --stills 15.5 34.5 # check single frames first
```

Each scene is encoded on its own and the scenes are joined without re-encoding. The published copy lives at `docs/media/youi-intro.mp4`.

It uses the same approach as [HyperFrames](https://github.com/heygen-com/hyperframes): HTML in, Chrome captures the frames, FFmpeg encodes. The composition can be moved to HyperFrames later.

| Time | Scene |
|---|---|
| 0–5 s | Title: chat + portal = UI bot |
| 5–12 s | 01 The page opens as usual and works without AI |
| 12–19 s | 02 "This site uses AI to help you." Accept |
| 19–27 s | 03 The site becomes a thread next to your chats |
| 27–37 s | 04 You ask, and the bot builds the page from the site's own parts |
| 37–43 s | One helper, every kind of site: map, pizzeria, tax office, web shop, landing page, housing co-op |
| 43–48 s | End card |

## Sketches

`sketches/core-idea.html` and `sketches/concept-sketches.html` draw the ink sketches in `docs/concept/` with [rough.js](https://roughjs.com/).

```
cd sketches
python3 render.py core-idea.html      # -> out/c1-idea.png, c2-lands.png, c3-base.png
python3 render.py concept-sketches.html
```

## Requirements

Python with Playwright and a Chromium-based browser (`CHROME=/usr/bin/google-chrome` to use an installed one), plus ffmpeg for the video.

`assets/` holds the Inter font (SIL Open Font License 1.1, by the Inter Project Authors) and rough.js (MIT).
