# xaloAC
"""Log görüntüleyici widget"""
from PySide6.QtWidgets import QTextEdit
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor, QTextCharFormat
from datetime import datetime

class LogViewerWidget(QTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setReadOnly(True)
        self.setFont(QFont("Courier New", 9))
        self.setStyleSheet("background-color: #0a0a0a; color: #c9d1d9;")
    
    def add_log(self, level: str, message: str):
        timestamp = datetime.now().strftime("%H:%M:%S")
        colors = {
            "INFO": "#00ff41",
            "ERROR": "#ff4444",
            "WARNING": "#ffaa00",
            "DEBUG": "#00d4ff",
            "SUCCESS": "#00ff41",
        }
        color = colors.get(level, "#c9d1d9")
        
        self.append(f'<span style="color:#666;">[{timestamp}]</span> '
                   f'<span style="color:{color};">[{level}]</span> '
                   f'{message}')