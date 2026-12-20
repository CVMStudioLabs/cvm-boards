"""Run the declared examples with a separate SDK and compare simulator output."""
import json
from pathlib import Path
import subprocess
import sys

expected = {
    'pico2': '23 C\n-5.0625 C\nsensor unavailable\n12.5 C\n27 C',
    'feather': '23 C\n-5 C\nsensor unavailable\n12 C\n27 C',
    'f446re': 'LED on\nLED off\nLED on\nLED off',
    'emc2101': '23 C',
    'tmp102': '23.0000 C',
    'ssd1306': 'Frame 1\n#   # #\n#   #\n#   # #\n##### #\n#   # #\n#   # #\n#   # #'
}
tools = Path(sys.argv[1]).resolve()
packs = sorted(Path(__file__).parent.glob('*/package.json'))
assert packs
for file in packs:
    key = json.loads(file.read_text())['id']
    assert key == file.parent.name
    project = file.with_name('project.json')
    action = 'show' if key == 'ssd1306' else 'run'
    result = subprocess.check_output([sys.executable, tools/'cvmlab', action, project],
                                     text=True, timeout=30)
    assert result.strip() == expected[key], result
    print(key, 'passed')
