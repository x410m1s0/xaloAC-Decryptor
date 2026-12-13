# xaloAC
"""Geçici dosyaları temizleme scripti"""
import shutil
from pathlib import Path

def cleanup():
    """Tüm geçici ve çıktı dosyalarını temizle"""
    dirs_to_clean = ["output", "logs", "temp", "__pycache__"]
    
    base = Path(__file__).parent.parent
    
    for dir_name in dirs_to_clean:
        dir_path = base / dir_name
        if dir_path.exists():
            shutil.rmtree(dir_path)
            print(f"Temizlendi: {dir_path}")
    
    # .pyc dosyalarını temizle
    for pyc in base.rglob("*.pyc"):
        pyc.unlink()
    
    # __pycache__ klasörlerini temizle
    for cache in base.rglob("__pycache__"):
        shutil.rmtree(cache)
    
    print("Temizlik tamamlandı!")

if __name__ == "__main__":
    cleanup()