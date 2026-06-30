import os
import tempfile
import yaml
from progressor.config import load_competency_map

def test_load_competency_map():
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.yaml') as f:
        yaml.dump({'test_comp': {'file_patterns': ['test_.*\.py']}}, f)
        temp_file = f.name
        
    try:
        data = load_competency_map(temp_file)
        assert 'test_comp' in data
        assert data['test_comp']['file_patterns'] == ['test_.*\.py']
    finally:
        os.remove(temp_file)
