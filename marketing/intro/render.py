"""Record intro.html to an MP4, frame by frame.

  python3 render.py                 # full video -> out/youi-intro.mp4
  python3 render.py --stills 3 15.5 # PNG stills at those seconds -> out/still-*.png

Needs: Python Playwright with a Chromium or Chrome, and ffmpeg.
Set CHROME=/path/to/chrome to use an installed browser instead of Playwright's own.
"""
import asyncio, os, subprocess, sys
from pathlib import Path
from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE / 'out'
FPS = 30
# Scene boundaries in seconds; each scene is encoded on its own, then joined.
SCENES = [0, 5, 12, 19, 27, 37, 43, 48]
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS)]


async def main():
    OUT.mkdir(exist_ok=True)
    async with async_playwright() as p:
        kw = {'args': ['--allow-file-access-from-files']}
        if os.environ.get('CHROME'):
            kw['executable_path'] = os.environ['CHROME']
        browser = await p.chromium.launch(**kw)
        page = await browser.new_page(viewport={'width': 1920, 'height': 1080})
        await page.goto((HERE / 'intro.html').as_uri())
        await page.evaluate('document.fonts.ready')

        if '--stills' in sys.argv:
            for s in sys.argv[sys.argv.index('--stills') + 1:]:
                await page.evaluate(f'render({float(s)})')
                await page.screenshot(path=str(OUT / f'still-{s}.png'))
            await browser.close()
            return

        parts = []
        for i in range(len(SCENES) - 1):
            a, b = SCENES[i], SCENES[i + 1]
            final, tmp = OUT / f'scene{i}.mp4', OUT / f'scene{i}.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS),
                                   '-c:v', 'mjpeg', '-i', '-', *ENC, str(tmp)], stdin=subprocess.PIPE)
            for f in range(round((b - a) * FPS)):
                await page.evaluate(f'render({a + f / FPS})')
                ff.stdin.write(await page.screenshot(type='jpeg', quality=92))
            ff.stdin.close()
            if ff.wait() != 0:
                raise SystemExit(f'ffmpeg failed on scene {i}')
            tmp.rename(final)
            parts.append(final)
            print(f'scene {i}: {a}-{b}s done', flush=True)
        await browser.close()

    (OUT / 'list.txt').write_text(''.join(f"file '{x.name}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(OUT / 'list.txt'),
                    '-c', 'copy', '-movflags', '+faststart', str(OUT / 'youi-intro.mp4')], check=True)
    print('done:', OUT / 'youi-intro.mp4')

asyncio.run(main())
