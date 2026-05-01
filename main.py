import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel,
                                                       QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt

class ClimaApp(QWidget):
    def __init__(self):
        super().__init__()
        self.cidade_label = QLabel("Insira o nome da Cidade: ", self)
        self.cidade_input = QLineEdit(self)
        self.pegar_clima_button = QPushButton("Pegar Clima", self)
        self.temperatura_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.descricao_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Clima App")

        vbox = QVBoxLayout()

        vbox.addWidget(self.cidade_label)
        vbox.addWidget(self.cidade_input)
        vbox.addWidget(self.pegar_clima_button)
        vbox.addWidget(self.temperatura_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.descricao_label)

        self.setLayout(vbox)

        self.cidade_label.setAlignment(Qt.AlignCenter)
        self.cidade_input.setAlignment(Qt.AlignCenter)
        self.temperatura_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.descricao_label.setAlignment(Qt.AlignCenter)

        self.cidade_label.setObjectName("cidade_label")
        self.cidade_input.setObjectName("cidade_input")
        self.pegar_clima_button.setObjectName("pegar_clima_button")
        self.temperatura_label.setObjectName("temperatura_label")
        self.emoji_label.setObjectName("emoji_label")
        self.descricao_label.setObjectName("descricao_label")

        self.setStyleSheet("""
            QLabel, QPushButton{
                font-family: calibri;
            }
            QLabel#cidade_label{
                font-size: 40px;
                font-style: italic;
            }
            QLineEdit#cidade_input{
                font-size: 40px;
            }
            QPushButton#pegar_clima_button{
                font-size: 30px;
                font-weight: bold;
            }
            QLabel#temperatura_label{
                font-size: 75px;
            }
            QLabel#emoji_label{
                font-size: 100px;
                font-family: Segoe UI emoji;
            }
            QLabel#descricao_label{
                font-size: 50px;
            }
        """)

        self.pegar_clima_button.clicked.connect(self.pegar_clima)

    def pegar_clima(self):

        api_key = "Inserir a Key da API da OpenWeather aqui"
        cidade = self.cidade_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={api_key}"

        try:
            resposta = requests.get(url)
            resposta.raise_for_status()
            dado = resposta.json()

            if dado["cod"] == 200:
                self.mostrar_clima(dado)

        except requests.exceptions.HTTPError as http_error:
            match resposta.status_code:
                case 400:
                    self.mostrar_erro("Requisição inválida:\nPor favor, verifique sua entrada")
                case 401:
                    self.mostrar_erro("Não autorizado:\nChave de API inválida")
                case 403:
                    self.mostrar_erro("Proibido:\nAcesso negado")
                case 404:
                    self.mostrar_erro("Não encontrado:\nCidade não encontrada")
                case 500:
                    self.mostrar_erro("Erro Interno do Servidor:\nPor favor, tente novamente mais tarde")
                case 502:
                    self.mostrar_erro("Bad Gateway:\nResposta inválida do servidor")
                case 503:
                    self.mostrar_erro("Serviço Indisponível:\nO servidor está fora do ar")
                case 504:
                    self.mostrar_erro("Gateway Timeout:\nSem resposta do servidor")
                case _:
                    self.mostrar_erro(f"Ocorreu um erro HTTP:\n{http_error}")

        except requests.exceptions.ConnectionError:
            self.mostrar_erro("Erro de Conexão:\nVerifique sua conexão com a internet")
        except requests.exceptions.Timeout:
            self.mostrar_erro("Erro de Tempo Limite:\nA requisição expirou")
        except requests.exceptions.TooManyRedirects:
            self.mostrar_erro("Excesso de Redirecionamentos:\nVerifique a URL")
        except requests.exceptions.RequestException as req_error:
            self.mostrar_erro(f"Erro na Requisição:\n{req_error}")

    def mostrar_erro(self, message):
        self.temperatura_label.setStyleSheet("font-size: 30px;")
        self.temperatura_label.setText(message)
        self.emoji_label.clear()
        self.descricao_label.clear()

    def mostrar_clima(self, dado):
        self.temperatura_label.setStyleSheet("font-size: 75px;")
        temperatura_k = dado["main"]["temp"]
        temperatura_c = temperatura_k - 273.15
        clima_id = dado["weather"][0]["id"]
        clima_descricao = dado["weather"][0]["description"]

        self.temperatura_label.setText(f"{temperatura_c:.0f}°C")
        self.emoji_label.setText(self.pegar_clima_emoji(clima_id))
        self.descricao_label.setText(clima_descricao)

    @staticmethod
    def pegar_clima_emoji(clima_id):

        if 200 <= clima_id <= 232:
            return "⛈"
        elif 300 <= clima_id <= 321:
            return "🌦"
        elif 500 <= clima_id <= 531:
            return "🌧"
        elif 600 <= clima_id <= 622:
            return "❄"
        elif 701 <= clima_id <= 741:
            return "🌫"
        elif clima_id == 762:
            return "🌋"
        elif clima_id == 771:
            return "💨"
        elif clima_id == 781:
            return "🌪"
        elif clima_id == 800:
            return "☀"
        elif 801 <= clima_id <= 804:
            return "☁"
        else:
            return ""

if __name__ == "__main__":
    app = QApplication(sys.argv)
    clima_app = ClimaApp()
    clima_app.show()
    sys.exit(app.exec_())