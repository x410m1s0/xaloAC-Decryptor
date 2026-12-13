# xaloAC
"""Entry point for python -m xaloac"""
import sys
import argparse

def main():
    parser = argparse.ArgumentParser(
        description="🇹🇷 XALOAC Enterprise Forensics v9.0",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Örnek kullanım:
  python -m xaloac --cli hedef/klasor
  python -m xaloac --api
  python -m xaloac --gui
  python -m xaloac analyze hedef/
  python -m xaloac plugins list
  python -m xaloac version
        """
    )
    
    parser.add_argument("--api", action="store_true", help="REST API sunucusu başlat")
    parser.add_argument("--gui", action="store_true", help="GUI başlat (Windows)")
    parser.add_argument("--cli", action="store_true", help="CLI modu")
    parser.add_argument("--version", action="store_true", help="Sürüm bilgisi")
    parser.add_argument("target", nargs="?", help="Hedef dosya veya klasör")
    parser.add_argument("--formats", default="html,json", help="Rapor formatları")
    parser.add_argument("--output", default="output", help="Çıktı dizini")
    
    args = parser.parse_args()
    
    if args.version:
        from .__version__ import __version__, __author__
        print(f"XALOAC Enterprise v{__version__}")
        print(f"Author: {__author__}")
        print("🇹🇷 Made in Türkiye")
        return
    
    if args.api:
        from .interfaces.api.app import main as api_main
        api_main()
    elif args.gui:
        from .interfaces.gui.main_window import main as gui_main
        gui_main()
    elif args.cli or args.target:
        from .interfaces.cli.commands import main as cli_main
        cli_main()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()