"""
Chemical Equipment Visualizer - Desktop Application (PyQt5)
============================================================

Installation:
pip install PyQt5 matplotlib pandas requests

Run:
python desktop_app.py
"""

import sys
import requests
import pandas as pd
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QFileDialog, 
                             QTableWidget, QTableWidgetItem, QMessageBox, 
                             QTabWidget, QGroupBox, QGridLayout)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QColor
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class UploadThread(QThread):
    """Thread for handling file upload to avoid blocking UI"""
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)
    
    def __init__(self, file_path, api_url):
        super().__init__()
        self.file_path = file_path
        self.api_url = api_url
    
    def run(self):
        try:
            with open(self.file_path, 'rb') as f:
                files = {'file': f}
                response = requests.post(self.api_url, files=files, timeout=30)
                
            if response.status_code == 201:
                self.finished.emit(response.json())
            else:
                self.error.emit(f"Upload failed: {response.text}")
        except Exception as e:
            self.error.emit(f"Error: {str(e)}")


class MatplotlibWidget(QWidget):
    """Widget for embedding Matplotlib charts"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.figure = Figure(figsize=(8, 6))
        self.canvas = FigureCanvas(self.figure)
        layout = QVBoxLayout()
        layout.addWidget(self.canvas)
        self.setLayout(layout)
    
    def plot_pie_chart(self, data, title):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        labels = list(data.keys())
        sizes = list(data.values())
        colors = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884D8']
        
        ax.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors[:len(labels)],
               startangle=90, textprops={'fontsize': 10})
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.axis('equal')
        
        self.canvas.draw()
    
    def plot_bar_chart(self, data, title, xlabel, ylabel):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        labels = list(data.keys())
        values = list(data.values())
        colors = ['#6366f1', '#8b5cf6', '#ec4899']
        
        bars = ax.bar(labels, values, color=colors[:len(labels)])
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=11)
        ax.set_ylabel(ylabel, fontsize=11)
        ax.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.2f}', ha='center', va='bottom', fontsize=10)
        
        self.canvas.draw()


class ChemicalEquipmentVisualizer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.api_base_url = "http://localhost:8000/api"
        self.current_data = None
        self.initUI()
    
    def initUI(self):
        self.setWindowTitle("Chemical Equipment Parameter Visualizer")
        self.setGeometry(100, 100, 1400, 900)
        
        # Central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Header
        header = QLabel("Chemical Equipment Parameter Visualizer")
        header.setFont(QFont("Arial", 20, QFont.Bold))
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("color: #1e40af; padding: 20px; background: #e0e7ff; border-radius: 10px;")
        main_layout.addWidget(header)
        
        # File Upload Section
        upload_group = QGroupBox("Upload CSV Data")
        upload_group.setStyleSheet("QGroupBox { font-weight: bold; font-size: 14px; padding: 15px; }")
        upload_layout = QHBoxLayout()
        
        self.file_label = QLabel("No file selected")
        self.file_label.setStyleSheet("padding: 10px; background: white; border: 1px solid #ccc; border-radius: 5px;")
        
        browse_btn = QPushButton("Browse CSV File")
        browse_btn.setStyleSheet("""
            QPushButton {
                background: #4f46e5;
                color: white;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #4338ca;
            }
        """)
        browse_btn.clicked.connect(self.browse_file)
        
        self.upload_btn = QPushButton("Upload & Analyze")
        self.upload_btn.setEnabled(False)
        self.upload_btn.setStyleSheet("""
            QPushButton {
                background: #10b981;
                color: white;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #059669;
            }
            QPushButton:disabled {
                background: #d1d5db;
            }
        """)
        self.upload_btn.clicked.connect(self.upload_file)
        
        upload_layout.addWidget(self.file_label, 3)
        upload_layout.addWidget(browse_btn, 1)
        upload_layout.addWidget(self.upload_btn, 1)
        upload_group.setLayout(upload_layout)
        main_layout.addWidget(upload_group)
        
        # Summary Statistics Section
        self.summary_group = QGroupBox("Summary Statistics")
        self.summary_group.setStyleSheet("QGroupBox { font-weight: bold; font-size: 14px; padding: 15px; }")
        summary_layout = QGridLayout()
        
        self.stat_labels = {}
        stats = [
            ("Total Equipment", "total"),
            ("Avg Flowrate", "flowrate"),
            ("Avg Pressure", "pressure"),
            ("Avg Temperature", "temperature")
        ]
        
        colors = ["#3b82f6", "#10b981", "#8b5cf6", "#f59e0b"]
        
        for idx, (stat_name, stat_key) in enumerate(stats):
            stat_widget = QWidget()
            stat_layout = QVBoxLayout()
            
            label = QLabel(stat_name)
            label.setAlignment(Qt.AlignCenter)
            label.setStyleSheet(f"color: white; font-size: 12px; padding: 5px;")
            
            value = QLabel("--")
            value.setAlignment(Qt.AlignCenter)
            value.setFont(QFont("Arial", 24, QFont.Bold))
            value.setStyleSheet(f"color: white; padding: 10px;")
            
            stat_layout.addWidget(label)
            stat_layout.addWidget(value)
            stat_widget.setLayout(stat_layout)
            stat_widget.setStyleSheet(f"background: {colors[idx]}; border-radius: 10px; padding: 10px;")
            
            summary_layout.addWidget(stat_widget, 0, idx)
            self.stat_labels[stat_key] = value
        
        self.summary_group.setLayout(summary_layout)
        self.summary_group.setVisible(False)
        main_layout.addWidget(self.summary_group)
        
        # Tabs for Data Table and Charts
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #ccc;
                border-radius: 5px;
            }
            QTabBar::tab {
                padding: 10px 20px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background: #4f46e5;
                color: white;
            }
        """)
        
        # Data Table Tab
        self.table_widget = QTableWidget()
        self.table_widget.setStyleSheet("""
            QTableWidget {
                background: white;
                border: none;
            }
            QHeaderView::section {
                background: #4f46e5;
                color: white;
                padding: 8px;
                font-weight: bold;
            }
        """)
        self.tabs.addTab(self.table_widget, "Data Table")
        
        # Charts Tab
        charts_widget = QWidget()
        charts_layout = QHBoxLayout()
        
        self.pie_chart = MatplotlibWidget()
        self.bar_chart = MatplotlibWidget()
        
        charts_layout.addWidget(self.pie_chart)
        charts_layout.addWidget(self.bar_chart)
        charts_widget.setLayout(charts_layout)
        self.tabs.addTab(charts_widget, "Visualizations")
        
        self.tabs.setVisible(False)
        main_layout.addWidget(self.tabs)
        
        # Status bar
        self.statusBar().showMessage("Ready")
    
    def browse_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV File", "", "CSV Files (*.csv)"
        )
        
        if file_path:
            self.file_path = file_path
            self.file_label.setText(file_path.split('/')[-1])
            self.upload_btn.setEnabled(True)
    
    def upload_file(self):
        self.statusBar().showMessage("Uploading file...")
        self.upload_btn.setEnabled(False)
        
        # Create and start upload thread
        self.upload_thread = UploadThread(
            self.file_path, 
            f"{self.api_base_url}/upload/"
        )
        self.upload_thread.finished.connect(self.on_upload_success)
        self.upload_thread.error.connect(self.on_upload_error)
        self.upload_thread.start()
    
    def on_upload_success(self, data):
        self.current_data = data
        self.display_data(data)
        self.statusBar().showMessage("File uploaded successfully!")
        self.upload_btn.setEnabled(True)
        QMessageBox.information(self, "Success", "CSV file uploaded and analyzed successfully!")
    
    def on_upload_error(self, error_msg):
        self.statusBar().showMessage("Upload failed")
        self.upload_btn.setEnabled(True)
        QMessageBox.critical(self, "Error", error_msg)
    
    def display_data(self, data):
        # Update summary statistics
        self.stat_labels['total'].setText(str(data['total_count']))
        self.stat_labels['flowrate'].setText(f"{data['avg_flowrate']:.2f}")
        self.stat_labels['pressure'].setText(f"{data['avg_pressure']:.2f}")
        self.stat_labels['temperature'].setText(f"{data['avg_temperature']:.2f}")
        self.summary_group.setVisible(True)
        
        # Populate data table
        equipment_data = data.get('equipment', [])
        self.table_widget.setRowCount(len(equipment_data))
        self.table_widget.setColumnCount(5)
        self.table_widget.setHorizontalHeaderLabels([
            'Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature'
        ])
        
        for row_idx, equipment in enumerate(equipment_data):
            self.table_widget.setItem(row_idx, 0, QTableWidgetItem(equipment['name']))
            self.table_widget.setItem(row_idx, 1, QTableWidgetItem(equipment['equipment_type']))
            self.table_widget.setItem(row_idx, 2, QTableWidgetItem(f"{equipment['flowrate']:.2f}"))
            self.table_widget.setItem(row_idx, 3, QTableWidgetItem(f"{equipment['pressure']:.2f}"))
            self.table_widget.setItem(row_idx, 4, QTableWidgetItem(f"{equipment['temperature']:.2f}"))
        
        self.table_widget.resizeColumnsToContents()
        
        # Update charts
        self.pie_chart.plot_pie_chart(
            data['equipment_types'], 
            'Equipment Type Distribution'
        )
        
        params = {
            'Avg Flowrate': data['avg_flowrate'],
            'Avg Pressure': data['avg_pressure'],
            'Avg Temperature': data['avg_temperature']
        }
        self.bar_chart.plot_bar_chart(
            params, 
            'Average Parameters', 
            'Parameters', 
            'Values'
        )
        
        self.tabs.setVisible(True)


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    # Set application palette
    from PyQt5.QtGui import QPalette
    palette = QPalette()
    palette.setColor(QPalette.Window, QColor(240, 240, 245))
    app.setPalette(palette)
    
    window = ChemicalEquipmentVisualizer()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()