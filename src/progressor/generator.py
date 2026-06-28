import json
from typing import List, Dict, Any

def generate_report(findings: Dict[str, List[str]], output_path: str) -> None:
    """Generate evidence report in JSON format."""
    report = []
    
    for competency, evidence in findings.items():
        if evidence:
            confidence = min(len(evidence) * 0.2, 1.0) # Simple confidence score based on amount of evidence
            report.append({
                "competency": competency,
                "status": "green",
                "evidence": evidence,
                "confidence": round(confidence, 2)
            })
        else:
            report.append({
                "competency": competency,
                "status": "red",
                "evidence": [],
                "confidence": 0.0
            })
            
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
