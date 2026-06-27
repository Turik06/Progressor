import os
import re
from typing import List, Dict, Any

IGNORE_DIRS = {'.git', '.venv', 'venv', 'env', '__pycache__', '.pytest_cache', '.mypy_cache', 'node_modules'}

def analyze_repo(repo_path: str, competency_map: Dict[str, Any]) -> Dict[str, List[str]]:
    """Scan the repository for artifacts based on competency map rules."""
    findings: Dict[str, List[str]] = {}
    
    for competency, rules in competency_map.items():
        findings[competency] = []
        
        file_patterns = rules.get('file_patterns', [])
        content_patterns = rules.get('content_patterns', [])
        
        for root, dirs, files in os.walk(repo_path):
            # Modify dirs in-place to skip ignored directories
            dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
                
            for file in files:
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, repo_path).replace("\\", "/")
                
                # Check file path patterns (e.g. tests/.*\.py)
                for pattern in file_patterns:
                    if re.search(pattern, rel_path):
                        if rel_path not in findings[competency]:
                            findings[competency].append(rel_path)
                
                # Check file content patterns if any
                if content_patterns:
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            for pattern in content_patterns:
                                if re.search(pattern, content):
                                    if rel_path not in findings[competency]:
                                        findings[competency].append(rel_path)
                    except UnicodeDecodeError:
                        pass # Ignore binary files
                        
    return findings
