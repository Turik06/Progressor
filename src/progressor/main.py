import argparse
import sys
from progressor.config import load_competency_map
from progressor.analyzer import analyze_repo
from progressor.generator import generate_report

def main() -> None:
    parser = argparse.ArgumentParser(description="Progressor: Skills Evidence Generator")
    parser.add_argument("--repo", required=True, help="Path to the target Git repository")
    parser.add_argument("--map", required=True, help="Path to the competency map YAML file")
    parser.add_argument("--out", default="evidence_report.json", help="Path for the output JSON report")
    
    args = parser.parse_args()
    
    try:
        print(f"Loading competency map from {args.map}...")
        comp_map = load_competency_map(args.map)
        
        print(f"Analyzing repository at {args.repo}...")
        findings = analyze_repo(args.repo, comp_map)
        
        print(f"Generating report to {args.out}...")
        generate_report(findings, args.out)
        
        print("Done.")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
