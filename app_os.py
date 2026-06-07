import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QPushButton, QLabel, QTableWidget,
                             QTableWidgetItem, QHeaderView, QFrame, QMessageBox) # <- Adicionei o QMessageBox para alertas
from PyQt6.QtCore import Qt

# NOSSOS MÓDULOS SEPARADOS!
import db_storage # pyright: ignore[reportMissingImports]
import printer # pyright: ignore[reportMissingImports]

class ETechOSApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("E-TECH // Sistema de Assistência Técnica (O.S.)")
        self.resize(1024, 600)

        # ---------------------------------------------------------
        # ESTILO GLOBAL (QSS) - Night Theme (Preto e Roxo) 💜🖤
        # ---------------------------------------------------------
        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #0A0A0A; /* Preto profundo de fundo */
                color: #E6E6FA; /* Texto claro levemente lavanda */
                font-family: 'Fira Code', Consolas, 'Courier New', monospace;
                font-size: 14px;
            }
            QFrame#Sidebar {
                background-color: #120A1C; /* Preto com fundo bem sutil de roxo */
                border-right: 2px solid #5C2C90; /* Borda divisória roxa elegante */
            }
            QLabel#Title {
                font-size: 22px;
                font-weight: bold;
                color: #BB86FC; /* Roxo brilhante para o Logo */
            }
            QPushButton {
                background-color: #2D1445; /* Roxo escuro base */
                border: 1px solid #5C2C90;
                padding: 10px;
                border-radius: 4px;
                color: #FFFFFF;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #4A2372; /* Ilumina o roxo ao passar o mouse */
                border: 1px solid #BB86FC;
            }
            QPushButton#BtnSuccess {
                background-color: #6200EA; /* Roxo vibrante para "Nova O.S." */
                color: white;
            }
            QPushButton#BtnSuccess:hover {
                background-color: #7C4DFF; /* Roxo neon no hover */
            }
            QPushButton#BtnDanger {
                background-color: #7A003C; /* Vermelho/Roxo (Bordô) para não sair da paleta */
                color: white;
                border: 1px solid #99004D;
            }
            QPushButton#BtnDanger:hover {
                background-color: #A30052;
            }
            QTableWidget {
                background-color: #100C14; /* Preto puxado sutilmente pro roxo */
                alternate-background-color: #1A1325; /* Contraste das linhas */
                gridline-color: #3D225C; /* Linhas da grade roxas */
                border: 1px solid #3D225C;
                selection-background-color: #5C2C90; /* Cor ao clicar na linha */
                color: #E0E0E0;
            }
            QHeaderView::section {
                background-color: #221236; /* Cabeçalho da tabela */
                padding: 6px;
                border: 1px solid #3D225C;
                font-weight: bold;
                color: #BB86FC; /* Títulos das colunas em roxo claro */
            }
        """)

        # Prepara o banco de dados ao abrir o programa
        db_storage.inicializar_banco()

        # --- ESTRUTURA PRINCIPAL ---
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 1. BARRA LATERAL (Sidebar)
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(220)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 30, 20, 20)

        lbl_logo = QLabel("E-TECH O.S.")
        lbl_logo.setObjectName("Title")
        lbl_logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        btn_nova_os = QPushButton("Nova Ordem de Serviço")
        btn_nova_os.setObjectName("BtnSuccess")
        btn_nova_os.clicked.connect(self.gerar_os_teste)
        
        btn_clientes = QPushButton("Clientes e Aparelhos")
        
        btn_sair = QPushButton("Sair (ESC)")
        btn_sair.setObjectName("BtnDanger")
        btn_sair.clicked.connect(self.close)

        sidebar_layout.addWidget(lbl_logo)
        sidebar_layout.addSpacing(30)
        sidebar_layout.addWidget(btn_nova_os)
        sidebar_layout.addWidget(btn_clientes)
        sidebar_layout.addStretch()
        sidebar_layout.addWidget(btn_sair)

        # 2. ÁREA DE CONTEÚDO (Tabela de Serviços)
        content_area = QWidget()
        content_layout = QVBoxLayout(content_area)
        content_layout.setContentsMargins(30, 30, 30, 30)
        content_layout.setSpacing(15)

        lbl_titulo = QLabel("Serviços em Andamento // Monitor Principal")
        lbl_titulo.setStyleSheet("font-size: 16px; font-weight: bold; color: #BB86FC;") # Título roxinho

        # Configuração da Tabela
        self.tabela = QTableWidget(0, 5)
        self.tabela.setHorizontalHeaderLabels(["Nº O.S.", "Cliente", "Aparelho", "Defeito Reportado", "Estado"])
        self.tabela.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabela.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        self.tabela.verticalHeader().setVisible(False)
        self.tabela.setAlternatingRowColors(True)

        # Inserir alguns dados para ver a estética
        self.adicionar_linha("0001", "Ricardo Silva", "iPhone 13 Pro", "Ecrã partido / Touch fantasma", "Aguardar Peça")
        self.adicionar_linha("0002", "Ana Souza", "Micro-ondas LG", "Não aquece os alimentos", "Em Análise")
        self.adicionar_linha("0003", "Carlos Alberto", "Rádio Philco", "Botão de sintonia solto", "Pronto / Levantamento")

        content_layout.addWidget(lbl_titulo)
        content_layout.addWidget(self.tabela)

        # Adicionar tudo ao layout principal
        main_layout.addWidget(sidebar)
        main_layout.addWidget(content_area)
        
    def gerar_os_teste(self):
        """
        No futuro, isso abrirá uma janelinha (QDialog) para digitar os dados.
        Por enquanto, vamos simular a criação de uma O.S. para ver a integração funcionando!
        """
        # Dados simulados (depois virão de caixas de texto)
        cliente = "Mariana Alves"
        aparelho = "Samsung S22"
        defeito = "Não carrega a bateria"
        status = "Na Bancada"

        # 1. Salva no Banco de Dados (E já cria o cliente lá no fundo)
        os_id, data_entrada = db_storage.registrar_nova_os(cliente, aparelho, defeito, status)

        # 2. Atualiza a Tabela na Tela
        # Formata o número da O.S com zeros à esquerda (ex: 0004)
        self.adicionar_linha(f"{os_id:04d}", cliente, aparelho, defeito, status)

        # 3. Manda para a Impressora
        printer.imprimir_comprovante_entrada(os_id, cliente, aparelho, defeito, data_entrada)

        # 4. Avisa o usuário!
        QMessageBox.information(self, "Sucesso!", f"O.S. Nº {os_id:04d} gerada e impressa com sucesso!")        

    def adicionar_linha(self, os, cliente, aparelho, defeito, estado):
        """Função auxiliar para preencher a tabela dinamicamente"""
        row = self.tabela.rowCount()
        self.tabela.insertRow(row)
        self.tabela.setItem(row, 0, QTableWidgetItem(os))
        self.tabela.setItem(row, 1, QTableWidgetItem(cliente))
        self.tabela.setItem(row, 2, QTableWidgetItem(aparelho))
        self.tabela.setItem(row, 3, QTableWidgetItem(defeito))
        self.tabela.setItem(row, 4, QTableWidgetItem(estado))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = ETechOSApp()
    janela.show()
    sys.exit(app.exec())