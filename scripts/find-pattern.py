"""Find an n8n antipattern in the local Markdown catalog."""

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ENTRY_ID = r'[A-Z]+-\d+'


def normalize(text):
    return ' '.join(text.replace('`', '').casefold().split())


def matches(text, query):
    """Yield each line number and heading matching a normalized query."""
    by_id = re.fullmatch(ENTRY_ID, query, re.IGNORECASE)
    lines = text.splitlines()
    for start, heading in enumerate(lines):
        entry = re.match(rf'### ({ENTRY_ID}): ', heading)
        if not entry:
            continue
        if by_id:
            if entry[1].casefold() == query:
                yield start + 1, heading
            continue

        end = start + 1
        while end < len(lines) and not lines[end].startswith(('#', '**Sources:**')):
            end += 1
        if query in normalize(' '.join(lines[start:end])):
            yield start + 1, heading


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', nargs='+', help='symptom, phrase or entry ID')
    parser.add_argument('--show-fix', action='store_true', help='print the suggested fix under each match')
    args = parser.parse_args()
    query = normalize(' '.join(args.query))
    if not query:
        parser.error('query cannot be blank')

    found = False
    for path in sorted((ROOT / 'catalog').glob('*.md')):
        text = path.read_text(encoding='utf-8')
        lines = text.splitlines() if args.show_fix else []
        for number, heading in matches(text, query):
            print(f'{path.relative_to(ROOT)}:{number}: {heading}')
            if args.show_fix:
                for line in lines[number:]:
                    if line.startswith('#'):
                        break
                    if line.startswith('**Fix:** '):
                        print('  Fix:', line[len('**Fix:** '):])
                        break
            found = True
    if not found:
        print('No matches. Try a shorter phrase or an entry ID.', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
