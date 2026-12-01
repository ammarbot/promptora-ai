from pathlib import Path
import json,re
r=Path(__file__).resolve().parents[1]
m=json.loads((r/'.codex-plugin/plugin.json').read_text())
assert m['version']=='3.1.0' and m['author']['name']
assert all(m['interface'].get(k) for k in ['displayName','shortDescription','longDescription','developerName','category','capabilities'])
s=r/'skills/promptora-ai'
assert (s/'SKILL.md').read_text().startswith('---\nname: promptora-ai\n')
h=(s/'references/handbook.md').read_text()
assert len(set(re.findall(r'^### P(\d{3})',h,re.M)))==500
assert len(set(re.findall(r'^- T(\d{3})',h,re.M)))==200
assert (r/'LICENSE').exists()
assert 'v3.1.0' in (s/'SKILL.md').read_text()
assert '## Apply the workflow' in (s/'SKILL.md').read_text()
assert 'لا تخمّن' in (s/'SKILL.md').read_text()
print('PASS: manifest, skill, 500 template IDs, 200 test IDs, license; runtime NOT TESTED')
