#!/usr/bin/env python3
"""Validate a Jekyll build and optionally compare each page with the live site."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import urllib.parse
import urllib.request

ORIGIN = 'https://genesiscipher-labs.github.io'
ROUTES = ['/', '/get/', '/cities/', '/track/', '/privacy/', '/terms/', '/privacy/android/',
          '/terms/android/', '/pact/', '/pact/support/', '/pact/privacy/',
          '/pact/android/privacy/', '/pact/terms/', '/pact/ugc-invoice-template/',
          '/go/', '/ghost/', '/home/', '/404.html']
# Fragment-driven pages have separate headings for their alternate states.
STATE_HEADINGS = {'/go/': 2, '/ghost/': 2, '/home/': 3}
STORE_LINKS = {
    '/get/': ('https://apps.apple.com/app/id6775227516',
              'https://play.google.com/store/apps/details?id=com.genesiscipher.homesafe'),
    '/pact/': ('https://apps.apple.com/app/id6790888314',
               'https://play.google.com/store/apps/details?id=com.genesiscipher.pact'),
}


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.hidden = 0
        self.words = []
        self.links = []
        self.ids = set()
        self.h1s = 0
        self.description = False
        self.title = False
        self.blocks_indexing = False
        self.share_image = None
        self.videos = []
        self.active_video = None
        self.assets = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style'):
            self.hidden += 1
        if tag == 'h1':
            self.h1s += 1
        if tag == 'title':
            self.title = True
        if tag == 'meta' and a.get('name') == 'description' and a.get('content'):
            self.description = True
        if tag == 'meta' and a.get('name', '').lower() in ('robots', 'googlebot'):
            directives = re.split(r'[,\s]+', a.get('content', '').lower())
            self.blocks_indexing |= 'noindex' in directives or 'none' in directives
        if tag == 'meta' and a.get('property') == 'og:image':
            self.share_image = a.get('content')
        if 'id' in a:
            self.ids.add(a['id'])
        if tag == 'a' and 'href' in a:
            self.links.append(a['href'])
        if tag == 'link' and a.get('rel') == 'stylesheet':
            self.assets.append(a.get('href', ''))
        if tag == 'script' and 'src' in a:
            self.assets.append(a['src'])
        if tag == 'video':
            self.active_video = {'attributes': a, 'sources': []}
            self.videos.append(self.active_video)
            self.assets.append(a.get('poster', ''))
        if tag == 'source' and self.active_video is not None and a.get('type') == 'video/mp4':
            self.active_video['sources'].append(a.get('src', ''))
            self.assets.append(a.get('src', ''))

    def handle_endtag(self, tag):
        if tag == 'video':
            self.active_video = None
        if tag in ('script', 'style'):
            self.hidden -= 1

    def handle_data(self, value):
        if not self.hidden:
            self.words.extend(value.split())


def check_pilot_links(page):
    subjects = {'HomeSafe workplace pilot', 'HomeSafe university pilot', 'Pact agency pilot'}
    for link in page.links:
        url = urllib.parse.urlsplit(link)
        if url.scheme != 'mailto' or url.path != 'genesiscipherlabs@gmail.com':
            continue
        fields = urllib.parse.parse_qs(url.query)
        if set(fields) == {'subject', 'body'} and len(fields['subject']) == 1 and fields['body'][0].strip():
            subjects.discard(fields['subject'][0])
    return [f'Missing email draft for {subject}' for subject in sorted(subjects)]


def output_path(build, route):
    path = build / route.lstrip('/')
    return path / 'index.html' if route.endswith('/') else path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', default='_site')
    parser.add_argument('--live', action='store_true')
    args = parser.parse_args()
    build = Path(args.build)
    failures = []
    pages = {}
    for route in ROUTES:
        path = output_path(build, route)
        if not path.is_file():
            failures.append('Missing route: ' + route)
            continue
        text = path.read_text()
        page = Page(text)
        pages[route] = page
        if route == '/':
            failures.extend(check_pilot_links(page))
            if page.blocks_indexing:
                failures.append('The app directory blocks search indexing')
            for product, (apple_url, _) in STORE_LINKS.items():
                if apple_url not in page.links or product not in page.links:
                    failures.append(f'The app directory is missing a store or product link for {product}')
        if route in STORE_LINKS:
            if page.blocks_indexing:
                failures.append(f'{route}: product page blocks search indexing')
            image = urllib.parse.urlsplit(page.share_image or '')
            if image.netloc != urllib.parse.urlsplit(ORIGIN).netloc or not output_path(build, image.path).is_file():
                failures.append(f'{route}: missing publicly addressable share image')
            sources = {src for video in page.videos for src in video['sources'] if src}
            if len(page.videos) != 2 or len(sources) != 2 or not {'demo-iphone', 'demo-android'} <= page.ids:
                failures.append(f'{route}: expected separate iPhone and Android walkthroughs')
            for video in page.videos:
                attrs = video['attributes']
                if (len(video['sources']) != 1 or attrs.get('preload') != 'none' or 'autoplay' in attrs
                        or not {'controls', 'playsinline'} <= attrs.keys() or not attrs.get('aria-label')):
                    failures.append(f'{route}: expected an accessible, on-demand walkthrough')
            for asset in page.assets:
                url = urllib.parse.urlsplit(urllib.parse.urljoin(ORIGIN + route, asset))
                if not asset or (url.netloc == image.netloc and not output_path(build, url.path).is_file()):
                    failures.append(f'{route}: missing player asset {asset!r}')
        for store_url in STORE_LINKS.get(route, ()):
            if store_url not in page.links:
                failures.append(f'{route}: missing download link to {store_url}')
        if page.h1s != STATE_HEADINGS.get(route, 1) or not page.title:
            failures.append(f'{route}: unexpected heading count or missing title')
        if route not in STATE_HEADINGS and route != '/track/' and not page.description:
            failures.append(f'{route}: missing description')
        if '{{' in text or '{%' in text:
            failures.append(f'{route}: unrendered Liquid')
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
            data = json.loads(block)
            for node in data.get('@graph', []):
                if node.get('@type') == 'FAQPage':
                    visible = ' '.join(page.words)
                    for item in node['mainEntity']:
                        if item['name'] not in visible or item['acceptedAnswer']['text'] not in visible:
                            failures.append(f'{route}: structured FAQ differs from visible content')
                if node.get('@type') == 'MobileApplication':
                    areas = {area['name'] for area in node['areaServed']}
                    if not {'San Francisco', 'New York City', 'Los Angeles', 'Chicago', 'Seattle'} <= areas:
                        failures.append('HomeSafe structured coverage omits supported US cities')
    for route, page in pages.items():
        for href in page.links:
            url = urllib.parse.urlsplit(urllib.parse.urljoin(ORIGIN + route, href))
            if url.scheme not in ('http', 'https') or url.netloc != urllib.parse.urlsplit(ORIGIN).netloc:
                continue
            path = output_path(build, urllib.parse.unquote(url.path))
            if not path.is_file():
                failures.append(f'{route}: broken link {href}')
            elif url.fragment and urllib.parse.unquote(url.fragment) not in Page(path.read_text()).ids:
                failures.append(f'{route}: missing fragment {href}')
    for internal in ['RELEASE_AVAILABILITY.md', 'content-sync.json', 'tools', 'README.md', 'Gemfile']:
        if (build / internal).exists():
            failures.append('Internal file published: ' + internal)
    if args.live:
        def fetch(route):
            request = urllib.request.Request(ORIGIN + route, headers={'Cache-Control': 'no-cache'})
            with urllib.request.urlopen(request, timeout=30) as response:
                live_text = response.read().decode()
            # These pages ship inline behavior. Matching words alone can hide an old script.
            if route in STATE_HEADINGS or route == '/track/':
                return route, live_text == output_path(build, route).read_text()
            actual = Page(live_text)
            expected = pages[route]
            matches = actual.words == expected.words and actual.links == expected.links
            if route in STORE_LINKS:
                matches = matches and not actual.blocks_indexing and actual.share_image == expected.share_image
            return route, matches
        with ThreadPoolExecutor(max_workers=5) as pool:
            for route, same in pool.map(fetch, pages):
                if not same:
                    failures.append('Live page differs from verified build: ' + route)
    if failures:
        print('\n'.join('FAIL: ' + failure for failure in failures), file=sys.stderr)
        return 1
    print(f'PASS: {len(pages)} routes, internal links, metadata, FAQ consistency and private-file exclusions' + ('; live content matches' if args.live else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
