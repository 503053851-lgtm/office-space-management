#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""People-site mapping: check that every site has an owner.
Usage: python3 people_site.py people.csv sites.csv
people.csv headers (Chinese or English): name, role, responsible_site
sites.csv headers (Chinese or English): site_name
"""
import csv, sys, os
from _i18n import normalize


def _open(path, **kwargs):
    import io
    if not os.path.exists(path):
        print(f'File not found: {path}')
        sys.exit(1)
    raw = open(path, 'rb').read()
    for enc in (kwargs.get('encoding', 'utf-8-sig'), 'gb18030', 'utf-8'):
        try:
            return io.StringIO(raw.decode(enc))
        except UnicodeDecodeError:
            continue
    print(f'Cannot decode file: {path}')
    sys.exit(1)

def main():
    if len(sys.argv) < 3:
        print('Usage: python3 people_site.py people.csv sites.csv')
        sys.exit(1)
    people = [normalize(r) for r in csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig'))]
    sites = [normalize(r) for r in csv.DictReader(_open(sys.argv[2], encoding='utf-8-sig'))]
    covered = set()
    for p in people:
        for s in (p.get('responsible_site') or '').replace('，', ',').split(','):
            if s.strip():
                covered.add(s.strip())
    all_sites = [r['site_name'] for r in sites]
    missing = [s for s in all_sites if s not in covered]
    print(f"People: {len(people)}, sites covered: {len(covered)}, total sites: {len(all_sites)}\n")
    print("Assignment:")
    for p in people:
        print(f"  {p['name']} ({p['role']}) -> {p.get('responsible_site', '')}")
    if missing:
        print(f"\n! Sites without an owner:")
        for s in missing:
            print(f"  - {s}")

if __name__ == '__main__':
    main()
