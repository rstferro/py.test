def imprimir_comprovante_entrada(os_id, cliente, aparelho, defeito, data_entrada):
    """
    Formata o texto e envia para a impressora térmica.
    Futuramente, integraremos aqui a biblioteca 'python-escpos' ou 'win32print'.
    """
    
    # Formatação do Recibo (Estilo ESC/POS)
    recibo = f"""
================================
       E-TECH ASSISTENCIA
================================
 COMPROVANTE DE ENTRADA (O.S.)
--------------------------------
 O.S. NUMERO : {os_id:04d}
 DATA ENTRADA: {data_entrada}
--------------------------------
 CLIENTE : {cliente.upper()}
 APARELHO: {aparelho.upper()}
 DEFEITO : {defeito.upper()}
--------------------------------
 
 DECLARO QUE DEIXEI O APARELHO
 PARA ORCAMENTO/REPARO.


 ______________________________
      ASSINATURA DO CLIENTE
      
================================
"""
    # Por enquanto, vamos printar no terminal do VS Code para testar.
    # Quando formos ligar a Elgin i9, substituiremos esse print pelos comandos da impressora!
    print("Enviando para impressora...")
    print(recibo)
    return True