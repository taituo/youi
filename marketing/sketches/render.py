"""Render every <svg id="..."> in a sketch page to a PNG (2x).

  python3 render.py core-idea.html
  python3 render.py concept-sketches.html

Needs Python Playwright. Set CHROME=/path/to/chrome to use an installed browser.
PNGs land in out/; copy the ones you want to docs/concept/.
"""
import asyncio, os, sys
from pathlib import Path
from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent


async def main(name):
    out = HERE / 'out'
    out.mkdir(exist_ok=True)
    async with async_playwright() as p:
        kw = {'args': ['--allow-file-access-from-files']}
        if os.environ.get('CHROME'):
            kw['executable_path'] = os.environ['CHROME']
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(device_scale_factor=2, viewport={'width': 1260, 'height': 900})
        await pg.goto((HERE / name).as_uri())
        await pg.evaluate('document.fonts.ready')
        await pg.wait_for_timeout(300)
        for el in await pg.query_selector_all('svg[id]'):
            sid = await el.get_attribute('id')
            await el.screenshot(path=str(out / f'{sid}.png'))
            print('wrote', out / f'{sid}.png')
        await b.close()

asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else 'core-idea.html'))
