from PySide6.QtWidgets import QMainWindow, QLabel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Word → eBook Publisher")
        self.resize(1200, 800)
        self.setCentralWidget(QLabel("Word → eBook Publisher"))
