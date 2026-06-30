import os
import json
import tempfile
import subprocess
from unittest.mock import patch
from progressor.main import main

def test_main_success(capsys):
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create map
        map_path = os.path.join(temp_dir, 'map.yaml')
        with open(map_path, 'w') as f:
            f.write("testing: {file_patterns: ['tests/.*\.py']}")
            
        # Create repo content
        os.makedirs(os.path.join(temp_dir, 'tests'))
        with open(os.path.join(temp_dir, 'tests', 'test_dummy.py'), 'w') as f:
            f.write("pass")
            
        out_path = os.path.join(temp_dir, 'out.json')
        
        test_args = ['progressor', '--repo', temp_dir, '--map', map_path, '--out', out_path]
        with patch('sys.argv', test_args):
            main()
            
        assert os.path.exists(out_path)
        with open(out_path, 'r') as f:
            data = json.load(f)
            assert len(data) == 1
            assert data[0]['competency'] == 'testing'
            assert data[0]['status'] == 'green'
