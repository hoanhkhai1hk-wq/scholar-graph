"""Parse actual downloaded bibliography files with independent temporary tools."""
import argparse
import json
from pathlib import Path
import sys
from importlib.metadata import version

parser = argparse.ArgumentParser()
parser.add_argument('--parser-dir', type=Path, required=True)
args = parser.parse_args()
sys.path.insert(0, str(args.parser_dir))
from pybtex.database import parse_file
import rispy

root = Path(__file__).resolve().parent
download = root / 'browser-final'
bib = parse_file(str(download / 'notes.bib'), encoding='utf-8')
with (download / 'notes.ris').open(encoding='utf-8') as stream:
    ris = rispy.load(stream)
assert len(bib.entries) == len(ris) == 2
links = json.loads((download / 'markdown-links.json').read_text(encoding='utf-8'))
assert len(links) == 2 and all('/read/' in url and '?page=' in url and '&chunk=' in url for url in links)
report = {'bibtex': {'parser': 'pybtex', 'version': version('pybtex'), 'entries': len(bib.entries)},
          'ris': {'parser': 'rispy', 'version': version('rispy'), 'entries': len(ris)},
          'markdown_source_links': len(links),
          'scope': 'Actual final browser downloads; independent syntax/import parsers, not a Zotero GUI import test.'}
(root / 'export-parse.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report, ensure_ascii=False))
