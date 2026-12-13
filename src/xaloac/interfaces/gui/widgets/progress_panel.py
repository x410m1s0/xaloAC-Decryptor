# xaloAC
"""İlerleme paneli widget"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QProgressBar, QLabel
from PySide6.QtCore import Qt

class ProgressPanelWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        
        self.status_label = QLabel("Hazır")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: #00ff41; font-size: 14px; font-weight: bold;")
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #30363d;
                border-radius: 5px;
                text-align: center;
                background: #0d1117;
                color: #c9d1d9;
                height: 25px;
            }
            QProgressBar::chunk {
                background: linear-gradient(90deg, #7000cc, #00ff41);
                border-radius: 5px;
            }
        """)
        
        self.detail_label = QLabel("")
        self.detail_label.setAlignment(Qt.AlignCenter)
        self.detail_label.setStyleSheet("color: #8b949e;")
        
        layout.addWidget(self.status_label)
        layout.addWidget(self.progress_bar)
        layout.addWidget(self.detail_label)
    
    def update_progress(self, percent: int, message: str = ""):
        self.progress_bar.setValue(percent)
        if message:
            self.detail_label.setText(message)
    
    def set_status(self, status: str, color: str = "#00ff41"):
        self.status_label.setText(status)
        self.status_label.setStyleSheet(f"color: {color}; font-size: 14px; font-weight: bold;")