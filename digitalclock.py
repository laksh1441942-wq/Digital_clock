import sys
from PyQt5.QtWidgets import QApplication, QLabel, QWidget,QVBoxLayout
from PyQt5.QtCore import QTime, QTimer, Qt
from PyQt5.QtGui import QFont, QFontDatabase  

class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label=QLabel(self)
        self.timer=QTimer()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.setGeometry(800,100,300,100)
        self.time_label.setAlignment(Qt.AlignCenter)

        vbox=QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setStyleSheet("font-size:70px;"
                                      "background-color:black;"
                                      "color:hsl(117, 100%, 51%);"
                                      )
        font_id=QFontDatabase.addApplicationFont("/Users/lakshsharma/Desktop/codes/PYQT/DS-DIGIB.TTF")
        font_family=QFontDatabase.applicationFontFamilies(font_id)[0]
        font=QFont(font_family,70)
        self.time_label.setFont(font)
        
        self.timer.timeout.connect(self.Update_time)
        self.timer.start(1000)
        self.Update_time()
        
    def Update_time(self):
        current=QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current)


if __name__=="__main__":
    app=QApplication(sys.argv)
    clock=DigitalClock()
    clock.show()
    sys.exit(app.exec_())

    