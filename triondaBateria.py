# REQUISITO 1: Definição das duas variáveis para o teste
# (Você pode alterar estes valores para testar os diferentes cenários)
bateria_atual = 10
bola_em_jogo = True

# REQUISITO 2: Processamento das condições (If / Elif / Else) de forma ordenada

# Condição 1: Bateria abaixo de 15% E bola em jogo
if bateria_atual < 15 and bola_em_jogo == True:
    print("ALERTA MÁXIMO: Bateria baixa! Substitua a bola na próxima paralisação.")

# Condição 2: Bateria abaixo de 15%, mas bola NÃO está em jogo
elif bateria_atual < 15 and bola_em_jogo == False:
    print("Aviso: Bateria baixa. Aproveite a bola parada para trocá-la.")

# Condição 3 (Caso Geral): Bateria igual ou acima de 15%
else:
    print("Sistema Trionda operando normalmente. Bateria ok.")
