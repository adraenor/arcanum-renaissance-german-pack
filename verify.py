"""Check the complete German language pack and its archive."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import unicodedata
from zipfile import ZipFile

from build import check_catalogue


def require(condition, message):
    if not condition:
        raise ValueError(message)


def timestamp(value):
    require(re.fullmatch(r'\d\d:[0-5]\d:[0-5]\d,\d{3}', value), value)
    hours, minutes, seconds, ms = map(int, re.split('[:,]', value))
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + ms


def captions(path):
    blocks = path.read_text('utf8').strip().split('\n\n')
    last = 0
    for i, block in enumerate(blocks, 1):
        number, timing, line = block.split('\n', 2)
        start, end = map(timestamp, timing.split(' --> '))
        require(int(number) == i and last <= start < end and line.strip(), str(path))
        last = end
    return len(blocks)


def verify(root):
    meta = json.loads((root / 'pack.json').read_bytes())
    for k, expected in dict(locale='de', editions=['en'], encoding='utf-8',
                            uap='2.0.2', hotfix='1.2.0', modules=['Arcanum']).items():
        require(meta[k] == expected, k)
    require(tuple(map(int, meta['minimum'].split('.'))) >= (2, 7, 4), 'SRT minimum')
    raw = (root / 'interface.tsv').read_bytes()
    require(check_catalogue(raw) == 1269, 'Incomplete interface')
    ui = dict(line.split('\t') for line in raw.decode().splitlines())
    require(ui['Play'] == 'Spielen' and ui['en'] == 'de', 'Wrong language')
    require({'Allies: AI', 'Allies: you', 'Log'} <= ui.keys(), 'Missing combat controls')
    for key, value in ui.items():
        pad = r'\[(?:[A-Z]+[0-9]?|Right|Down|Up|Left|Steam|DeckX|View|D-pad)\]'
        require(re.findall(pad, key) == re.findall(pad, value), key)
    for path in root.rglob('*'):
        if path.suffix in {'.srt', '.mes', '.dlg', '.tsv'}:
            text = path.read_text('utf8')
            require(text and '\ufffd' not in text and unicodedata.is_normalized('NFC', text), path)
            if path.suffix == '.dlg':
                for line in text.splitlines():
                    if re.match(r'^\s*\{\d+\}', line):
                        fields = 6 if re.fullmatch(r'0304[2-5].*_stone_exa\.dlg', path.name) else 7
                        require(len(re.findall(r'\{[^{}]*\}', line)) == fields, f'{path} {line[:10]}')
    movies = root / 'module/movies'
    require(sum(captions(p) for p in movies.glob('*.srt')) == 86, 'Movie cues')
    require((movies / '02112.1.srt').is_file(), 'Second audio track')
    for ext, count in [('mp3', 2719), ('dlg', 715), ('mes', 94), ('srt', 51)]:
        require(len(list(root.rglob('*.' + ext))) == count, f'Incomplete pack: {ext}')
    slides = root / 'module/sound/speech/slide'
    for i in range(1, 47):
        srt = slides / f'v{i}_m.srt'
        require(srt.with_suffix('.mp3').is_file() and captions(srt), srt)
    return meta


def verify_zip(path):
    with ZipFile(path) as archive:
        manifest = json.loads(archive.read('pack.json'))
        files = manifest['files']
        require(sorted(archive.namelist()) == sorted([*files, 'pack.json']), 'ZIP layout')
        for name, sha in files.items():
            require(hashlib.sha256(archive.read(name)).hexdigest() == sha, name)
            require(hashlib.sha256((Path('pack') / name).read_bytes()).hexdigest() == sha, name)
    expected = path.with_name('SHA256SUMS.txt').read_text('ascii').strip()
    require(expected == f'{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}', 'ZIP digest')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    meta = verify(Path('pack'))
    verify_zip(Path('dist') / f"arcanum-de-{meta['version']}.zip")
    print('German sources and ZIP OK')
