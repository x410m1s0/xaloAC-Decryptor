# xaloAC
"""Karanlık tema - XALOAC özel"""
from PySide6.QtGui import QPalette, QColor

class DarkTheme:
    NAME = "dark"
    
    @classmethod
    def apply(cls, app):
        palette = QPalette()
        
        # Ana renkler
        palette.setColor(QPalette.Window, QColor(10, 10, 10))
        palette.setColor(QPalette.WindowText, QColor(201, 209, 217))
        palette.setColor(QPalette.Base, QColor(13, 17, 23))
        palette.setColor(QPalette.AlternateBase, QColor(22, 27, 34))
        palette.setColor(QPalette.ToolTipBase, QColor(22, 27, 34))
        palette.setColor(QPalette.ToolTipText, QColor(201, 209, 217))
        palette.setColor(QPalette.Text, QColor(201, 209, 217))
        palette.setColor(QPalette.Button, QColor(22, 27, 34))
        palette.setColor(QPalette.ButtonText, QColor(201, 209, 217))
        palette.setColor(QPalette.BrightText, QColor(255, 68, 68))
        palette.setColor(QPalette.Link, QColor(112, 0, 204))
        palette.setColor(QPalette.Highlight, QColor(112, 0, 204))
        palette.setColor(QPalette.HighlightedText, QColor(0, 255, 65))
        
        # Özel XALOAC renkleri
        palette.setColor(QPalette.Disabled, QPalette.Text, QColor(100, 100, 100))
        
        app.setPalette(palette)
        app.setStyleSheet("""
            QMainWindow { background-color: #0a0a0a; }
            QMenuBar { background-color: #0d1117; color: #c9d1d9; }
            QMenuBar::item:selected { background-color: #7000cc; }
            QMenu { background-color: #0d1117; color: #c9d1d9; border: 1px solid #30363d; }
            QMenu::item:selected { background-color: #7000cc; }
            QGroupBox { color: #00ff41; border: 1px solid #30363d; border-radius: 5px; margin-top: 10px; padding-top: 10px; }
            QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px; }
            QPushButton { background-color: #1a3320; color: #00ff41; border: 1px solid #30363d; padding: 8px 16px; border-radius: 4px; }
            QPushButton:hover { background-color: #224428; }
            QPushButton:disabled { background-color: #222; color: #666; }
            QLineEdit { background-color: #0d1117; color: #c9d1d9; border: 1px solid #30363d; padding: 8px; border-radius: 4px; }
            QTabWidget::pane { border: 1px solid #30363d; background-color: #0d1117; }
            QTabBar::tab { background-color: #161b22; color: #8b949e; padding: 8px 16px; }
            QTabBar::tab:selected { background-color: #0d1117; color: #00ff41; border-bottom: 2px solid #00ff41; }
            QTableWidget { background-color: #0d1117; color: #c9d1d9; gridline-color: #30363d; }
            QHeaderView::section { background-color: #161b22; color: #00d4ff; padding: 8px; border: 1px solid #30363d; }
            QScrollBar:vertical { background-color: #0d1117; width: 10px; }
            QScrollBar::handle:vertical { background-color: #30363d; border-radius: 5px; }
            QScrollBar::handle:vertical:hover { background-color: #7000cc; }
        """)