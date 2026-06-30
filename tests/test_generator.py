import os
import json
import tempfile
from progressor.generator import generate_report

def test_generate_report():
    findings = {
        'testing': ['tests/test_main.py', 'tests/test_config.py'],
        'docker': []
    }
    
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_file = f.name
        
    try:
        generate_report(findings, temp_file)
        
        with open(temp_file, 'r') as f:
            report = json.load(f)
            
        assert len(report) == 2
        
        # Check first competency
        testing_comp = next(item for item in report if item["competency"] == "testing")
        assert testing_comp['status'] == 'green'
        assert testing_comp['confidence'] == 0.4
        assert len(testing_comp['evidence']) == 2
        
        # Check second competency
        docker_comp = next(item for item in report if item["competency"] == "docker")
        assert docker_comp['status'] == 'red'
        assert docker_comp['confidence'] == 0.0
        assert len(docker_comp['evidence']) == 0
        
    finally:
        os.remove(temp_file)
