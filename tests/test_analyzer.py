import os
import tempfile
from progressor.analyzer import analyze_repo

def test_analyze_repo():
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create test files
        os.makedirs(os.path.join(temp_dir, 'tests'))
        with open(os.path.join(temp_dir, 'tests', 'test_main.py'), 'w') as f:
            f.write("def test_dummy(): pass")
            
        with open(os.path.join(temp_dir, 'main.py'), 'w') as f:
            f.write("import sys\n# some specific lib usage")
            
        comp_map = {
            'testing': {
                'file_patterns': ['tests/test_.*\.py']
            },
            'sys_lib': {
                'content_patterns': ['import sys']
            }
        }
        
        findings = analyze_repo(temp_dir, comp_map)
        
        assert 'testing' in findings
        assert 'tests/test_main.py' in findings['testing']
        
        assert 'sys_lib' in findings
        assert 'main.py' in findings['sys_lib']
