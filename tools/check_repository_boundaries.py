#!/usr/bin/env python3
"""Validate local ownership wiring; optionally inspect checked-out transfer peers."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MARKER = 'repository-boundary-redirect'

def check(root: Path, peers: bool = False, verify_migration: bool = False) -> list[str]:
    errors = []
    def require(ok, message):
        if not ok: errors.append(message)
    for name in ['docs/REPOSITORY_BOUNDARIES.md', 'docs/repository-transfers.json',
                 '.agents/skills/repository-handoff/SKILL.md',
                 '.cursor/rules/repository-boundaries.mdc']:
        require((root/name).is_file(), 'Missing '+name)
    if errors:return errors
    require('docs/REPOSITORY_BOUNDARIES.md' in (root/'AGENTS.md').read_text(), 'AGENTS does not route to boundary policy')
    skill=root/'.agents/skills/repository-handoff'
    alias=root/'.claude/skills/repository-handoff'
    require(alias.is_symlink() and not alias.readlink().is_absolute() and alias.resolve()==skill.resolve(), 'Skill alias must be a repo-local relative link')
    meta=json.loads((root/'docs/repository-transfers.json').read_text())
    me=meta['repository']; locations={k:(root/v['checkout']).resolve() for k,v in meta['repositories'].items()}
    require(locations[me]==root.resolve(), 'Manifest checkout does not identify this repository')
    seen_src=set();seen_dst=set()
    for entry in meta['transfers']:
        source=(entry['source_repo'],entry['source']);dest=(entry['destination_repo'],entry['destination'])
        require(source not in seen_src, 'Repeated transfer source '+str(source))
        require(dest not in seen_dst, 'Repeated transfer destination '+str(dest))
        seen_src.add(source);seen_dst.add(dest)
        for pair in (source,dest):
            path=Path(pair[1]);require(not path.is_absolute() and '..' not in path.parts,'Transfer escapes repository '+str(pair))
        a=locations[source[0]]/source[1];b=locations[dest[0]]/dest[1]
        if dest[0]==me or peers:
            require(b.is_file(), 'Missing canonical target '+str(b))
            if b.is_file() and verify_migration and entry.get('destination_sha256'):
                require(hashlib.sha256(b.read_bytes()).hexdigest()==entry['destination_sha256'],'Migrated content changed since migration snapshot '+str(b))
        if source[0]==me or peers:
            if entry['source_state']=='redirect':
                require(a.is_file() and MARKER in a.read_text(), 'Missing source pointer '+str(a))
            else:require(not a.exists(),'Relocated asset still at source '+str(a))
    if peers:
        # Source/destination pointers and migrated documents must resolve locally.
        targets={locations[e['destination_repo']]/e['destination'] for e in meta['transfers']}
        targets|={locations[e['source_repo']]/e['source'] for e in meta['transfers'] if e['source_state']=='redirect'}
        for p in sorted(targets):
            if p.suffix!='.md' or not p.is_file():continue
            for raw in re.findall(r'\]\((<[^>]+>|[^\s)]+)\)',p.read_text()):
                ref=raw.strip('<>');u=urlsplit(ref)
                if u.scheme or ref.startswith('#') or not u.path:continue
                target=(p.parent/unquote(u.path)).resolve()
                require(target.exists(),'Broken migrated link '+str(p)+' -> '+ref)
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--peers',action='store_true')
    parser.add_argument('--verify-migration',action='store_true')
    args=parser.parse_args()
    errors=check(ROOT,args.peers,args.verify_migration)
    for e in errors:print('ERROR:',e)
    if errors:raise SystemExit(1)
    print('OK: local ownership policy, skill wiring and transfer manifest'+(' with peer destinations and migrated links' if args.peers else ''))

if __name__=='__main__':main()
