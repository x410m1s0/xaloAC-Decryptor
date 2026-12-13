# xaloAC
"""Cookie tablosu widget'ı"""
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

class CookieTableWidget(QTableWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setColumnCount(4)
        self.setHorizontalHeaderLabels(["Domain", "İsim", "Değer", "Güvenli"])
        self.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self.setAlternatingRowColors(True)
    
    def add_cookie(self, domain: str, name: str, value: str, secure: bool):
        row = self.rowCount()
        self.insertRow(row)
        self.setItem(row, 0, QTableWidgetItem(domain))
        self.setItem(row, 1, QTableWidgetItem(name))
        self.setItem(row, 2, QTableWidgetItem(value[:200]))
        
        secure_item = QTableWidgetItem("✅" if secure else "❌")
        secure_item.setTextAlignment(Qt.AlignCenter)
        self.setItem(row, 3, secure_item)