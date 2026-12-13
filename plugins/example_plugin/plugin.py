# xaloAC
"""
Example Plugin for XALOAC Enterprise
=====================================
This is a sample plugin demonstrating the Plugin SDK.
"""
from pathlib import Path
from typing import Dict, Any

class ExampleAnalyzer:
    """Example analyzer plugin"""
    
    name = "example_analyzer"
    version = "1.0.0"
    category = "custom.example"
    
    def analyze(self, file_path: Path, context: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze a custom file format"""
        logger = context.get("logger")
        logger.info(f"Analyzing: {file_path}")
        
        results = {
            "category": self.category,
            "records": [],
            "summary": {"files_processed": 1},
        }
        
        if file_path.exists():
            content = file_path.read_text(encoding='utf-8', errors='ignore')
            lines = content.split("\n")
            results["summary"]["total_lines"] = len(lines)
        
        return results

class ExampleReporter:
    """Example reporter plugin"""
    
    name = "example_reporter"
    version = "1.0.0"
    format = "example"
    
    def generate(self, data: Dict[str, Any], output_dir: Path, 
                 context: Dict[str, Any]) -> Path:
        """Generate a custom report format"""
        output_path = output_dir / "report.example"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("=== XALOAC Example Report ===\n")
            for category, result in data.items():
                f.write(f"\n{category}:\n")
                f.write(f"  Records: {len(result.get('records', []))}\n")
        return output_path