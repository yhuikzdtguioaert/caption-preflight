import re

STAMP = r'(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})'


def millis(parts):
    h, m, s, ms = map(int, parts)
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def audit(text):
    findings = []
    latest = 0
    blocks = re.split(r'\n[ \t]*\n+', text.replace('\r\n', '\n').strip())
    for i, block in enumerate(blocks, 1):
        lines = block.splitlines()
        match = re.fullmatch(STAMP + r'\s*-->\s*' + STAMP, lines[1].strip()) if len(lines) > 1 else None
        if not match or not lines[0].strip().isdigit():
            findings.append((i, 'invalid block'))
            continue
        start = millis(match.groups()[:4])
        end = millis(match.groups()[4:])
        if end <= start:
            findings.append((i, 'invalid duration'))
            continue
        if not ''.join(lines[2:]).strip():
            findings.append((i, 'empty caption'))
        if len(' '.join(lines[2:])) * 1000 > 20 * (end - start):
            findings.append((i, 'over 20 chars/sec'))
        if start < latest:
            findings.append((i, 'overlap'))
        latest = max(latest, end)
    return findings


if __name__ == '__main__':
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description='Check numbered UTF-8 SRT files locally.')
    parser.add_argument('files', nargs='+', type=Path)
    results = {}
    for path in parser.parse_args().files:
        try:
            results[str(path)] = audit(path.read_text(encoding='utf-8-sig'))
        except (OSError, UnicodeError) as error:
            parser.error(str(error))
    print(json.dumps(results, indent=2))
    raise SystemExit(int(any(results.values())))
