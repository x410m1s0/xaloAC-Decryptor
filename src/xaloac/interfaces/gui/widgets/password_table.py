# xaloAC
"""Şifre tablosu widget'ı"""
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont

class PasswordTableWidget(QTableWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setColumnCount(3)
        self.setHorizontalHeaderLabels(["URL", "Kullanıcı", "Şifre"])
        self.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.setAlternatingRowColors(True)
        self.setSortingEnabled(True)
    
    def add_password(self, url: str, username: str, password: str):
        row = self.rowCount()
        self.insertRow(row)
        
        url_item = QTableWidgetItem(url)
        url_item.setForeground(QColor("#00d4ff"))
        
        user_item = QTableWidgetItem(username)
        user_item.setForeground(QColor("#c9d1d9"))
        
        pass_item = QTableWidgetItem(password)
        pass_item.setForeground(QColor("#ff4444"))
        pass_font = QFont("Courier New", 10)
        pass_font.setBold(True)
        pass_item.setFont(pass_font)
        
        self.setItem(row, 0, url_item)
        self.setItem(row, 1, user_item)
        self.setItem(row, 2, pass_item)