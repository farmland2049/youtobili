#!/usr/bin/env python3
"""Recheck only candidates deferred after a primary identity was confirmed.

Unlike `pipeline.py match --recheck`, this never revisits duration-screened
clips or already evaluated candidates. It is resumable: each evaluation is
persisted immediately, and any request error stops the batch without retry.
"""
import argparse
import datetime
import json

from pipeline import (ApiError, Blocked, Client, WORK, ROOT, entry_status,
                      evaluate, now, read, write)

DEFERRED_REASON = 'detail review deferred after primary identity confirmed'


def pending_rows(lib):
    rows = []
    for vid, entry in lib.items():
        targets = [(i, c) for i, c in enumerate(entry.get('candidates', []))
                   if c.get('status') == 'review' and (c.get('reason') or '') == DEFERRED_REASON
                   and not c.get('checked_at')]
        if targets:
            rows.append((len(targets), vid, targets))
    rows.sort(key=lambda r: (-r[0], r[1]))
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int, default=20)
    parser.add_argument('--delay', type=float, default=4.0)
    parser.add_argument('--vid')
    parser.add_argument('--exclude-vid', action='append', default=[])
    args = parser.parse_args()
    if not 1 <= args.limit <= 50:
        raise ValueError('batch limit must be 1–50')

    client = Client(args.delay)
    lib_path = WORK / 'library.json'
    lib = read(lib_path)
    if lib is None:
        raise ValueError('library.json missing; run pipeline import first')
    rows = pending_rows(lib)
    if args.vid:
        rows = [r for r in rows if r[1] == args.vid]
    if args.exclude_vid:
        rows = [r for r in rows if r[1] not in args.exclude_vid]
    selected = rows[:args.limit]
    if not selected:
        print('No pending deferred candidates.')
        return 0

    corpus = {x['vid']: x for x in (json.loads(s) for s in
              (ROOT / 'data/source/videos.jsonl').read_text().splitlines() if s.strip())}
    batch = {
        'id': datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'),
        'kind': 'deferred-candidate-recheck',
        'selected_originals': len(selected),
        'selected_candidates': sum(r[0] for r in selected),
        'checked': 0, 'statuses': {}, 'confirmed': [], 'new_versions': 0,
        'errors': [], 'stopped': False, 'originals': [],
    }
    for count, vid, targets in selected:
        original = corpus[vid]
        entry = lib[vid]
        before = sum(1 for c in entry['candidates'] if c.get('status') == 'confirmed')
        batch['originals'].append({'vid': vid, 'pending': count})
        try:
            for i, c in targets:
                fresh = evaluate(client, original, c)
                entry['candidates'][i] = fresh
                entry['status'] = entry_status(entry['candidates'])
                entry['completed_at'] = now()
                write(lib_path, lib)
                batch['checked'] += 1
                status = fresh['status']
                print(f"{batch['checked']}/{batch['selected_candidates']} {vid} {fresh['bvid']} {status}", flush=True)
                batch['statuses'][status] = batch['statuses'].get(status, 0) + 1
                if status == 'confirmed':
                    batch['confirmed'].append({'vid': vid, 'bvid': fresh['bvid'],
                                               'page': fresh.get('page'), 'kind': fresh.get('kind')})
        except (Blocked, ApiError) as e:
            batch['errors'].append({'vid': vid, 'error': str(e)})
            batch['stopped'] = True
            write(lib_path, lib)
            break
        after = sum(1 for c in entry['candidates'] if c.get('status') == 'confirmed')
        batch['new_versions'] += after - before
    write(ROOT / 'reports' / ('recheck-deferred-' + batch['id'] + '.json'), batch)
    print(json.dumps(batch, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
