# xaloAC
"""Main GUI Window - PySide6"""
from __future__ import annotations
import sys
from pathlib import Path
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTextEdit, QProgressBar, QFileDialog,
    QTabWidget, QTableWidget, QTableWidgetItem, QStatusBar, QMenuBar,
    QMenu, QMessageBox, QComboBox, QCheckBox, QGroupBox, QSplitter,
)
from PySide6.QtCore import Qt, QThread, Signal, QTimer
from PySide6.QtGui import QAction, QFont, QColor, QPalette
from ...interfaces.i18n.loader import t

class AnalysisWorker(QThread):
    """Background analysis thread"""
    progress = Signal(int, str)
    finished = Signal(dict)
    error = Signal(str)
    
    def __init__(self, target_path: str, formats: list):
        super().__init__()
        self.target_path = target_path
        self.formats = formats
    
    def run(self):
        try:
            self.progress.emit(10, t("analysis.start"))
            # Run analysis here
            self.progress.emit(100, t("analysis.complete"))
            self.finished.emit({})
        except Exception as e:
            self.error.emit(str(e))

class MainWindow(QMainWindow):
    """XALOAC Enterprise GUI"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{t('app.title')} {t('app.version').format(version='9.0')}")
        self.setMinimumSize(1200, 800)
        self._setup_ui()
        self._setup_menu()
        self._setup_statusbar()
        self._apply_dark_theme()
    
    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # Target selection
        target_group = QGroupBox("Target")
        target_layout = QHBoxLayout()
        self.target_input = QLabel("No target selected")
        self.target_input.setStyleSheet("padding: 8px; border: 1px solid #555; border-radius: 4px;")
        browse_btn = QPushButton("Browse")
        browse_btn.clicked.connect(self._browse_target)
        target_layout.addWidget(self.target_input, 1)
        target_layout.addWidget(browse_btn)
        target_group.setLayout(target_layout)
        layout.addWidget(target_group)
        
        # Report formats
        format_group = QGroupBox("Report Formats")
        format_layout = QHBoxLayout()
        self.html_check = QCheckBox("HTML")
        self.html_check.setChecked(True)
        self.json_check = QCheckBox("JSON")
        self.json_check.setChecked(True)
        self.csv_check = QCheckBox("CSV")
        self.pdf_check = QCheckBox("PDF")
        format_layout.addWidget(self.html_check)
        format_layout.addWidget(self.json_check)
        format_layout.addWidget(self.csv_check)
        format_layout.addWidget(self.pdf_check)
        format_layout.addStretch()
        format_group.setLayout(format_layout)
        layout.addWidget(format_group)
        
        # Buttons
        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton(t("button.start"))
        self.start_btn.clicked.connect(self._start_analysis)
        self.stop_btn = QPushButton(t("button.stop"))
        self.stop_btn.setEnabled(False)
        self.export_btn = QPushButton(t("button.export"))
        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)
        btn_layout.addWidget(self.export_btn)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)
        
        # Progress
        self.progress_bar = QProgressBar()
        layout.addWidget(self.progress_bar)
        
        # Results tabs
        self.tabs = QTabWidget()
        self.passwords_table = QTableWidget()
        self.passwords_table.setColumnCount(3)
        self.passwords_table.setHorizontalHeaderLabels(["URL", "Username", "Password"])
        self.cookies_table = QTableWidget()
        self.cookies_table.setColumnCount(4)
        self.cookies_table.setHorizontalHeaderLabels(["Domain", "Name", "Value", "Secure"])
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        self.tabs.addTab(self.passwords_table, "Passwords")
        self.tabs.addTab(self.cookies_table, "Cookies")
        self.tabs.addTab(self.log_output, "Log")
        layout.addWidget(self.tabs, 1)
    
    def _setup_menu(self):
        menubar = self.menuBar()
        
        file_menu = menubar.addMenu(t("menu.file"))
        file_menu.addAction(t("button.export"))
        file_menu.addSeparator()
        file_menu.addAction("Exit", self.close)
        
        plugins_menu = menubar.addMenu(t("menu.plugins"))
        plugins_menu.addAction("Marketplace")
        plugins_menu.addAction("Installed")
        
        help_menu = menubar.addMenu(t("menu.help"))
        help_menu.addAction("About")
    
    def _setup_statusbar(self):
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_label = QLabel(t("status.ready"))
        self.status_bar.addWidget(self.status_label)
    
    def _apply_dark_theme(self):
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor(10, 10, 10))
        palette.setColor(QPalette.WindowText, QColor(200, 200, 200))
        palette.setColor(QPalette.Base, QColor(15, 15, 20))
        palette.setColor(QPalette.Text, QColor(200, 200, 200))
        palette.setColor(QPalette.Button, QColor(30, 30, 40))
        palette.setColor(QPalette.Highlight, QColor(112, 0, 204))
        QApplication.setPalette(palette)
    
    def _browse_target(self):
        path = QFileDialog.getExistingDirectory(self, "Select Browser Profile")
        if path:
            self.target_input.setText(path)
    
    def _start_analysis(self):
        target = self.target_input.text()
        if not target or target == "No target selected":
            QMessageBox.warning(self, "Error", "Please select a target first")
            return
        
        formats = []
        if self.html_check.isChecked(): formats.append("html")
        if self.json_check.isChecked(): formats.append("json")
        if self.csv_check.isChecked(): formats.append("csv")
        if self.pdf_check.isChecked(): formats.append("pdf")
        
        self.worker = AnalysisWorker(target, formats)
        self.worker.progress.connect(self._on_progress)
        self.worker.finished.connect(self._on_finished)
        self.worker.error.connect(self._on_error)
        self.worker.start()
        
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.status_label.setText(t("status.running"))
    
    def _on_progress(self, percent: int, message: str):
        self.progress_bar.setValue(percent)
        self.log_output.append(f"[{percent}%] {message}")
    
    def _on_finished(self, results: dict):
        self.progress_bar.setValue(100)
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.status_label.setText(t("status.done"))
        self.log_output.append("=== Analysis Complete ===")
    
    def _on_error(self, error: str):
        self.log_output.append(f"ERROR: {error}")
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()