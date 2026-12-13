# xaloAC
"""Performance benchmark script"""
import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

def benchmark_decrypt():
    """Şifre çözme benchmark'ı"""
    from xaloac.core.decryptor import DecryptEngine
    from Cryptodome.Cipher import AES
    import os
    
    key = os.urandom(32)
    engine = DecryptEngine(key)
    
    # Test verisi oluştur
    iv = os.urandom(12)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    ct, tag = cipher.encrypt_and_digest(b"benchmark_password_12345")
    encrypted = b'v10' + iv + ct + tag
    
    # Benchmark
    iterations = 1000
    start = time.perf_counter()
    
    for _ in range(iterations):
        result = engine.decrypt(encrypted)
    
    elapsed = time.perf_counter() - start
    per_op = (elapsed / iterations) * 1000
    
    print(f"Benchmark: {iterations} şifre çözme")
    print(f"Toplam süre: {elapsed:.3f}s")
    print(f"İşlem başına: {per_op:.3f}ms")
    print(f"Saniyede: {iterations / elapsed:.0f} işlem")
    print(f"Sonuç: {result}")

def benchmark_db_read():
    """Veritabanı okuma benchmark'ı"""
    from xaloac.core.database import DatabaseReader
    import sqlite3, tempfile
    
    # Test DB oluştur
    db = Path(tempfile.gettempdir()) / "bench_test.db"
    conn = sqlite3.connect(str(db))
    conn.execute("CREATE TABLE logins (url TEXT, user TEXT, pw BLOB)")
    for i in range(1000):
        conn.execute("INSERT INTO logins VALUES (?,?,?)", 
                    (f"https://site{i}.com", f"user{i}", b'x' * 256))
    conn.commit()
    conn.close()
    
    # Benchmark
    iterations = 100
    start = time.perf_counter()
    
    for _ in range(iterations):
        with DatabaseReader(db) as c:
            c.execute("SELECT * FROM logins")
            rows = c.fetchall()
    
    elapsed = time.perf_counter() - start
    per_op = (elapsed / iterations) * 1000
    
    print(f"\nBenchmark: {iterations} DB okuma")
    print(f"Toplam süre: {elapsed:.3f}s")
    print(f"İşlem başına: {per_op:.3f}ms")
    print(f"Satır sayısı: {len(rows)}")
    
    try:
        db.unlink()
    except:
        pass

if __name__ == "__main__":
    print("XALOAC Enterprise - Benchmark")
    print("=" * 40)
    benchmark_decrypt()
    benchmark_db_read()