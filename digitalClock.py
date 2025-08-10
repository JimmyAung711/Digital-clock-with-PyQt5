import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QVBoxLayout
from PyQt5.QtCore import QTime, QTimer, Qt
from PyQt5.QtGui import QFont, QFontDatabase

class DigitalClock(QWidget):
          def __init__(self):
                  super().__init__()
                  self.time_Label = QLabel("12:00:00",self)
                  self.timer = QTimer(self)
                  self.initUI()
          def initUI(self):
                    self.setWindowTitle('Digital Clock')
                    self.setGeometry(600,400,400,100)
                    
                    vbox = QVBoxLayout()
                    vbox.addWidget(self.time_Label)
                    self.setLayout(vbox)
                    
                    self.time_Label.setAlignment(Qt.AlignCenter)
                    self.setStyleSheet(""" 
                                       QLabel{
                                               color: green;
                                               font-size: 150px;
                                               font-family: Arial;
                                               background-color: black;
                                       }
                                       """)
                    #fontID = QFontDatabase.addApplicationFont('ds_digital.zip')
                    #fontFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
                    #myFont = QFont(fontFamily, 150)
                    #self.time_Label.setFont(myFont)
                    self.timer.timeout.connect(self.updateTime)
                    self.timer.start(1000)
                    self.updateTime()
          def updateTime(self):
                      currentTime =QTime.currentTime().toString('hh:mm:ss AP')
                      self.time_Label.setText(currentTime)
          
if __name__ == "__main__":
          app = QApplication(sys.argv)
          clock = DigitalClock()
          clock.show()
          sys.exit(app.exec_())