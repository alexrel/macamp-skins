"""Build the editable NeoX document and MacAmp skin from the original NeoX.wsz."""
from pathlib import Path
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile
from player import artwork
from equalizer import equalizer_sheets
from playlist import playlist_sheet
from media import media_sheets
from custom import custom_sheets
from bronze import gradients
from study import figcraft, svg, window_paths


def build(source, dest):
    dest.mkdir(parents=True, exist_ok=True)
    window_paths(source, dest)
    with ZipFile(source) as archive:
        (dest/'viscolor.txt').write_bytes(archive.read('NeoX/viscolor.txt'))
    (dest/'pledit.txt').write_bytes(Path(__file__).with_name('resources').joinpath('PLEDIT.TXT').read_bytes())
    frames = dict(MAIN=(0,0), TITLEBAR=(0,280), POSBAR=(303,222), CBUTTONS=(303,166),
                  SHUFREP=(0,145), MONOSTER=(126,145), PLAYPAUS=(208,145),
                  TEXT=(126,190), NUMS_EX=(126,230), VOLUME=(656,0), BALANCE=(742,0),
                  Normal=(850,0), WindowShade=(850,128), Equalizer=(850,170), EqualizerWS=(850,298),
                  EQMAIN=(355,280), EQ_EX=(355,618), PLEDIT=(0,420),
                  MB=(0,636), VIDEO=(0,782), GEN=(355,740), GENEX=(570,740))
    sheets = artwork() | equalizer_sheets() | playlist_sheet() | media_sheets() | custom_sheets()
    for name,(w,h,art) in sheets.items():
        (dest/(name+'.svg')).write_text(svg(w,h,gradients()+art))
    figcraft(dest, frames, 'NeoX Remaster HD')
    # MacAmp reads the four cutouts from region.txt. The mask PNGs are for inspection only.
    images = [dest / f'{name}.png' for name in sheets]
    subprocess.run(['optipng', '-quiet', '-o7', *images], check=True)
    with ZipFile(dest / 'NeoX Remaster HD.msz', 'w', ZIP_DEFLATED) as pack:
        for path in images:
            pack.write(path, path.name)
        for name in ('pledit.txt', 'region.txt', 'viscolor.txt'):
            pack.write(dest / name, name)


if __name__ == '__main__':
    build(*map(Path,sys.argv[1:]))
