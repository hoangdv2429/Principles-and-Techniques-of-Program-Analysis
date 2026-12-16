#!/usr/bin/env python3
"""Render approved WS6 report counts as standalone SVG; no experiment or new inference."""
import argparse
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent


def ratio(s):
    a, b = (int(x) for x in s.strip().split('/'))
    if not 0 <= a <= b or b == 0:
        raise ValueError(f'invalid ratio: {s}')
    return a, b


def rows(path):
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('|'):
            yield [x.strip() for x in line.strip('|').split('|')]


def read_counts(report):
    e1 = {}
    for row in rows(report / 'ch5_2.md'):
        if len(row) == 5 and row[0] in ('Pass', 'KC') and row[1] in ('1', '2'):
            key = (row[0], row[1])
            if key in e1:
                raise ValueError(f'duplicate E1 row: {key}')
            e1[key] = (ratio(row[2]), ratio(row[3]))
    bg = {}
    for row in rows(report / 'ch6_bg09.md'):
        if len(row) == 3 and row[0] in ('Pass', 'KC_ngoài (chính)'):
            if row[0] in bg:
                raise ValueError(f'duplicate BG-09 row: {row[0]}')
            bg[row[0]] = (ratio(row[1]), ratio(row[2]))
    if set(e1) != {('Pass', '1'), ('Pass', '2'), ('KC', '1'), ('KC', '2')} or set(bg) != {'Pass', 'KC_ngoài (chính)'}:
        raise ValueError('missing report rows')
    if any(b != 180 for pair in e1.values() for _, b in pair) or any(b != 38 for pair in bg.values() for _, b in pair):
        raise ValueError('report denominator differs from the approved design')
    return e1, bg


def chart(title, groups, arms, footer):
    width, left, plot = 780, 170, 495
    height = 125 + len(groups) * 78
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
             f'<title>{escape(title)}</title>',
             '<rect width="100%" height="100%" fill="white"/>',
             '<g font-family="Arial, sans-serif" fill="#1f2937">',
             f'<text x="20" y="27" font-size="19" font-weight="bold">{escape(title)}</text>']
    for i, (arm, color) in enumerate(zip(arms, ('#697786', '#176b84'))):
        x = 20 + i * 235
        parts.append(f'<rect x="{x}" y="40" width="14" height="14" fill="{color}"/>')
        parts.append(f'<text x="{x+21}" y="52" font-size="13">{escape(arm)}</text>')
    for tick in range(0, 101, 25):
        x = left + plot * tick / 100
        parts.append(f'<line x1="{x:.2f}" y1="67" x2="{x:.2f}" y2="{height-48}" stroke="#d9dee3"/>')
        parts.append(f'<text x="{x:.2f}" y="{height-32}" text-anchor="middle" font-size="12">{tick}%</text>')
    for i, (label, pair) in enumerate(groups):
        y = 75 + i * 78
        parts.append(f'<text x="20" y="{y+25}" font-size="14" font-weight="bold">{escape(label)}</text>')
        for j, ((a, b), color) in enumerate(zip(pair, ('#697786', '#176b84'))):
            yy = y + j * 28
            bar = plot * a / b
            parts.append(f'<rect x="{left}" y="{yy}" width="{bar:.2f}" height="20" fill="{color}"/>')
            parts.append(f'<text x="{left+bar+6:.2f}" y="{yy+15}" font-size="12">{a}/{b}</text>')
    parts.append(f'<text x="20" y="{height-9}" font-size="12">{escape(footer)}</text>')
    parts.extend(['</g>', '</svg>'])
    return '\n'.join(parts) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--report-dir', type=Path, default=HERE.parent)
    ap.add_argument('--out-dir', type=Path, default=HERE)
    ap.add_argument('--check', action='store_true', help='verify existing SVGs without rewriting')
    args = ap.parse_args()
    e1, bg = read_counts(args.report_dir)
    figures = {
        'rq2-e1.svg': chart('RQ2: E1 theo từng lượt', [(f'{m} – lượt {r}', e1[m, r]) for m in ('Pass', 'KC') for r in ('1', '2')], ('A: che mã', 'B: thấy mã'), 'Nguồn: Bảng 5.4; mỗi lượt 180 cặp. Độ dài thanh là tỷ lệ.'),
        'bg09.svg': chart('BG-09: lượt xác nhận G2/G4', [('Pass', bg['Pass']), ('KC ngoài mẫu', bg['KC_ngoài (chính)'])], ('Đối chứng', 'Qua cổng'), 'Nguồn: Bảng 6.6; 38 cặp. KC ngoài mẫu là chỉ số chính.'),
    }
    if not args.check:
        args.out_dir.mkdir(parents=True, exist_ok=True)
    for name, content in figures.items():
        path = args.out_dir / name
        if args.check:
            if path.read_text(encoding='utf-8') != content:
                raise SystemExit(f'figure mismatch: {path}')
        else:
            path.write_text(content, encoding='utf-8')
        print(f'{"verified" if args.check else "wrote"}: {path}')


if __name__ == '__main__':
    main()
