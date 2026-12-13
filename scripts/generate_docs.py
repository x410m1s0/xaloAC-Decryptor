# xaloAC
"""Dokümantasyon oluşturucu"""
from pathlib import Path

def generate_module_docs():
    """Modül dokümantasyonunu oluştur"""
    src = Path(__file__).parent.parent / "src" / "xaloac"
    docs = Path(__file__).parent.parent / "docs" / "api"
    docs.mkdir(exist_ok=True)
    
    for py_file in src.rglob("*.py"):
        if py_file.name.startswith("__"):
            continue
        
        relative = py_file.relative_to(src)
        doc_path = docs / relative.with_suffix(".md")
        doc_path.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            content = py_file.read_text(encoding='utf-8')
            
            # Docstring'i çıkar
            lines = content.split('\n')
            docstring = []
            in_docstring = False
            
            for line in lines:
                stripped = line.strip()
                if stripped.startswith('"""') or stripped.startswith("'''"):
                    if in_docstring:
                        break
                    in_docstring = True
                    continue
                if in_docstring:
                    docstring.append(stripped)
            
            if docstring:
                doc_path.write_text('\n'.join(docstring), encoding='utf-8')
        except Exception:
            pass

if __name__ == "__main__":
    generate_module_docs()
    print("Dokümantasyon oluşturuldu!")