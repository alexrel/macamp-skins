"""Build an editable NeoX contour and material study. Usage: python3 study.py NeoX.wsz output-dir"""
import base64
import configparser
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

FC = "/Applications/FigCraft.app/Contents/MacOS/figcraft-cli"
WINDOWS = {"Normal": (116, 11, 159), "WindowShade": (14, 2, 12),
           "Equalizer": (116, 5, 66), "EqualizerWS": (14, 4, 24)}


def svg(w, h, content):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{content}</svg>\n')


def window_paths(original, out):
    ini = configparser.ConfigParser()
    with zipfile.ZipFile(original) as src:
        ini.read_string(src.read('NeoX/region.txt').decode('ascii'))
    regions = []
    for name, (h, n, points) in WINDOWS.items():
        counts = list(map(int, ini[name]['NumPoints'].split(',')))
        coords = list(map(int, ini[name]['PointList'].split(',')))
        assert len(counts) == n and len(coords) == 2 * points == 2 * sum(counts)
        xy = iter(zip(coords[::2], coords[1::2]))
        # Preserve winding, including the small overlaps at the frame joints.
        path = ' '.join('M' + 'L'.join('%d %d' % next(xy) for _ in range(k)) + 'Z' for k in counts)
        file = out / f'{name}.svg'
        file.write_text(svg(275, h, f'<path id="{name}" fill="#ffffff" fill-rule="nonzero" d="{path}"/>'))
        data = re.search(' d="([^"]+)"', file.read_text())[1]
        polys = [re.findall(r'-?\d+', group) for group in re.findall('M([^Z]+)Z', data)]
        lengths = [len(p) // 2 for p in polys]
        numbers = [i for p in polys for i in p]
        assert counts == lengths and coords == list(map(int, numbers))
        regions.append(f'[{name}]\nNumPoints={",".join(map(str, lengths))}\nPointList={",".join(numbers)}\n')
    (out / 'region.txt').write_bytes('\n'.join(regions).replace('\n', '\r\n').encode('ascii'))


def figcraft(out, frames, title='NeoX HD'):
    def run(*args):
        return subprocess.check_output([FC, *map(str, args)], text=True)

    commands = [{'command': 'page.rename', 'params': {'name': 'NEO X · Contours & bronze'}},
                {'command': 'page.setBackground', 'params': {'color': '#273C50'}}]
    for name, (x, y) in frames.items():
        data = base64.b64encode((out / (name + '.svg')).read_bytes()).decode()
        commands.append({'command': 'file.import', 'params': {
            'name': name + '.svg', 'data': data, 'center': False, 'x': x, 'y': y}})
    temp = out / 'import.json'
    temp.write_text(json.dumps(commands))
    doc = out / f'{title}.figcraft'
    run('run', temp, '--out', doc)
    info = run('info', doc)
    (out / 'nodes.txt').write_text(info)
    ids = {name: i for i, name in re.findall(r'(\d+) FRAME "([^"]+)"', info)}
    for name in frames:
        run('export', doc, '--node', ids[name], '--scale', 4, '--out', out / f'{name}.png')


if __name__ == '__main__':
    source, dest = map(Path, sys.argv[1:])
    dest.mkdir(parents=True, exist_ok=True)
    window_paths(source, dest)
    frames = dict(Normal=(0, 0), WindowShade=(0, 128), Equalizer=(303, 0), EqualizerWS=(303, 128))
    from bronze import gradients, sheets
    for name, (w, h, art) in sheets().items():
        (dest / f"{name}.svg").write_text(svg(w, h, gradients() + art))
    frames.update(MAIN=(0, 166), CBUTTONS=(303, 166), POSBAR=(303, 222))
    frames.update({"Bronze": (0, -76), "Bronze-pressed": (183, -76)})
    figcraft(dest, frames)
