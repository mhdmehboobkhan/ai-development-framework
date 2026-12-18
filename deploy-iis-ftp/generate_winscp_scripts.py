"""Generate local WinSCP scripts; never connects or deploys."""
import argparse
import os
from pathlib import Path
import re

def quote(value):
    if any(ord(c) < 32 for c in value) or '"' in value or '%' in value:
        raise ValueError("Unsafe WinSCP argument")
    return '"' + value + '"'

def relative(value):
    if not value or value.startswith('/') or '\\' in value or any(c in value for c in ':*?[]"<>|%'):
        raise ValueError("Expected a safe relative remote path")
    if any(p in ('', '.', '..') for p in value.split('/')):
        raise ValueError("Invalid path segment")
    quote(value)
    return value

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--session', required=True)
    p.add_argument('--remote-root', required=True)
    p.add_argument('--out', required=True)
    p.add_argument('--dlls', nargs='*', default=[])
    p.add_argument('--map', nargs='*', default=[])
    p.add_argument('--files-from')
    p.add_argument('--local-base')
    p.add_argument('--strip-prefix', default='')
    p.add_argument('--mkdir', nargs='*', default=[])
    a = p.parse_args()
    try:
        root = a.remote_root.rstrip('/')
        if not root.startswith('/') or root.startswith('//'):
            raise ValueError("Use a non-root absolute server path from PowerShell")
        relative(root[1:])
        if not a.session.strip() or a.session.startswith('-') or '://' in a.session:
            raise ValueError("Use a saved session name, not a URL")
        head = ['option batch abort', 'option confirm off', 'open ' + quote(a.session)]
        puts = {}
        def add(local, remote):
            remote = relative(remote)
            parts = remote.lower().split('/')
            if any(x in ('app_data', 'web.config', 'app_offline.htm', '.env') or x.startswith('appsettings') for x in parts):
                raise ValueError("Protected deployment path")
            local = Path(local).resolve(strict=True)
            if not local.is_file():
                raise ValueError("Not a local file")
            quote(str(local))
            if any(c in str(local) for c in '*?[]'):
                raise ValueError("Local wildcard not allowed")
            key = remote.casefold()
            if key in puts:
                raise ValueError("Duplicate remote destination")
            puts[key] = (str(local), remote)
        for dll in a.dlls:
            add(dll, Path(dll).name)
        for pair in a.map:
            local, remote = pair.split('=', 1)
            add(local, remote)
        if a.files_from:
            if not a.local_base:
                raise ValueError("--local-base required")
            base = Path(a.local_base).resolve(strict=True)
            for line in Path(a.files_from).read_text(encoding='utf-8-sig').splitlines():
                rel = line.strip()
                if not rel:
                    continue
                if a.strip_prefix:
                    if not rel.startswith(a.strip_prefix):
                        raise ValueError("Manifest prefix mismatch")
                    rel = rel[len(a.strip_prefix):]
                relative(rel)
                local = (base / rel).resolve(strict=True)
                if not local.is_relative_to(base):
                    raise ValueError("Manifest escapes local base")
                add(local, rel)
        if not puts:
            raise ValueError("Empty deployment")
        folders = sorted(set(relative(d) for d in a.mkdir), key=lambda d: (d.count('/'), d))
        out = Path(a.out).resolve()
        quote(str(out))
        out.mkdir(parents=True, exist_ok=True)
        names = ['app_offline.htm', '1-offline.txt', '2-upload.txt', '3-online.txt']
        if any((out / n).exists() for n in names):
            raise ValueError("Use a fresh output directory")
        offline = out / names[0]
        offline.write_text('<html><body><h3>Site maintenance</h3></body></html>', encoding='utf-8')
        marker = quote(root + '/app_offline.htm')
        def write(name, commands):
            (out / name).write_text('\n'.join(head + commands + ['exit']) + '\n', encoding='utf-8')
        write(names[1], ['put ' + quote(str(offline)) + ' ' + marker])
        write(names[2], ['mkdir ' + quote(root + '/' + d) for d in folders] +
              ['put ' + quote(local) + ' ' + quote(root + '/' + remote) for local, remote in puts.values()])
        write(names[3], ['rm ' + marker])
        print(f'{len(puts)} files, {len(folders)} folders; verify uploads before running 3-online.txt')
    except (ValueError, OSError) as e:
        p.exit(2, f'Invalid deployment manifest: {e}\n')

if __name__ == '__main__':
    main()
