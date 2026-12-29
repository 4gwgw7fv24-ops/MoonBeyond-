"""One caption layer, kept apart from the picture, timed by the recorded voice.

    python engine/captions/captions.py words.json phrases.txt out.ass [y=1514] [size=86] [srt=out.srt]

words.json    word times from engine/audio/align.py
phrases.txt   what is shown, one phrase a line, in order, every word of the script exactly once. *gold words* between stars.
              A line may end in  @12.34  to force when it leaves. No phrases.txt yet? Give a new file name: a first cut is written there to edit.
A phrase appears with its first word and stays until the next one, or .30 s after its last word if a longer pause follows.
"""
import json, re, sys
from pathlib import Path
from PIL import ImageFont

FONT = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'   # Inter, SIL Open Font Licence. apt install fonts-inter
GOLD, WIDE, GAP, LEAD = '&H49CBFF&', 790, .45, .03          # colour of the stressed words (#FFCB49), widest line (clear of the button column of the Shorts player, x = 940), longest gap bridged, how far ahead of the word
plain = lambda s: re.sub(r"[^a-z0-9%.]", '', s.lower().replace('’', "'")).strip('.')

def width(s, z):
    return ImageFont.truetype(FONT, round(z * .826)).getlength(s)      # libass counts the font's line height as its size: .826 of it is the em

def draft(W, size):
    """A first cut: break at punctuation, then share a long piece out over lines of about the same width, so no word is left alone."""
    out, cur = [], []
    for w in W:
        cur.append(w['w'])
        if not re.search(r'[.,?!…]$', w['w']) and w is not W[-1]: continue
        k = -(-int(width(' '.join(cur), size)) // WIDE); goal = width(' '.join(cur), size) / k; line = []
        for q in cur:
            if line and width(' '.join(line + [q]), size) - goal > goal - width(' '.join(line), size): out.append(' '.join(line)); line = []
            line.append(q)
        out.append(' '.join(line)); cur = []
    return out

def stamp(t):
    c = round(t * 100); return f'{c // 360000}:{c // 6000 % 60:02d}:{c // 100 % 60:02d}.{c % 100:02d}'

def main():
    pos = [a for a in sys.argv[1:] if '=' not in a]; kv = dict(a.split('=') for a in sys.argv[1:] if '=' in a); y, size = int(kv.get('y', 1514)), int(kv.get('size', 86))
    W = json.loads(Path(pos[0]).read_text()); ph = Path(pos[1])
    if not ph.exists(): ph.write_text('\n'.join(draft(W, size)) + '\n'); print('wrote a first cut to', ph, '- mark the gold words and run again'); return
    rows, i = [], 0
    for ln in ph.read_text().splitlines():
        ln = ln.strip()
        if not ln or ln.startswith('#'): continue
        m = re.search(r'\s@([\d.]+)$', ln); out = float(m[1]) if m else None; ln = ln[:m.start()] if m else ln; text = ln.replace('*', ''); n = len(text.split())
        said, shown = ''.join(plain(w['w']) for w in W[i:i + n]), ''.join(plain(w) for w in text.split())
        if said != shown: sys.exit(f'phrase "{text}" does not match the recording at word {i}: "{" ".join(w["w"] for w in W[i:i + n])}"')
        rows.append({'t': ln, 's': W[i]['s'] - LEAD, 'last': W[i + n - 1]['e'], 'out': out, 'z': min(size, int(size * WIDE / max(1, width(text, size))))}); i += n
    if i != len(W): sys.exit(f'{len(W) - i} spoken words are missing from {ph}')
    for a, b in zip(rows, rows[1:] + [None]): a['e'] = a['out'] or (b['s'] if b and b['s'] - a['last'] < GAP else a['last'] + .3)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Main,Inter,{size},&H00FFFFFF,&H00FFFFFF,&H00120A08,&H70000000,-1,0,0,0,100,100,0,0,1,7,3,5,0,0,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    gold = lambda s: re.sub(r'\*(.+?)\*', lambda m: '{\\1c' + GOLD + '}' + m[1] + '{\\1c&HFFFFFF&}', s)
    Path(pos[2]).write_text(head + ''.join(f"Dialogue: 0,{stamp(max(0, r['s']))},{stamp(r['e'])},Main,,0,0,0,,{{\\pos(540,{y})\\q2\\fs{r['z']}}}{gold(r['t'])}\n" for r in rows))
    if 'srt' in kv:   # the same words as a subtitle file, two phrases at a time where they belong together
        T = lambda t: (lambda m: f'{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}')(round(max(0, t) * 1000)); J, k = [], 0
        while k < len(rows): two = k + 1 < len(rows) and not re.search(r'[.?!…]\*?$', rows[k]['t']) and rows[k + 1]['s'] - rows[k]['e'] < .1; q = rows[k:k + 1 + two]; J.append((q[0]['s'], q[-1]['e'], '\n'.join(z['t'].replace('*', '') for z in q))); k += len(q)
        Path(kv['srt']).write_text(''.join(f'{n}\n{T(a_)} --> {T(b_)}\n{t_}\n\n' for n, (a_, b_, t_) in enumerate(J, 1)))
    print(len(rows), 'captions,', len(W), 'words, shortest', round(min(r['e'] - r['s'] for r in rows), 2), 's, smallest size', min(r['z'] for r in rows))

if __name__ == '__main__': main()
