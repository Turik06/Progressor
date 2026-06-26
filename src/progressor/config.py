import yaml
from typing import Dict, Any

def load_competency_map(file_path: str) -> Dict[str, Any]:
    """Load competency map from a YAML file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f) or {}
