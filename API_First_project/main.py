import sys
import requests

from PyQt5.QtWidgets import QApplication, QPushButton, QVBoxLayout, QWidget, QLabel, QLineEdit

from PyQt5.QtCore import Qt

class IP_getter(QWidget):
    def __init__(self):
        super().__init__()
        self.ip_label = QLabel("Enter IP Address to determine it's location:", self)
        self.ip_input = QLineEdit(self)
        self.get_ip_button = QPushButton("Get IP", self)
        self.location_output = QLabel("Location", self)
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("IP Location Finder")

        vbox = QVBoxLayout()

        vbox.addWidget(self.ip_label)
        vbox.addWidget(self.ip_input)
        vbox.addWidget(self.get_ip_button)
        vbox.addWidget(self.location_output)

        self.setLayout(vbox)

        self.ip_label.setAlignment(Qt.AlignCenter)
        self.location_output.setAlignment(Qt.AlignCenter)

        self.ip_label.setObjectName("ip_label")
        self.location_output.setObjectName("location_output")



        self.ip_label.setStyleSheet("font-family: Times New Roman; font-size: 26px;  font-weight: bold;")
        self.location_output.setStyleSheet("font-size: 14px; font-weight: bold;")
        self.get_ip_button.setStyleSheet("font-family: Times New Roman; font-size: 14px; font-weight: bold;")


        self.get_ip_button.clicked.connect(self.get_ip_location)

    def get_ip_location(self):

        #api_key = "https://ip-api.com/#88.212.18.47"
        ip_address = self.ip_input.text()
        url = f"http://ip-api.com/json/{ip_address}"

        try:
            responce = requests.get(url, timeout=5)
            data = responce.json()
        except requests.exceptions.Timeout:
            self.display_error({"status": "fail", "message": "Request timed out"})
        except requests.exceptions.ConnectionError:
            self.display_error({"status": "fail", "message": "No internet connection"})
        except requests.exceptions.HTTPError as e:
            self.display_error({"status": "fail", "message": f"HTTP error: {e}"})
        except requests.exceptions.RequestException as e:
            self.display_error({"status": "fail", "message": f"Request failed: {e}"})
        if data["status"] == 'success':
            self.display_ip(data)
        else:
            self.display_error(data)
       

    def display_error(self, data):
        self.location_output.setStyleSheet("font-family: Times New Roman; font-size: 30px;")
        self.location_output.setText(f"{data['status']}: {data['message']}")

    def display_ip(self, data):
        self.location_output.setStyleSheet("font-family: Times New Roman; font-size: 30px;")
        location_text = f"{data['city']}, {data['country']}, {data['zip']}, {data['isp']}, {data['org']},{data['as']}, {data['query']}"
        self.location_output.setText(location_text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ip_app = IP_getter()
    #ip_app.init_ui()
    ip_app.show()
    sys.exit(app.exec_())
    