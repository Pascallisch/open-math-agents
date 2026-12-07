"""Preserve original reports surfaced by the director's existing passive watcher."""
from base64 import b64decode
from hashlib import sha1
import json
from pathlib import Path
import re
from runpy import run_path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
RETURN_PATH = 'certificates/erdos470-research-program/coordination/returns/'
SOURCE = re.compile(r'https://github\.com/Pascallisch/open-math-agents/blob/([0-9a-f]{40})/'
                    + re.escape(RETURN_PATH) + r'([A-Za-z0-9_.-]+\.md)')
api = run_path(str(HERE/'issue_cards.py'))['api']


def main():
    for event in json.loads((HERE.parent/'operations/handoff-status.json').read_text())['due_for_review']:
        role = event['agent']
        if role not in {'dot','thing2','posca','duet'}:
            continue
        for url in event['sources']:
            match = SOURCE.fullmatch(url)
            if not match:
                continue
            commit, filename = match.groups()
            target = HERE/'evidence'/(role+'-'+commit[:12]+'-'+filename)
            if not target.exists():
                entry = api('contents/'+RETURN_PATH+quote(filename)+'?ref='+commit)
                data = b64decode(entry['content'])
                actual = sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
                if actual != entry['sha']:
                    raise ValueError('unexpected Git blob digest')
                try:
                    with target.open('xb') as file:
                        file.write(data)
                except FileExistsError:
                    if target.read_bytes() != data:
                        raise ValueError('conflicting frozen return')
            print(role, commit, filename, flush=True)


if __name__ == '__main__':
    main()
