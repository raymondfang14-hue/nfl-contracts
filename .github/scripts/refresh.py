"""Copy the newest nfl-contracts.csv from PlainStats, only if it still looks like the dataset."""
import csv
import io
import pathlib
import urllib.request

URL = 'https://www.plainstatsnfl.com/datasets/nfl-contracts.csv'
FILE = pathlib.Path(__file__).resolve().parents[2] / 'nfl-contracts.csv'

req = urllib.request.Request(URL, headers={'User-Agent': 'nfl-contracts-refresh'})
new = urllib.request.urlopen(req, timeout=60).read().decode('utf-8')
old = FILE.read_text(encoding='utf-8')

new_rows, old_rows = (list(csv.DictReader(io.StringIO(t))) for t in (new, old))
missing = set(old_rows[0]) - set(new_rows[0] if new_rows else [])
if missing:
    raise SystemExit(f'columns missing from the new file: {sorted(missing)}')
if len(new_rows) < 0.9 * len(old_rows):
    raise SystemExit(f'new file has {len(new_rows)} rows, down from {len(old_rows)}; not saving it')
if not all(r['player'] and r['source_url'].startswith('http') for r in new_rows):
    raise SystemExit('a row has no player or no source link; not saving the file')

FILE.write_text(new, encoding='utf-8')
print(f'{len(old_rows)} rows before, {len(new_rows)} now')
