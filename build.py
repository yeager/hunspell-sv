#!/usr/bin/env python3
"""Build the Swedish dictionary from its curated base and reviewed additions."""

import argparse
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def load_dic(path):
    """Read entries without changing case, flags or morphology data."""
    lines = Path(path).read_text(encoding='utf-8').splitlines()
    if not lines or not lines[0].isdigit():
        raise ValueError(f'{path}: missing numeric entry count')
    entries = list(dict.fromkeys(
        line for line in lines[1:]
        if line.strip()
        and not re.search(r'plug-?in', line.split('\t')[0].split('/')[0], re.I)
    ))
    return [str(len(entries)) + '\n'] + [line + '\n' for line in entries]


def check_hunspell(words, dic_path):
    """Return unknown words; a failed checker must not look like success."""
    word_list = sorted(words)
    misspelled = set()
    for i in range(0, len(word_list), 5000):
        result = subprocess.run(
            ['hunspell', '-i', 'UTF-8', '-d', str(dic_path), '-p', '/dev/null', '-l'],
            input='\n'.join(word_list[i:i + 5000]) + '\n',
            capture_output=True, text=True, encoding='utf-8', timeout=30, check=True)
        misspelled.update(result.stdout.splitlines())
    return misspelled


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tm-db', help='Deprecated; TM frequency is not evidence that a word is Swedish')
    parser.add_argument('--no-tm', action='store_true', help='Skip translation memory')
    parser.add_argument('--base', type=Path, default=ROOT / 'sv_SE.dic',
                        help='Input dictionary (defaults to the checked-in dictionary)')
    parser.add_argument('--output', type=Path, default=ROOT / 'sv_SE.dic')
    args = parser.parse_args()
    lines = load_dic(args.base)
    if args.tm_db:
        parser.error('--tm-db is disabled: add only individually verified words to the curated dictionary')
    entries = lines[1:]
    content = str(len(entries)) + '\n' + ''.join(entries)
    # Keep existing file permissions and leave the original intact on failure.
    mode = args.output.stat().st_mode & 0o777 if args.output.exists() else 0o644
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=args.output.parent,
                                         delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        temporary.chmod(mode)
        temporary.replace(args.output)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()
    print(f'Written {len(entries)} curated entries to {args.output}')


if __name__ == '__main__':
    main()
