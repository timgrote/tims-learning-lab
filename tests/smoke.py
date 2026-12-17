"""Exercise the static site with or without a GitHub Pages project prefix."""
from argparse import ArgumentParser
from contextlib import contextmanager
from functools import partial
from hashlib import sha256
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


@contextmanager
def site(url):
    if url:
        yield url.rstrip('/') + '/'
        return
    with TemporaryDirectory() as temp:
        (Path(temp) / 'tims-learning-lab').symlink_to(ROOT / 'docs', target_is_directory=True)
        handler = partial(SimpleHTTPRequestHandler, directory=temp)
        with ThreadingHTTPServer(('127.0.0.1', 0), handler) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                yield f'http://127.0.0.1:{server.server_port}/tims-learning-lab/'
            finally:
                server.shutdown()
                thread.join()


def check(start):
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE'))
        page = browser.new_page(viewport={'width': 1050, 'height': 900})
        errors, bad, requests = [], [], []
        page.on('pageerror', lambda exc: errors.append(str(exc)))
        page.on('response', lambda r: bad.append(r.url) if r.status >= 400 else None)
        page.on('request', lambda r: requests.append(r.url))
        assert page.goto(start).ok
        expect(page.get_by_role('heading', level=1)).to_have_text('Tim’s Learning Lab')
        body = page.locator('body')
        paper = body.evaluate('e => getComputedStyle(e).backgroundColor')
        font = body.evaluate('e => getComputedStyle(e).fontFamily')
        title_font = page.locator('h1').evaluate('e => getComputedStyle(e).fontFamily')
        card = page.locator('.lab-card').evaluate('e => getComputedStyle(e).backgroundColor')
        assert paper not in ('rgba(0, 0, 0, 0)', card)
        page.get_by_role('link', name='Signal and noise').click()
        expect(page.get_by_role('heading', level=1)).to_have_text('Signal and noise')
        expect(page.get_by_role('heading', name='The hard part is knowing the edge')).to_be_visible()
        chart = page.frame_locator('iframe.experiment')
        odds = chart.locator('#prob')
        expect(odds).to_have_text('93.319%')
        expect(body).to_have_css('background-color', paper)
        expect(page.locator('iframe.experiment')).to_have_css('background-color', paper)
        expect(chart.locator('body')).to_have_css('background-color', paper)
        expect(chart.locator('body')).to_have_css('font-family', font)
        expect(chart.locator('h1')).to_have_css('font-family', title_font)
        expect(chart.locator('.panel').first).to_have_css('background-color', card)
        before = list(requests)
        chart.get_by_role('button', name='1 second', exact=True).click()
        expect(odds).to_have_text('50.022%')
        chart.get_by_role('button', name='1 year', exact=True).click()
        expect(odds).to_have_text('93.319%')
        chart.get_by_role('button', name='Return distribution').click()
        expect(chart.locator('#legend')).to_contain_text('Amber band')
        chart.locator('#edge').evaluate("e => { e.value = 0; e.dispatchEvent(new Event('input')); }")
        expect(odds).to_have_text('50.000%')
        chart.get_by_role('button', name='Reset to Taleb').click()
        expect(odds).to_have_text('93.319%')
        page.set_viewport_size({'width': 360, 'height': 800})
        page.mouse.move(0, 0)
        chart.locator('.glossary summary').press('Enter')
        expect(chart.locator('#volatility-help')).to_be_visible()
        expect(chart.locator('label abbr')).to_have_attribute('title', 'percentage points')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert chart.locator('body').evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert requests == before, requests[len(before):]
        with page.expect_download() as result:
            page.get_by_role('link', name='Download the notebook').click()
        content = result.value.path().read_bytes()
        notebook = json.loads(content)
        assert notebook['nbformat'] == 4
        assert all(not c.get('outputs') and c.get('execution_count') is None for c in notebook['cells'])
        local = ROOT / 'docs/labs/signal-and-noise/lab.ipynb'
        assert sha256(content).digest() == sha256(local.read_bytes()).digest()
        page.get_by_role('link', name='Open the chart on its own').click()
        expect(page.locator('#prob')).to_have_text('93.319%')
        expect(body).to_have_css('background-color', paper)
        expect(body).to_have_css('font-family', font)
        assert not errors and not bad, (errors, bad)
        assert {urlsplit(url).netloc for url in requests} == {urlsplit(start).netloc}, requests
        print(f'PASS: {start} — index, lesson, Field note, graph, shared theme, mobile, no extra requests, notebook download')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--url', help='Public site root to test instead of localhost')
    with site(parser.parse_args().url) as url:
        check(url)
