import sys
import time
import builtins

Pontos = 0
Vidas = 100
OpcoesValidas = "AaBbCcDd"
def MostrarVidas():
    print("\033[36mVidas restantes:", Vidas, "\033[0m\n")
    if Vidas <= 0:
        print_rapido("""\033[31m
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣀⣀⣀⣠⣼⠀⠀⠀⠀⠈⠙⡆⢤⠀⠀⠀⠀⠀⣷⣄⣀⣀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣴⣾⣿⣿⣿⣿⣿⣿⡿⢿⡷⡆⠀⣵⣶⣿⣾⣷⣸⣄⠀⠀⠀⢰⠾⡿⢿⣿⣿⣿⣿⣿⣿⣷⣦⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣾⣿⣿⣿⣿⣽⣿⣿⣿⣿⡟⠀⠀⠀⠀⣾⣿⣿⣿⣿⣿⣿⣿⣄⠀⠀⠀⠀⠀⠀⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⡾⣻⣵⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠁⠀⠀⠀⠐⣻⣿⣿⡏⢹⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣮⣟⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⢿⣿⣿⣿⡄⠀⠀⠀⠀⢻⣿⣿⣷⡌⠸⣿⣾⢿⡧⠀⠀⠀⠀⠀⢀⣿⣿⣿⡿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣠⣾⡿⢛⣵⣾⣿⣿⣿⣿⣿⣯⣾⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⢻⣿⣿⣿⣶⣌⠙⠋⠁⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣷⣽⣿⣿⣿⣿⣿⣷⣮⡙⢿⣿⣆⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣰⡿⢋⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⣿⣿⣿⣿⣧⡀⠀⠀⠀⣠⣽⣿⣿⣿⣿⣷⣦⡀⠀⠀⠀⢀⣼⣿⣿⣿⣿⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣝⢿⣇⠀⠀⠀⠀
⠀⠀⠀⣴⣯⣴⣿⣿⠿⢿⣿⣿⣿⣿⣿⣿⡿⢫⣾⣿⣿⣿⣿⣿⣿⡦⢀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⢴⣿⣿⣿⣿⣿⣿⣷⣝⢿⣿⣿⣿⣿⣿⣿⡿⠿⣿⣿⣧⣽⣦⠀⠀⠀
⠀⠀⣼⣿⣿⣿⠟⢁⣴⣿⡿⢿⣿⣿⡿⠛⣰⣿⠟⣻⣿⣿⣿⣿⣿⣿⣿⡿⠿⠋⢿⣿⣿⣿⣿⣿⠻⢿⣿⣿⣿⣿⣿⣿⣿⣟⠻⣿⣆⠙⢿⣿⣿⡿⢿⣿⣦⡈⠻⣿⣿⣿⣧⠀⠀
⠀⡼⣻⣿⡟⢁⣴⡿⠋⠁⢀⣼⣿⠟⠁⣰⣿⠁⢰⣿⣿⣿⡿⣿⣿⣿⠿⠀⣠⣤⣾⣿⣿⣿⣿⣿⠀⠀⠽⣿⣿⣿⢿⣿⣿⣿⡆⠈⢿⣆⠀⠻⣿⣧⡀⠈⠙⢿⣦⡈⠻⣿⣟⢧⠀
⠀⣱⣿⠋⢠⡾⠋⠀⢀⣠⡾⠟⠁⠀⢀⣿⠟⠀⢸⣿⠙⣿⠀⠈⢿⠏⠀⣾⣿⠛⣻⣿⣿⣿⣿⣯⣤⠀⠀⠹⡿⠁⠀⣿⠏⣿⡇⠀⠹⣿⡄⠀⠈⠻⢷⣄⡀⠀⠙⢷⣄⠙⣿⣎⠂
⢠⣿⠏⠀⣏⢀⣠⠴⠛⠉⠀⠀⠀⠀⠈⠁⠀⠀⠀⠛⠀⠈⠀⠀⠀⠀⠈⢿⣿⣼⣿⣿⣿⣿⢿⣿⣿⣶⠀⠀⠀⠀⠀⠁⠀⠛⠀⠀⠀⠀⠁⠀⠀⠀⠀⠉⠛⠦⣄⣀⣹⠀⠹⣿⡄
⣼⡟⠀⣼⣿⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠛⠛⠛⠋⠁⠀⢹⣿⣿⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⢿⣧⠀⢻⣷
⣿⠃⢰⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣰⣶⣦⣤⠀⠀⣿⡿⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⡆⠘⣿
⣿⠀⢸⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⡟⠁⠈⢻⣷⣸⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣧⠀⣿
⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⣷⣀⣀⣸⣿⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⣿
⢸⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠛⣿⡿⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⡇
⠈⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⠁
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢷⣴⡿⣷⠀⠀⢰⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠴⡿⣟⣿⣿⣶⡶⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
""")
        print("\n\033[31mVocê não tem mais vidas! O dragão de Merlin se alimenta de você.\033[0m\n")

        print(f"Você conseguiu {Pontos} Pontos!")
        exit()

print_rapido = builtins.print

# Criar o print lento que substitui o padrão
def print_lento(*args, sep=' ', end='\n', delay=0.00001):
    texto = sep.join(str(arg) for arg in args) + end
    for caractere in texto:
        sys.stdout.write(caractere)
        sys.stdout.flush()
        time.sleep(delay)

# Substituir o print padrão por print lento
builtins.print = print_lento

print_rapido("""\033[34m
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⣤⣤⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣶⠟⠛⠉⠉⠉⠛⠻⢿⣶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⣍⠻⢿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢧⣄⠛⢿⣶⣄⣠⡾⣧⡀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣿⣷⣦⡉⠻⣫⣾⡽⣷⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⠇⠀⠀⣀⣀⡀⠀⠀⠀⠀⣀⣀⡀⠀⠸⣿⠻⣿⣾⡿⠃⠹⣿⣷⡀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⣿⠟⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠻⣿⣇⠀⠉⠀⠀⠀⠈⠛⠛⠒⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⠃⢀⣀⣠⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣀⡀⠘⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣴⣶⡿⠿⠟⠋⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠙⠛⠿⢿⣶⣦⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣠⣴⣾⠿⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠿⣷⣦⣄⡀⠀⠀⠀⠀
⠀⣀⣴⣾⣿⣛⣁⣤⣤⣀⣀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣀⣀⣠⣤⣌⣛⣿⣷⣦⣀⠀
⣼⡿⣿⣿⣿⣿⣿⣿⠋⠉⢹⡿⠻⣿⣿⡶⠒⠒⠲⣶⣶⣶⣶⣶⣶⡶⠖⠒⠲⢾⣿⣿⠟⢿⡏⠉⠙⣿⣿⣿⣿⣿⣿⢿⣷
⢹⣷⡙⢿⣿⣿⠾⠍⠁⠀⣾⠇⠀⢻⠀⢈⣻⣷⣶⣤⣤⡽⠟⢯⣤⣤⣴⣾⣿⡁⠀⡟⠀⠘⣷⠀⠈⠩⠷⣿⣿⡿⢋⣾⡟
⠀⠙⢿⣶⣭⣛⡿⠷⠤⣼⠏⢠⢶⣾⠀⠀⠙⠓⢦⣼⣿⡇⠀⢸⣿⣧⣴⠟⠋⠀⠀⣿⡄⡄⠹⣧⠤⠾⠿⣛⣭⣴⡿⠋⠀
⠀⠀⠀⠈⠛⠻⠿⣷⣶⠟⢰⡏⢸⣇⠀⠀⠀⠈⠉⢉⣹⠇⠀⠘⣏⡉⠉⠁⠀⠀⠀⢸⡇⢹⡆⠻⣶⣾⠿⠟⠛⠉⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢠⡏⢠⡟⠀⣼⣿⣄⠀⠀⠀⡼⠋⠻⠀⠀⠀⠾⠉⢳⡀⠀⠀⣠⣿⣷⠀⢹⡄⢹⣆⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢀⣟⣠⡿⢀⣼⡇⢹⣝⡷⣤⣼⣳⠴⠛⠳⠤⠔⠛⠦⣞⣷⣤⢴⣫⡟⠸⣷⡀⢿⣄⣻⡀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠸⢋⣿⠁⣼⢹⣆⠀⠉⠛⠛⠉⠁⠀⠀⣀⣿⣄⠀⠀⠀⠉⠛⠛⠉⠀⢠⡏⢧⠀⢿⡝⠇⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣼⡇⣰⠃⠈⢿⣦⣄⣀⣀⣀⣤⡴⠞⠋⠉⠉⠳⢦⣤⣀⣀⣀⣠⣴⡿⠁⠘⣦⢸⣷⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢿⣿⡏⢠⠄⢸⣧⠉⠉⢻⣀⣠⡶⠞⠛⠉⠛⠳⢶⣤⣀⡟⠉⠉⢸⡇⠀⡄⢹⡿⠟⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢸⣡⡏⠀⡄⢿⡀⠀⠀⠛⠉⠀⠀⠀⠀⠀⠀⠀⠉⠛⠁⠀⢀⡿⢡⡀⢹⣬⡇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠸⡿⣇⢸⣿⢸⣷⣼⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣧⣾⡇⣼⣧⣸⢻⡇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⠹⣿⡏⡿⣧⣤⠀⠀⠀⠀⠀⠀⠀⠀⠀⣤⣾⣿⠻⣿⠏⢿⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠁⠀⠻⣿⣦⣾⠀⠀⠀⠀⠀⣶⣤⡟⠟⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⢻⣧⡀⠀⠀⣼⡿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢷⣦⡾⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
\033[0m""")

print("Seja bem-vindo a torre do conhecimento aventureiro! Tenho Certeza que você é mais um em busca do \033[33m\033[5mTesouro Secreto\033[0m no topo da torre.\n")
print("Eu sou Merlin, o guardião desta torre.\n")
print("Você está prestes a embarcar em uma jornada de aprendizado e desafios.")
print("Nesta aventura, você enfrentará perguntas sobre matrizes.")
print("Cada resposta correta lhe dará \033[35mpontos\033[0m, mas cuidado, errar pode custar vidas!")
print("E você tem apenas \033[36m3 vidas\033[0m\n")
print("Não que você deva se preocupar com isso, certo?\n")
print("De toda Maneira, se você partir dessa pra melhor, Meu dragão terá o que comer \033[31mHA HA HA!\033[0m\n\n")
print("Entao, chega de conversa, você está pronto?\n")
print("1) Sim, estou pronto para o desafio!")
print("2) Não, quero desistir da aventura.")

inicio = input()
while inicio not in ["1", "2"]:
        print("Opção inválida. Por favor, digite 1 ou 2.\n")
        inicio = input("Resposta: \n")
if inicio == "1":
    print("\n\033[4mVocê mal abre a boca para aceitar o desafio e num instante é teleportado para o primeiro andar\033[0m\n")
elif inicio == "2":
    print("\n\033[31mVocê desistiu da aventura. Voltou para sua casa e viveu uma vida fatídica até o fim dos seus dias.\033[0m\n")
    exit()




print("Primeiro Andar: Visualização de Matrizes\n")
print("\033[3mVocê entra no primeiro andar da torre. É uma sala completamente branca, iluminada por uma luz intensa cuja origem é impossível de identificar.")
print("\033[3mNo centro da sala há apenas duas presenças: uma árvore colossal, de folhas prateadas, e uma imponente coruja empoleirada entre seus galhos.\n")
print_rapido("""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣤⣶⣶⣶⣶⣦⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢦⣤⣤⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⣤⣤⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣿⠟⠁⢀⣈⠙⢿⣿⣿⣿⠟⠁⢀⣈⠙⢿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⣿⠀⢻⣿⡿⠂⣸⣿⣿⣿⠀⢻⣿⡿⠀⣸⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣷⣤⣄⣤⣴⣿⠁⠀⣻⣷⣤⣄⣤⣴⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⣿⣿⣿⣿⣿⣿⣿⣧⢠⣿⣿⣿⣿⣿⣿⣿⣿⣝⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⣿⣿⣿⣿⠟⣭⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣆⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣻⣻⣿⣿⠇⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⡀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⠿⢟⠿⢿⣿⡄⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡿⡿⢿⣿⣿⣷⡈⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢿⣾⣷⣾⣿⣿⣷⣄⠙⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣮⣶⣭⣭⣛⣽⣿⣿⣦⣈⠙⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢷⣭⣯⣻⣝⣛⣿⣿⣿⣿⣶⣤⣉⠛⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⠀⠀
⠀⠀⠀⠀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣿⣛⣛⠿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⣉⡛⠿⣿⣿⣿⣿⣿⣿⣇⠀
⠀⠀⠀⠀⠈⠙⠷⣶⣤⣄⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢿⡿⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣯⣽⣿⣿⣿⣿⡄
⠀⠀⠀⠀⠀⠰⣄⠀⣀⠉⠉⠛⠛⠷⠶⣦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⠙⢿⣧
⠀⠀⠀⠘⠛⠓⢉⡄⡹⠆⠀⠀⠀⠀⠀⠉⠛⠿⢷⣶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⣿⣿⣿⡏⠛⠛⠛⠛⠛⠊⢿⣿⣿⠀⠀⠙
⠀⠀⠀⠀⠀⠀⠉⠛⠋⠢⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣿⣷⣦⣄⣀⡀⠀⠀⢀⣀⣼⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠈⢻⣿⡀⠀⠀
⠈⠉⠙⠒⠲⠶⠶⢶⣶⣤⣬⣽⣶⣦⣤⣤⣤⣶⣶⣿⡿⠿⠿⠟⠛⠿⠿⠏⣴⣿⣿⠟⣛⣛⣋⣀⣀⡀⠀⠀⡀⠀⠀⠀⠀⠹⡇⠀⠀
⠀⠀⠀⠀⢀⣠⠶⠛⠋⠉⠉⠁⠀⠈⠉⠉⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠈⢏⠈⡏⠈⠛⠛⠻⠿⢿⣿⣿⣿⣿⣿⣶⣦⣤⣤⠑⠀⠀
⠀⠀⠀⠐⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠛⠻⠿⣿⡇⠀⠀⠀
""")

print("\033[3mA coruja te encara com seus olhos penetrantes. Sem mover o bico, sua voz ecoa diretamente em sua mente:\n")
print('\033[34m"Vejo que você busca sabedoria... Mas antes, deverá provar que sua mente é digna."\033[0m\n')
print("\033[3mAs luzes da sala oscilam. Imagens formadas por matrizes flutuam diante de seus olhos, como enigmas visuais que testam sua percepção.\n")
print('\033[34m"Resolva-os... ou permaneça aqui, como tantos antes de ti."\033[0m\n\n')

#Pergunta Triangular Superior
print("| 1  2  3 |")
print("| 0  5  6 |")
print("| 0  0  9 |\n")
print("Essa matriz é um exemplo de qual tipo?")

print("A) Matriz triangular inferior")
print("B) Matriz transposta")
print("C) Matriz triangular superior") #Correta
print("D) Matriz nula\n")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
        print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
        resposta = input("Resposta: ")

if resposta.upper() == "C":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print('A matriz quadrada tem o mesmo número de linhas e colunas, formando literalmente um \n"quadrado" de eled. Essa estrutura permite que ela seja usada em operações \nespeciais como determinantes e traços.\n')

MostrarVidas()

print("\n" + "-"*60 + "\n")

#Pergunta Triangular Inferior
print("\nConsidere a matriz abaixo:\n")
print("| 1  0  0 |")
print("| 2  3  0 |")
print("| 4  5  6 |\n")
print("Essa matriz é um exemplo de qual tipo?")

print("A) Matriz triangular inferior") #Correta
print("B) Matriz transposta")
print("C) Matriz triangular superior")
print("D) Matriz nula")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
        print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
        resposta = input("Resposta: ")
if resposta.upper() == "A":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

MostrarVidas()

print("\n" + "-"*60 + "\n")

#Pergunta Matriz Transposta
print("\nConsidere a matriz abaixo:\n")
print("     | 1  2 |")
print("A:   | 3  4 |     B:   | 1  2  3 |")
print("     | 5  6 |          | 4  5  6 |\n")
print("A matriz B foi obtida a partir da matriz A por qual operação??")

print("A) Soma")
print("B) Transposição") #Correta
print("C) Inversão")
print("D) Multiplicação por um escalar")


resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
        print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
        resposta = input("Resposta: ")
if resposta.upper() == "B":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

MostrarVidas()

print("\n" + "-"*60 + "\n")

print("Um silêncio absoluto toma conta da sala.")
print("A última matriz se dissolve no ar, como poeira de luz, enquanto a coruja abre lentamente suas asas em um gesto solene.")
print("Sua voz telepática ecoa uma última vez, agora envolta por um tom de respeito:\033[0m\n")

print('\033[34m"Muito bem... poucos enfrentaram meu olhar e resistiram. Você provou que sua mente é digna."\033[0m\n')

print("A árvore atrás dela começa a pulsar com uma luz intensa e viva. Galhos se separam suavemente, revelando um círculo rúnico gravado no chão.")
print("A coruja inclina a cabeça com reverência. Ao pisar no círculo, uma energia quente envolve seu corpo.\033[0m\n")

print("Em um piscar de olhos, a luz engole a sala. Quando sua visão retorna, você já não está mais lá...")
print("Você sente o ar mais denso, o ambiente mais frio. O segundo andar da torre o aguarda...\n")

print("\n" + "-"*60 + "\n")

print("Você pisa no segundo andar da torre. A escuridão é total, e o silêncio quase insuportável.")
print("Nenhuma luz guia seus passos, e o ar parece espesso, carregado de segredos não revelados.")
print("De repente, uma voz sussurra bem perto do seu ouvido, como se viesse das próprias sombras que te cercam.")
print("Você se vira, mas não há ninguém ali.\033[0m\n")

print('\033[34m"Este andar não se revela a olhos comuns..."')
print('"Somente aqueles que desvendam o enigma por trás das formas podem prosseguir."')
print('"Escute atentamente e responda: quem sou eu?"\033\n[0m')

print("As sombras ao seu redor começam a dançar, formando símbolos e figuras abstratas — pistas ocultas sobre matrizes matemáticas.\n")

print('\033[34m"Cada charada será uma chave, cada resposta, um passo adiante na escuridão."\033[0m\n')

# Pergunta 1
print("\nSou equilibrada por natureza...")
print("Eu sempre mantenho o mesmo número de linhas e colunas, garantindo um formato simétrico. Quem sou eu?\n")

print("A) Matriz Retangular")
print("B) Matriz Nula")
print("C) Matriz Quadrada") #Correta
print("D) Matriz Escalar\n")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "C":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

MostrarVidas()
print("\n" + "-"*60 + "\n")

# Pergunta 2
print("\nSou assimétrica de propósito!")
print("Tenho mais colunas que linhas (ou o contrário), por isso nunca sou um quadrado. Quem sou eu?\n")

print("A) Matriz Diagonal")
print("B) Matriz Retangular") #Correta
print("C) Matriz Quadrada")
print("D) Matriz Simétrica\n")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "B":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

MostrarVidas()
print("\n" + "-"*60 + "\n")

# Pergunta 3
print("\nNão gosto de números diferentes!")
print("Todos os meus elementos são iguais... e todos eles são nulos! Sou usada para representar a ausência de valores. Quem sou eu?\n")

print("A) Matriz Identidade")
print("B) Matriz Escalar")
print("C) Matriz Zero") #Correta
print("D) Matriz Transposta\n")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "C":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

MostrarVidas()
print("\n" + "-"*60 + "\n")

print("As palavras ecoam na escuridão enquanto a última charada se dissipa no silêncio.")
print("Uma sensação de alívio e conquista toma conta do ambiente, e a voz sussurrante retorna...\n")

print('\033[34m"Você enxergou além dos números... decifrou o que muitos não ousariam. Sua mente permanece afiada."\033[0m\n')

print("O chão sob seus pés começa a brilhar com símbolos arcanos que você não entende.")
print("A escuridão recua, e uma luz intensa envolve seu corpo.\n")

print("Você já sabe dizer está sendo levado ao Terceiro andar da torre...\n\n")

print("\n" + "-"*60 + "\n")


print("\033[90mO chão treme sob seus pés enquanto você sobe mais um degrau da torre ancestral.")
print("As paredes de pedra começam a pulsar levemente com uma energia azulada, como se estivessem... vivas.\033[0m\n")

print("""\033[38;2;128;128;128m
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠤⠒⠉⣐⢢⢄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢀⠠⠐⠈⣀⢄⠢⠑⠈⡈⢄⠪⠐⠢⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢸⠁⢂⠌⡈⠀⣠⡐⠝⠊⢀⠠⠒⠉⢸⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣤⣔⣨⣽⠅⡂⠄⡀⠁⠂⢤⠐⠈⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⡛⢕⣪⣿⢶⣤⣀⠀⠁⡂⢼⢄⡆⡄⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢈⠈⢰⣾⠃⢸⢻⡟⠻⣶⣤⣹⡥⠂⠁⣇⠀⢀⢸⡂⣄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⡮⢑⣼⣕⣬⢘⡿⢷⣤⣿⠻⢹⠥⠐⠨⢓⠨⢒⢹⠋⢴⡌⠂⢄⠀⠀⠀
⠀⠀⠀⠫⣐⠸⡇⢌⣺⢸⢹⣿⣟⠻⠘⠀⠀⡀⢄⡪⠐⣈⡢⡉⠮⠃⢵⠬⣢⣄
⠀⠀⢸⠂⠀⠀⠃⢸⠀⡼⢸⣿⡇⠈⠀⡂⡅⢖⠱⡦⠓⠨⣁⠱⣀⠢⢕⡂⢽⢻
⠀⠀⢸⠀⠀⠀⠣⢼⠌⡘⣼⢡⣐⢸⡂⠅⠪⢐⢥⣯⠴⢕⣢⣽⣭⠻⣤⡄⢸⢀
⠀⠀⣰⠠⣀⢐⠏⢸⢕⡯⢿⠬⡂⢌⠀⠑⠌⡀⢹⣆⠭⣛⣻⣯⣳⢿⣟⡅⢸⠈
⠀⠀⡗⠥⡑⢹⢅⢺⢔⠏⣸⠅⠂⢷⠠⡐⠄⡀⢸⡠⡌⢟⣻⣡⠐⣸⣧⣧⢺⠀
⠀⠀⠁⠁⠀⢹⠁⠪⡂⣧⣸⠑⠢⣘⠅⡢⢐⠨⡘⠴⣑⡃⣷⡿⣿⣟⠉⡆⢨⡀
⠀⢰⠁⠀⠀⠘⠀⠀⠀⠙⣬⣑⠄⡀⢁⠪⢐⠅⣻⠍⣑⠠⡧⢀⣿⢤⣂⢥⣼⡇
⠀⠸⢀⠠⠀⡆⠀⠀⠀⠀⡏⣠⣑⢬⡐⠅⡢⢕⣽⠀⠀⠬⡯⡇⣿⢾⠀⠸⠟⠃
⠀⡤⡂⠇⡂⠃⠀⠀⠀⢠⠁⢈⠣⢉⠸⣇⠺⢐⣿⠀⠀⠀⠁⠧⣴⡾⠀⢰⠀⠀
⠀⡇⠢⣑⢨⠀⠀⠀⠀⢰⠀⢰⠀⠀⢈⠇⠃⠢⡙⠠⠀⠀⠀⣶⣿⢀⠀⢼⠀⠀
⢀⠀⠀⠀⢸⠀⠀⠀⠀⠸⠀⢸⠀⠀⢸⠈⠐⠠⠄⡭⢰⠠⠠⡟⣿⣽⢐⣸⠀⠀
⢸⠀⠑⠀⡀⠀⢀⠠⢔⡇⠀⠈⣀⡀⢸⠀⠀⠀⠀⠁⠚⠨⠐⢧⣏⣯⢻⢻⠀⠀
⠀⢄⠂⠄⡇⠀⢀⣈⣤⡇⠀⠀⠀⣿⣏⠀⠀⠀⠀⠀⠀⠉⢸⠹⠗⡿⡡⠘⠀⠀
⠈⠐⠬⡐⣷⠾⠛⠋⠁⠀⠀⠀⣅⣀⣠⠀⠀⠀⠀⡀⠀⠀⢸⠀⢹⣷⡅⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣟⣓⣺⠀⠀⠀⠀⠣⢀⠀⢸⠐⠈⢿⡇⣐⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⣿⡇⠀⠀⠀⠀⠈⢐⡤⢹⢠⢰⢾⣧⣏⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠄⠀⠀⠀⠀⠯⢁⣸⢽⣻⡇⠇⡆⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣤⣀⡀⠈⠀⠀⠁⠀⠂⢹⡜⡃⠀⡇⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠻⢿⣿⣷⣆⠀⠀⠀⠀⢸⣿⣇⠀⡇⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⢣⢀⠂⠀⠀⠘⡹⠧⢂⡃⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠂⠬⢁⣇⠥⠒⠉⠀⠀⠀
\033[0m""")

print("De repente, o silêncio é quebrado por um estalo ensurdecedor. Uma gigantesca figura emerge das sombras –")
print("um \033[37m\033[1mgolem de pedra\033[0m, rachado e incompleto, com lacunas em seu corpo onde pedras outrora encaixavam perfeitamente.\n")

print("O golem ergue a cabeça lentamente, e uma voz grave e ecoante preenche o salão:\n")

print('\033[33m"Viajante..."')
print('"Há séculos aguardo por alguém que compreenda a linguagem das formas."')
print('"Meu corpo foi selado por magia antiga, e parte de mim foi arrancada pelo tempo e pela batalha."\n')

print('"Só há uma maneira de avançar: você deve devolver as pedras ao lugar de onde pertencem."\n')

print('"Mas atenção... não basta força ou coragem. As pedras devem ser depostas na \033[1mordem exata\033[0m'
      ' \033[33me no \033[1mformato correto\033[0m."')
print('\033[33m"A estrutura... a simetria... a lógica... tudo deve ser respeitado."\033[33m\n')

print('*O golem estende um braço, revelando um vazio brilhante onde peças deveriam estar.*\n')
 
print('\033[33m"Permita que a magia revele a você o padrão... \033[1ma matriz\033[0m."\033[0m\n')

print("Luzes surgem no ar diante de você, formando grades brilhantes, números, espaços em branco...")
print("e agora, cabe a você preenchê-los corretamente.")

print("\n" + "-"*60 + "\n")

#Matriz Indentidade
print("Preencha os espaços vazios para que ela seja a matriz identidade 3x3.")

print("| _  0  0")
print("| 0  _  0")
print("| 0  0  _")

print("A) 0, 1, 0")
print("B) 1, 1, 1") #Correta
print("C) 1, 0, 1")
print("D) 0, 0, 0")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "B":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print("A matriz identidade precisa ter 1s na diagonal principal e 0s nas demais posições.")

MostrarVidas()
print("\n" + "-"*60 + "\n")

#Matriz Escalar

print("Complete para formar uma matriz escalar com valor 4 na diagonal principal.")

print("| _  0  0 |")
print("| 0  _  0 |")
print("| 0  0  _ |")

print("A) 1, 1, 1")
print("B) 4, 4, 4") #Correta
print("C) 1, 2, 3")
print("D) 3, 2, 1")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "B":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print("A matriz escalar é uma matriz diagonal com todos os elementos da diagonal principal iguais e diferentes de 1.")

MostrarVidas()
print("\n" + "-"*60 + "\n")

#Matriz Unidade 3x3
print("Complete os espaços para formar a matriz unidade 3x3:")

print("| 1  0  0 |")
print("| 0  _  0 |")
print("| 0  2  _ |")

print("A) 1, 1")
print("B) 0, 1") 
print("C) 1, 0")
print("D) Nenhuma das alternativas") #Correta

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "B":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print("O elemento fora da diagonal (na posição (3,2)) está 2 e deveria ser 0; nenhuma opção corrige isso.")

MostrarVidas()
print("\n" + "-"*60 + "\n")

print("\033[90mVocê encaixa a última pedra no espaço vazio do corpo do golem.\033[0m")
print("Um brilho dourado percorre as fendas antes rachadas, selando cada fragmento como se o tempo voltasse atrás.\n")

print("O \033[37m\033[1mgolem de pedra\033[0m, agora completo, ajoelha-se com um estrondo, e sua voz ressoa com gratidão e reverência:\n")

print('\033[33m"Você compreendeu as formas. Você leu as matrizes como quem lê um feitiço sagrado."\033[0m')
print('\033[33m"As estruturas retornaram. A lógica foi respeitada. Estou inteiro mais uma vez."\033[0m\n')

print('\033[36mO golem toca o chão com ambas as mãos, e um círculo mágico se forma sob seus pés.')
print("O ambiente começa a tremer levemente... não de ameaça, mas de magia sendo liberada.\033[0m\n")

print('\033[33m"Viajante... siga adiante. Que a sabedoria das formas o guie nas próximas provas."\033[0m')
print('\033[33m"Leve consigo a harmonia das linhas e colunas. Que elas sempre se alinhem ao seu favor."\033[0m\n')

print("\033[90mCom um último aceno respeitoso, o golem afunda lentamente no chão de pedra, deixando para trás um portão agora destrancado.\033[0m")

print("\n" + "-"*60 + "\n")

print("""\033[30m
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣀⣤⣤⣤⣤⣶⣶⣶⣶⣶⣶⣶⣦⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣴⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠿⠿⠿⠿⠿⣿⣿⣷⣶⣶⣤⣤⣄⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣾⣿⢿⡿⠛⢋⣩⣽⠿⠿⠛⠛⢛⣛⣉⣉⣙⣛⣓⣒⠒⠠⠀⢀⠀⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠁⠀⠀⠀⠀⠀⠀⢀⣀⣀⣀⣤⣤⣤⣤⣤⣤⣤⣀⣀⣀⠀⠀⠀⢀⣀⠻⢿⣿⣿⣿⣿⣿⣶⣦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⡿⣿⡿⣿⠟⠁⣠⠞⠋⢁⣠⣴⣶⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣒⡂⠒⠢⠤⣤⣀⣀⣀⣀⣀⠀⣀⠀⢀⣀⣠⣤⣴⠾⠟⠛⣛⣉⣉⣩⣭⣤⣭⠉⠉⠛⠻⢿⣿⣓⠲⠤⠀⡉⠑⠻⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⡿⢋⣼⣧⢤⠊⠀⡠⠞⠛⠋⠉⠁⢀⣀⣀⣀⣀⣀⠀⠀⠉⠙⠓⠾⢭⣝⣛⠶⣦⣄⣠⣭⠽⣛⣿⠿⣿⣛⣫⡽⢛⣭⢔⣠⠴⠾⠟⠿⠿⠶⣤⣬⣭⣝⣓⡦⢄⠂⢤⡉⠛⠶⣄⠀⠰⣄⠀⠹⣯⠽⣿⣿⣿⣮⣽⣿⣦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⡿⢁⣼⣿⣴⠞⠑⠁⠀⡀⠤⠒⢋⣩⣽⣿⣿⣿⣿⣹⣻⣿⣶⣦⣄⠐⠢⢤⣍⣙⠓⠮⣍⡓⠄⣐⡾⠿⢻⣿⣥⠞⣫⡶⢟⣡⣴⣶⣿⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣶⣄⣙⠳⣦⡀⠑⠄⠹⣷⣤⡛⠑⣄⢻⣿⣿⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⣿⣿⣿⣱⡟⣽⣿⡟⣜⠀⢀⣞⣤⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣄⡉⠙⠻⠿⢶⣾⣬⣅⣀⣤⣞⢋⣥⠞⠋⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣮⣿⣷⣄⠠⡘⣿⣷⠀⣘⣷⣿⣿⡿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⡿⣿⣿⣱⢃⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣖⣛⣿⠛⠾⣍⠉⢀⣔⣽⣣⣤⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⠈⢷⡀⢈⢿⣿⣻⢳⣽⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣿⣿⣿⣿⣿⡟⣸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣭⣿⣓⣶⣼⡏⣿⢏⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣿⣧⢢⡹⣿⣿⡆⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⣿⣿⣿⡟⣱⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⣹⡿⢷⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣇⠹⣿⣇⢸⡟⣿⣿⣿⡆⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⣿⣯⣴⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣿⣷⣿⣹⣿⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢳⣿⣿⣾⣿⣿⣿⣿⣷⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢀⣲⣿⣿⣿⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣽⣿⣶⣿⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢻⣟⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⢸⣿⣿⣿⣿⣿⣿⣿⣿⣷⡄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣰⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣇⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⣿⣿⢟⣯⣭⣝⣚⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣮⣵⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀⠀
⠀⠀⠀⠀⣴⣿⣿⣿⡿⠛⣡⡴⠛⣩⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠗⣻⠷⣿⠀⠤⠤⢍⡛⠙⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣸⣿⣿⣉⡉⢻⣿⣿⣿⣿⣿⣧⡀⠀⠀⠀
⠀⠀⠀⣾⣿⢫⡾⢁⣴⣟⣁⣀⣰⠷⠛⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⡿⠉⠁⠀⠀⠀⠀⠰⡀⣹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣯⠿⣿⡿⣟⡛⠿⣧⠻⣷⣮⡙⢿⣿⣇⠀⠀⠀
⠀⠀⣼⣿⣷⣫⣶⠟⣹⠟⢛⣿⡿⣾⣓⣶⣄⣈⣿⠿⣝⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠛⢿⢿⣿⢃⠀⠀⠀⠀⠀⠀⢀⣿⣿⣷⢸⠷⣽⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠛⠉⠀⠉⢁⣀⣈⣀⡀⠀⠙⠂⠈⢷⡘⢿⣷⡌⢿⣿⡄⠀⠀
⠀⢸⣿⣿⣿⡿⠁⣼⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣟⡿⣦⣝⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠏⠀⠀⠀⠀⢘⠊⠃⠁⠀⠀⠀⠀⠀⢸⣼⣟⠇⠀⠀⠀⠉⠻⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠩⢴⣶⡶⣶⣟⣿⣿⣿⣿⣿⣿⣷⣤⣄⠀⠀⠻⣄⠻⣿⠈⣿⣿⡆⠀
⠀⣿⣿⣿⣿⠂⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⣻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⣻⡏⠀⣀⣀⠀⠀⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡉⠀⠀⠀⠀⠀⠀⢿⡯⢿⣿⣿⣿⣿⣿⣿⣿⠿⠟⠋⢀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀⠘⣧⠙⣧⠸⣿⣷⠀
⠀⣿⡿⣿⠏⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⣉⠛⠿⣿⡿⢿⣿⡿⠿⣋⣩⣵⣶⡿⣇⡈⠿⣿⣿⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣧⣠⣾⣿⣿⡷⢀⡼⠳⢤⣼⣿⣋⣉⣉⣁⣤⣤⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⠀⠘⣧⠹⣇⣿⣿⠀
⠀⣿⡇⣿⢀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣬⣩⣭⣥⣤⣬⣭⣽⣿⣯⣤⣌⡙⠛⠛⣿⣿⣷⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⣹⣿⣿⣿⠟⠁⣀⣤⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⣿⣿⢿⣿⡿⢿⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⠀⠸⡇⢿⣼⣿⡀
⠠⢿⡇⡿⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⣼⠙⣹⠫⠿⣿⣻⢿⡿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣾⣿⣿⣿⣿⣏⠓⠦⣄⣀⣀⡤⣶⣤⣿⣿⣿⣿⣷⣿⣿⣿⣿⣿⣿⣿⡿⡟⣿⣿⠿⣿⣿⢿⡇⢻⡟⠈⣿⣙⣹⡇⣈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⣿⢸⣿⣿⡇
⠀⣾⣿⣷⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢻⣿⣿⣿⣿⣿⣷⢿⠤⣤⡏⠁⣿⠁⣾⠁⢫⢿⣿⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⣤⣶⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢿⣿⣿⠙⠃⠹⣷⠀⢿⡏⠀⣷⣠⣷⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⢸⣾⢹⣿⠃
⠀⢀⣿⣿⠀⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⣿⣿⣿⣿⣿⣧⣮⣜⡏⣰⣦⣿⣀⡇⠀⠃⡿⠋⠈⡼⣿⡿⢡⢳⢹⣿⣿⣿⣿⡿⠹⠉⠿⡏⣿⣿⣿⣿⣿⡿⡿⠃⠀⠈⠻⣿⣿⢿⠿⠋⠃⠈⠓⢹⡄⠀⠀⢻⠀⠸⡇⣠⣿⠿⣿⣿⣾⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⢸⡇⣼⣿⠀
⠀⠀⠻⣿⣧⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣧⣿⣿⣷⣤⣸⠁⠀⠀⠁⣿⠁⠀⠘⢸⣿⣿⠛⠹⠀⠀⠀⠀⠀⠈⠧⢻⣿⠛⠀⠃⠀⠀⠀⠀⠛⢻⡎⠀⠀⠀⠀⠀⠸⡇⠀⠀⢸⠇⣠⣿⣿⣿⣷⠻⣮⣉⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⢸⣇⣿⡟⠀
⠀⠀⠀⢻⣿⡆⠈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣼⣿⣿⣿⣿⣿⡿⣿⣿⣿⣷⣄⠀⢀⡟⠀⠀⠁⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⡇⠀⠀⢸⣿⣿⣿⣯⣱⣆⣣⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⡾⣸⣿⠇⠀
⠀⠀⠀⠈⠛⣿⡄⠀⠘⡟⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣏⣿⣿⠿⣿⢷⣤⣧⠀⠀⠀⠀⠸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣇⠀⠀⠀⠀⠀⠀⠀⠀⠈⡇⠀⠀⣀⣀⣀⣀⣇⣠⣴⠿⢻⢱⠀⡘⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢃⣾⠃⣿⡟⠀⠀
⠀⠀⠀⠀⠀⠀⠙⢦⣀⠸⡄⠟⣇⠙⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣰⠁⣘⡟⣿⣷⣶⣦⣤⣴⣧⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣿⣤⣴⣶⣶⣶⣾⣿⣿⣿⣿⣿⣿⠻⡟⣿⢛⠛⡏⢻⣤⣼⣾⣷⣿⣿⣿⣿⣿⣿⣿⣧⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠃⣰⠏⠈⣼⠇⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠉⠳⢽⣧⣽⣦⡹⣿⣌⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣿⣧⣣⣿⢹⣿⢋⣿⢻⢿⣿⠿⢹⠙⡏⣿⠛⡏⠟⡏⡍⡏⡏⢫⢹⠈⢹⠰⠸⠀⢹⣧⠃⣷⣼⣾⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⢿⣿⣿⣿⣿⠟⠁⣠⡟⠀⣴⠏⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⣷⡈⠉⠛⢶⣿⣿⣿⡿⣿⣿⣿⣿⣯⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣼⣿⣼⣾⣿⣸⣸⡆⣷⣸⡀⡇⡆⡇⣡⣧⣇⢸⣸⢸⢸⣆⣶⣷⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⣿⣿⣿⣿⣿⣿⠏⣠⣿⣿⣿⡿⡃⢀⣴⠟⣀⠜⠁⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠩⠻⣿⡌⠶⣄⠈⠛⢯⡿⣿⣿⣿⣿⣿⣿⣿⢿⣿⢿⣿⣿⡇⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⣿⣧⣿⣿⣿⣿⣿⡟⣠⣿⣿⡿⣻⣟⣰⣿⣯⡾⠃⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢌⣿⣶⣌⠳⣦⣀⠉⠊⠛⢿⡿⣿⣿⣿⣿⣿⣾⣿⣿⣿⣿⣾⣿⠋⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢿⠟⣿⠉⣿⣿⣿⣿⣿⡟⡇⢹⣸⣾⣿⣿⣿⣿⣿⣿⣿⢿⣿⣿⣿⣵⣿⣿⣿⣿⠟⠁⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⢻⢻⢿⣶⣽⣷⣦⣀⠑⢷⣌⠙⢿⣿⣿⣿⣿⣾⣿⣿⣿⣿⣶⣿⣿⣿⡟⡏⣿⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⡟⡿⠉⢋⠈⢀⢸⣦⣿⣿⡿⣿⡿⢀⣿⣿⣿⣿⣿⣿⣿⡿⣿⢿⣵⡿⣱⣿⣿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢧⠙⢻⣿⣿⣿⢷⣄⡙⢧⣄⠈⠻⣿⣿⣿⣿⣿⣿⡿⣿⣿⣿⣿⣇⡇⣯⡁⠈⣏⡇⢿⢸⠁⢹⠉⣿⡇⣿⡏⡟⡏⡏⡏⣷⠁⠀⡇⡄⢠⣸⣿⡿⢿⢣⣿⣷⣿⣿⣿⣿⣿⣿⣿⡿⠟⢁⠞⣡⣾⣿⣿⣿⣿⢯⣾⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣦⣀⠻⣿⣿⣟⣿⣦⠙⣦⡀⠈⢿⣽⠻⣿⣿⣿⣿⣿⣯⡹⣿⢻⣿⣿⣧⣿⣇⢸⠀⠀⠸⠀⢹⠃⢸⡇⣇⡇⡇⠁⣿⢸⣀⣷⣼⣿⣿⣿⡴⢟⣵⣿⣿⣿⣿⣿⡿⠋⠉⠁⣠⡴⠋⣴⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠈⠻⣄⠘⣿⣿⣿⣿⣷⡈⣷⠀⠀⢻⣇⢸⡻⢿⣿⣿⣿⣿⣿⣧⣽⣟⣿⣿⣿⣿⣿⣧⣴⣶⣾⣴⣦⣿⣿⣷⣿⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣟⣽⠋⠀⢠⣴⠛⠁⢀⣾⣿⣿⣿⣿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠌⡢⠈⢻⣻⣿⣞⣷⡘⣧⠀⠀⢿⣎⣧⠀⣿⠛⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠿⣿⠛⠛⠛⠉⡟⠛⡏⢉⣿⠃⢀⣼⠟⠋⠀⣠⡾⠟⣹⣿⣿⣿⣿⣿⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣧⡀⠙⢟⣿⣿⣧⠹⣇⠀⠈⢿⣿⣆⢻⡀⠀⢀⣷⠀⠀⠹⡇⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠁⢸⡇⠀⠀⡯⠀⠀⠀⣸⡇⣼⢡⣾⠃⠰⠋⠀⠀⣠⡾⠋⢀⣾⣿⣿⣿⡿⠟⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢝⢦⡀⠉⠻⣿⣇⢻⡆⠀⠈⢿⣿⣿⣇⣃⢸⣿⡇⠀⠀⣿⠀⠀⠀⠀⠀⠀⠀⢺⠀⠀⠀⠀⠀⠀⠀⢸⠁⠀⢀⡇⠀⠀⢠⡏⣴⣿⡾⢁⠄⠀⠀⣠⣾⡏⠀⣰⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢧⠹⣖⣆⠈⢻⣬⣿⡆⠀⠈⢿⣿⣿⣿⣾⣿⣷⠀⠀⣿⡄⠀⠀⠀⠀⠀⢠⣾⢇⠀⠀⠀⠀⠀⠀⣼⠀⠀⣸⣿⢀⢸⣿⣿⣿⡟⢀⡎⠀⣠⣾⣿⠏⢀⣾⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣺⣧⠈⠺⣧⠀⠙⢿⢿⡄⠀⠈⢿⣿⣿⣿⣿⣿⡆⠀⣿⣷⠀⠀⠀⠀⡆⣼⣿⡆⣦⡀⠀⠀⠀⢀⣿⡆⠀⣿⣿⣮⣿⣿⣿⠏⢠⡾⠀⢠⣿⡿⠃⣰⣿⡿⣻⡿⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢶⣿⣿⣇⠀⠘⡆⠀⠈⢫⣷⠀⠀⠈⢿⣿⣿⣿⣿⣷⣸⣿⣿⣞⡀⠀⡀⣧⣿⣿⣧⣻⣷⣷⣰⡁⢸⣿⣇⣾⣿⣿⣿⣿⣿⠃⢠⣿⠃⣠⣿⠟⠀⣰⡿⢋⣴⣟⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠻⠿⠿⡄⠀⠘⡄⠈⣦⢻⡇⠀⠀⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣾⣿⣿⣿⣿⣿⣿⣿⠇⢀⣾⠎⣴⡿⠃⠀⢀⣾⣶⣿⣿⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠄⠘⢄⠈⢷⣿⣆⠀⠀⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⣼⢏⣼⡟⠁⠀⣰⣿⣿⢿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠰⡀⠀⠣⡈⢳⡿⣷⣄⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⢁⡾⢃⣾⡟⠀⠀⣴⣿⡟⢡⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠣⠀⠀⠈⢄⠹⣏⠻⣷⣄⠀⠈⠻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠉⣰⡿⢡⣾⢿⠁⠀⣼⣿⠏⣰⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠡⡀⠀⠀⠱⡘⢧⡈⠿⣷⠀⠀⠀⠀⠉⠙⠻⠿⠿⠟⠛⠛⠛⠛⠛⠛⠛⠛⠋⠉⠁⠀⢀⡴⠏⢠⣿⣷⠃⠀⣼⣿⠏⡰⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣦⡀⠀⠈⢈⢳⡀⠙⠳⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣤⠶⠋⠀⢰⣿⡿⠃⠀⣸⣿⠏⡠⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⣿⣦⠀⠀⠀⠑⠄⠀⠈⠙⠻⠷⠶⠦⠤⠶⠶⠒⠛⠛⠛⠛⠋⠉⠉⠉⠁⠀⠀⣠⠶⠿⠋⠀⠀⣰⡟⠋⠠⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⣿⣷⡕⠀⠀⠀⠄⠁⠢⠤⣤⣤⣀⣀⣀⣤⣤⣤⣶⣶⣶⣶⣶⣶⠾⠶⢞⡿⠟⠁⠀⠀⠀⠀⢰⡿⢀⠔⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣿⣿⣦⠀⠀⠀⠀⢀⣀⢀⠙⣿⣿⣿⣯⣷⣾⣿⣿⣿⣿⠿⢋⡼⠞⠉⠀⠀⠀⠀⠀⠀⢠⡿⣵⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⣿⣿⣷⡄⠀⠀⠀⠀⠈⠉⠉⠛⠛⠛⠻⠿⠿⠟⠋⠀⠊⠁⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⣷⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠹⣿⣿⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⣿⣧⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⣿⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⣦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣴⣿⣿⡿⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⢿⣿⣶⣦⣤⣤⣀⣀⣀⣀⣀⣀⣀⣀⣤⣶⣿⣿⠿⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠿⢿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠟⠋⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀1

\033[0m""")

print("\033[35mVocê adentra o quarto andar da torre...\033[0m")
print("\nA temperatura cai drasticamente.")
print("Tudo ao seu redor é envolto por um silêncio perturbador.")
print("Espelhos quebrados revestem as paredes tortas da sala, refletindo imagens distorcidas de você mesmo.")
print("À sua frente, um espelho maior começa a se movimentar...")
print("Dele surge uma figura bizarra: um rosto sorridente, com olhos fundos e vazios, que te observa intensamente.")

print("\n\033[33m\"Bem-vindo ao Andar dos Espelhos e Ilusões...\" \033[0m")
print("\033[33m\"Aqui, tudo é reflexo... mas nem tudo é verdade.\" \033[0m")
print("\033[33m\"Veremos se você enxerga além da ilusão...\" \033[0m")

print("\n\033[36mQual é o nome da matriz que possui os mesmos valores acima e abaixo da diagonal principal, \ncomo se estivesse refletida em um espelho?\033[0m")

print("A) Matriz Antissimétrica")
print("B) Matriz Normal")
print("C) Matriz Simétrica") #correta
print("D) Matriz Transposta")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "C":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print("A matriz simétrica tem os mesmos elementos refletidos em relação à diagonal principal.")
print("Por exemplo, o elemento da linha 1, coluna 2 será igual ao da linha 2, coluna 1.")

MostrarVidas()
print("\n" + "-"*60 + "\n")

print("\n\033[36mQual o nome da matriz em que os números de um lado da diagonal principal são exatamente \nos opostos (com sinal trocado) dos que estão do outro lado, e todos os valores da diagonal são sempre zero?\033[0m")

print("A) Matriz Simétrica")
print("B) Matriz Antissimétrica") #Correta
print("C) Matriz Identidade")
print("D) Matriz Escalar")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "B":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print("A matriz antissimétrica é o \"espelho com sinal trocado\" de si mesma.")
print("Além disso, a diagonal principal sempre tem valores iguais a zero.")

MostrarVidas()
print("\n" + "-"*60 + "\n")

print("\n\033[36mQual é o nome da matriz que tem um comportamento especial: ela \"se dá bem\" com sua \ntransposta, ou seja, a ordem em que elas são multiplicadas não altera o resultado?\033[0m")


print("A) Matriz Inversa")
print("B) Matriz Normal") #Correta
print("C) Matriz Simétrica")
print("D) Matriz Nula")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "B":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print("A matriz normal pode ser multiplicada por sua transposta em qualquer ordem, e o resultado será o mesmo.")
print("Essa propriedade é valiosa em álgebra linear, principalmente ao lidar com matrizes complexas.")

MostrarVidas()
print("\n" + "-"*60 + "\n")

print("\n\033[32mO sorriso da criatura no espelho se apaga lentamente.\033[0m")
print("As paredes começam a se reconstruir, e os espelhos rachados se desfazem em poeira.")
print("\033[32m\"Você enxergou a verdade por trás da ilusão... pode prosseguir.\" \033[0m")
print("Uma nova porta surge, feita de vidro puro, e se abre revelando o último andar da torre.")

print("\n" + "-"*60 + "\n")

print("""\033[31m
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⠄⠀⠀⠀⢠⡾⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣿⠋⠀⠀⠀⢠⡟⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⢶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡟⢹⡄⠀⠀⠀⢸⢣⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣾⡿⠀⢻⡻⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣷⡜⢿⣇⠀⠀⡏⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡿⢸⡇⠀⠈⣷⡹⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⣷⡀⠉⠓⢶⡇⢠⣧⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⣤⣴⣶⣶⣤⣄⣀⠀⠀⠀⠀⢸⡇⢸⣇⠀⠀⠸⡇⠙⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣿⣷⣄⢸⡇⠈⣿⡟⠳⢦⣄⡀⠀⠀⠀⠀⠉⠻⢯⡉⠙⠶⣄⠉⠳⣤⠀⠀⠸⣇⠀⢻⡀⠀⠀⢱⠀⠸⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⣿⡇⠀⢯⢷⠀⠀⠀⠉⠛⠶⣦⣄⡀⠀⠀⢳⡀⠀⠀⠳⡄⠀⠳⡄⠀⠻⣆⠀⠻⣆⠀⢸⡆⠀⠘⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⡇⠀⢸⡌⣧⡀⠒⢦⣀⠀⠀⠀⠙⠻⢦⣀⢷⡀⠀⠀⢹⡄⠀⠹⣦⡠⢿⣿⡷⣮⣻⣾⡇⠀⠀⢻⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠘⣷⠙⣿⣶⣄⡉⠳⣄⡀⠀⠀⠀⠈⠻⢷⣄⠀⠀⣿⠀⠀⠙⣶⣏⣡⣶⠿⠿⠏⢻⣄⠀⠀⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡤⠶⢿⠀⠀⠸⣆⠘⢷⡙⠿⣦⡈⠳⣦⣀⠀⠀⠀⠀⠙⢧⣀⣿⠆⠀⢸⠟⢻⣿⠻⣆⠀⠀⠀⠙⢧⠀⢸⡄⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠛⠛⠛⢳⣾⡆⠀⠀⠻⡄⠈⠳⣄⠙⢿⣦⡈⠻⣧⡄⠀⠀⠀⠀⠙⢿⡆⠀⠃⠀⠉⣿⣆⢹⡄⠀⠀⠀⠈⣧⣸⡇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣤⣴⣞⣉⣷⠀⠀⠀⠹⣄⠀⠙⢧⡀⠙⢷⣄⠘⢿⣤⡀⠀⠀⠀⠀⠻⣦⣄⠀⢸⠋⠙⣦⣿⡀⠀⠀⠀⠹⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣿⣿⣿⡛⠛⠛⠻⢿⣧⡀⠀⠀⠙⢧⡀⠈⠻⣦⢤⣹⣦⠀⢻⣿⠀⠀⠀⠀⣀⣹⣏⣴⣇⠀⠀⠈⣿⡇⠀⠀⠀⠀⢿⡇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠈⢹⣷⠀⠀⠈⢷⠳⡀⠀⠀⠈⠻⣄⠀⠉⢷⣭⡙⣧⠀⣹⣷⣶⢖⣫⣭⣽⣿⣅⠀⠀⣰⠟⠙⡿⣦⣤⣤⣄⣸⣷⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠞⠁⠀⠀⠀⠘⣧⠙⢦⣀⡀⠀⠙⢦⡀⠀⠙⢿⣿⣿⣏⣽⣿⣿⠟⠛⢋⣻⣿⣷⣶⡋⠀⠀⣠⠾⢿⣗⠿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣶⣾⡿⠿⠶⠶⢶⣶⣶⣶⣿⣧⡀⠻⣿⣶⡀⠈⢳⣄⠠⣄⠀⠙⠿⣿⡟⠁⠀⡴⠋⠉⠉⠙⣧⡉⠀⠊⠀⠀⠀⢙⣷⣌⣿⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⡿⠿⢦⡀⠀⠀⠀⠀⠀⠀⠈⠉⠙⢿⣿⣦⡀⠻⣿⣶⣤⠹⣦⠈⢷⡀⢠⡟⢿⣄⠀⠀⠀⡴⠒⠂⠉⠻⢦⡀⠀⢀⠞⠉⠙⢿⣿⡄⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠞⠉⠀⠀⠀⢠⡟⠀⣀⣀⣀⣀⣀⣀⣠⡶⠛⠛⣿⣿⣷⡀⠉⠻⣿⣌⣧⠀⣿⡟⠀⠀⠙⢷⣄⣸⠁⠀⠀⠀⠠⠤⢽⣏⠛⠀⠀⣀⣼⣿⣇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⣾⣿⣿⠿⠿⠛⠻⢿⣿⡿⠋⠀⠀⠈⠉⢿⣿⣿⣄⠀⠹⣿⣿⣿⣿⠁⠀⠀⠀⠀⠙⣿⣦⡀⣸⠀⠀⠀⠀⡬⢷⣤⣴⠁⠀⠻⣿⣷⣄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢠⣾⡿⠟⠉⠀⠀⠀⠀⠀⠀⣠⠏⠀⠀⢀⣀⣠⠾⣿⣿⣿⣿⣄⠀⠉⠉⢻⣿⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣷⣄⣰⡄⠀⠀⠀⠹⠀⠀⠀⠛⢿⣿⡆⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢀⣴⣿⠥⢤⡀⠀⠀⠀⠀⣀⣠⡾⠃⠀⠀⠈⠉⠁⠀⠀⠀⠈⠻⣿⣿⣧⣀⣀⣘⣿⡄⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣿⣿⣇⠀⠀⠀⠀⠰⡄⠀⡀⠀⢸⣷⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣼⠟⠁⠀⢀⣇⣀⣴⣶⣿⣿⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⡿⠿⢿⣿⡿⠉⠻⣦⡀⠀⠀⠀⠀⠀⠻⣇⠉⠛⢿⣿⣆⠀⠀⠀⠀⣳⣠⡇⣰⣼⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠈⠁⠀⣠⣴⠿⠛⠉⠁⠀⣰⠟⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⣤⣤⣶⣶⣾⣿⡟⢿⠃⠀⠀⠙⢿⣦⡀⠀⠀⠀⠀⠙⢷⣤⣤⣿⣿⢿⡶⠤⠶⠛⣿⠛⠛⡿⠃⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣠⡿⠋⠁⠀⠀⠀⠀⣰⠇⠀⠀⠀⠀⠀⢀⡤⠖⠛⣫⣴⣾⣿⠛⠋⠀⠸⣧⣸⠀⠀⠀⠀⠀⠙⢷⡀⠀⠀⠀⠀⠀⠉⠻⣿⣿⠀⢷⡀⠀⠀⢻⡆⠘⡇⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣼⡟⠀⠀⠀⠀⠀⣠⣾⠋⠀⠀⠀⠀⣠⠾⠋⢀⣤⣾⣿⠛⠉⠻⣆⠀⠀⠀⠙⢿⡄⠀⠀⠀⠀⠀⠈⠃⠀⠀⠀⠀⠀⠀⠀⠘⣿⣧⠘⠇⠀⠀⠘⡇⠀⡇⠀⠀⠀⠀⠀
⠀⠀⠀⣴⡏⣠⡀⠀⣠⣴⣾⣿⠇⠀⠀⠀⠀⠞⠋⠀⣴⣿⣿⣿⠁⠀⠀⠀⠙⢧⡀⠀⠀⠈⢿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣿⣧⡀⠀⠀⠐⢷⡀⣷⠀⠀⠀⠀⠀
⠀⠀⢠⣿⠟⠉⣡⣾⡿⠋⠁⡟⠀⠀⠀⠀⠀⠀⢀⣾⣿⠟⠁⢿⡆⠀⠀⠀⠀⢀⡟⠻⣍⠉⠉⠻⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣬⡇⠀⠀⠀⠈⠳⢻⡆⠀⠀⠀⠀
⠀⠀⠸⠁⢀⣾⡟⠋⠀⠀⣼⠀⠀⠀⠀⠀⠀⣠⣿⣿⠁⠀⠀⠀⠙⣦⡀⠀⠀⢸⡀⠀⢈⡷⢦⣤⣬⡿⢶⣄⡀⠀⠀⢰⣤⡀⠀⠀⠀⠀⠀⠀⠈⠁⠀⠀⠀⠀⠀⠈⢷⠀⠀⠀⠀
⠀⠀⠀⢀⣾⠏⠀⠀⠀⣰⠇⠀⠀⠀⠀⠀⣴⣿⣿⣹⣧⠀⠀⠀⠀⠀⠉⠉⠉⠉⠻⣏⠁⠀⣠⡟⠁⠀⠀⠈⠙⠶⣄⠘⠿⢿⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣧⠀⠀⠀
⠀⠀⠀⣿⠃⠀⠀⢀⣼⡟⠀⠀⠀⠀⠀⢰⣿⡿⠁⠀⠘⢧⡀⠀⠀⠀⠘⢷⣀⣀⣤⠾⢿⣿⠟⠀⠀⠀⠀⠀⠀⠀⠈⠹⣦⡀⠉⠳⣦⡀⠀⠀⠀⠀⠀⢴⡏⠉⠙⠶⠄⠘⡗⠶⡄
⠀⠀⢸⣇⡴⢶⣠⣾⣿⡇⠀⠀⠀⠀⢰⣿⣿⠃⠀⠀⠀⠀⠉⠛⢶⠶⠶⠞⢷⠀⠀⣰⣿⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⣄⠀⠀⠙⢳⣄⠀⠀⠀⠈⣿⣄⠀⠀⠀⠀⠀⠀⣿
⠀⠀⣼⠟⢀⣾⡿⠋⣸⡇⠀⠀⠀⠀⣼⣿⠹⣇⠀⠀⠀⠀⠀⠀⠈⣆⠀⣀⣨⠟⠋⣽⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢦⣀⠠⡀⠙⣧⡀⠀⢰⣿⣿⣆⠀⠀⠀⠀⠀⢻
⠀⢀⡏⢀⣾⡟⠀⠀⣿⠃⠀⠀⠀⢸⣿⡿⠶⠛⠷⣤⣀⣀⣀⣀⣠⢿⡟⠉⠁⠀⣼⡿⣹⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠷⣽⡄⠸⣇⠀⠘⠞⢿⣿⠤⠶⠂⡔⢠⠟
⠀⠀⠀⣾⡟⠀⠀⢰⡿⠀⠀⠀⠀⣿⡟⠀⠀⠀⠀⠀⠉⢹⡏⠁⠀⠈⢷⡤⠤⢴⣿⡇⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣿⠀⠻⣄⡀⠀⠶⠏⠀⠀⠀⡇⣸⠀
⠀⠀⢸⣿⠁⠀⠀⢸⡇⠀⠀⠀⢰⣿⠻⣄⠀⠀⠀⠀⠀⠈⢷⣀⣤⠔⠋⠀⠀⢰⣿⠃⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣷⣄⠈⠛⠲⣤⡀⠀⣀⡼⣿⠏⠀
⠀⠀⣼⡇⠀⠀⠀⢸⡇⠀⠀⠀⣼⣿⠴⠚⠓⢤⣄⣀⣀⣤⠴⣯⡀⠀⠀⠀⠀⣼⣿⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠓⠦⣤⠬⢿⣦⣅⡿⠋⠀⠀
⠀⠀⣿⣴⠞⠛⢳⣼⡇⠀⠀⢠⣿⠏⠀⠀⠀⠀⠈⢹⡍⠀⠀⠈⢳⣤⣤⣴⠞⢻⡏⠀⠸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠛⠉⠀⠀⠀⠀
⠀⢐⡿⠁⠀⠀⣾⣿⡇⠀⠀⣸⣿⡀⠀⠀⠀⠀⠀⠀⠙⣆⣀⡤⠞⠁⠀⠀⠙⢿⡇⠀⠀⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠈⡇⠀⠀⣼⣿⢻⣇⠀⠀⣿⣿⠓⢤⣀⠀⠀⠀⢀⣤⠿⣯⠀⠀⠀⠀⠀⢀⣾⡇⠀⠀⢹⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠁⠀⢸⣿⠃⢘⣿⠀⠀⣿⣿⠶⠋⠉⠛⠛⣿⠉⠁⠀⠙⢷⣤⣀⣠⣴⠊⣻⡇⠀⠀⠸⣷⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣿⡟⠀⠈⣿⠀⢸⣿⡟⠀⠀⠀⠀⠀⠘⠦⣀⢀⣠⠟⠁⠀⠀⠈⠻⣿⡇⠀⠀⠀⢹⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢰⣿⢡⠞⢧⣿⠀⢸⣿⣧⡀⠀⠀⠀⠀⠀⠀⣰⣏⠀⠀⠀⠀⠀⠀⠀⢸⣷⠀⠀⠀⠀⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣿⠇⠀⣸⣿⠀⣾⣿⣍⣳⠦⢤⣀⡤⠴⠞⠁⠸⢧⡀⠀⠀⠀⠀⣠⣾⣿⡀⠀⠀⠀⠘⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⡿⠀⢠⣿⣿⠀⣿⡿⠉⠁⠀⠀⠹⣇⠀⠀⠀⠀⠀⣿⠷⠶⠶⠟⠻⣅⣿⡇⠀⠀⠀⠀⠈⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⠃⣿⠀⣿⣇⠀⠀⠀⠀⠀⠈⠳⢤⣀⡴⠞⠁⠀⠀⠀⠀⠀⠀⣿⣇⠀⠀⠀⠀⠀⠘⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡿⢰⡟⢠⣿⣿⡄⠀⠀⠀⠀⠀⣀⣴⢿⡅⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⡀⠀⠀⠀⠀⠀⠈⠻⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢸⡇⣸⡇⢸⣿⣿⡿⠓⠦⢤⣶⡛⠋⠁⠀⠙⠲⣤⣄⣀⣀⣀⣀⣴⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠙⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⢻⡇⢸⣿⠁⠀⠀⠀⠀⠈⢷⠀⠀⠀⠀⢀⣼⠟⠉⠉⠋⠉⠀⠉⠹⣿⡇⠀⠀⠀⠀⠀⠀⠀⠈⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢁⣿⠇⢸⣿⠀⠀⠀⠀⠀⠀⠈⠳⢤⣤⡴⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣄⠀⠀⠀⠀⠀⠀⠀⠈⠻⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣸⡏⠀⣸⣿⡀⠀⠀⠀⠀⠀⠀⣠⣼⣿⣧⡀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡟⢹⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠻⣶⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⠃⠀⣿⣿⣷⣶⣶⣶⣶⣶⡿⠋⠀⠉⠈⠙⢦⣄⣀⣀⣀⣠⣤⠶⠚⠓⠛⠛⣿⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠛⠷⣶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢰⡟⠀⢰⣿⣿⠿⢛⡏⠉⢻⡇⠀⠀⠀⠀⠀⠀⢀⡽⠋⠉⠉⠉⠀⠀⠀⠀⠀⠀⠘⣿⣧⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⠷⣤⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣿⠃⠀⣸⣿⠉⠓⠊⠀⠀⠀⢳⡄⠀⠀⠀⠀⣠⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⡄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢀⣼⡿⠀⢠⣿⣿⠀⠀⠀⠀⠀⠀⠀⠙⢦⣀⣠⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⠟⠈⠻⣿⣷⣄⡀⠀⠀⠀⠀⠀⣀⣠⣤⠶⠶⠶⠛⠛⠛⠲⠿⠀⠀⠀⠀⠀⠀
⠀⢀⣴⣿⡇⠀⠀⣸⣿⣿⣄⠀⠀⠀⠀⠀⠀⠀⣠⡿⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣰⠿⠦⠤⠴⠾⠋⠁⠉⠙⠛⠛⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣠⠟⠁⣿⣀⣀⣾⡿⠿⠛⠿⢷⣶⣤⣠⣤⠴⠞⠋⠀⠀⠙⢦⣄⣀⠀⠀⠀⠀⠀⣀⣠⠶⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠈⠁⠀⠀⠀⠀⠀⠀⠀⠉⢻⡀⠀⠀⠀⠀⠀⠀⠀⠀⢉⡟⠛⠛⠛⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣆⠀⠀⠀⠀⠀⢀⡴⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠻⢦⣥⠤⠞⠋⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀

\033[0m""")

print("\033[91mO calor se torna insuportável conforme você adentra o último andar da torre.\033[0m")
print("\033[90mChamas rastejam pelas paredes de pedra, dançando como serpentes famintas, iluminando a sala com uma luz avermelhada.\033[0m")
print("O ar é espesso, quase sólido, impregnado de magia antiga e poder bruto.\n")

print("No centro da sala, em meio a um círculo de fogo, repousa uma criatura colossal —")
print("um \033[91m\033[1mdragão de escamas rubras e olhos que parecem conter galáxias girando lentamente.\033[0m\n")

print("\033[31mEle ergue a cabeça com lentidão e te observa em silêncio por alguns segundos que parecem uma eternidade.\033[0m\n")

print('\033[33m"Então você chegou até aqui..."')
print('"Subiu cada andar, decifrou cada forma, restaurou o que estava quebrado..."')
print('"Mas saber manipular números não é o bastante. O verdadeiro poder está em aplicar o conhecimento no mundo real."\n')

print('\033[33m"Eu sou o último guardião do tesouro de Merlin..."')
print('"E minhas perguntas não serão sobre fórmulas ou definições..."')
print('"Serão sobre escolhas. Sobre lógica viva. Sobre decisões reais."\n')

print('\033[33m"Agora, viajante... mostre que você não apenas aprendeu, mas entendeu."\033[0m')
print("\033[91m🔥 O Desafio Final Começa Agora 🔥\033[0m")
print("\n" + "-"*60 + "\n")

print("Um engenheiro precisa armazenar as alturas de um prédio em construção em diferentes\n andares. Ele quer representar esses valores como um vetor vertical. Qual tipo de matriz deve ser utilizada?")

print("A) Matriz Linha")
print("B) Matriz Coluna") #Correta
print("C) Matriz Diagonal")
print("D) Matriz Identidade")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "B":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print("Para representar valores verticais como alturas de andares, a estrutura adequada\n é a matriz coluna (alternativa b), que organiza os dados em uma única coluna com múltiplas linhas.")

MostrarVidas()
print("\n" + "-"*60 + "\n")

print("Uma cientista de dados está trabalhando com um conjunto de temperaturas médias mensais\n que devem ser exibidas em sequência horizontal. Qual estrutura matricial resolve esse problema?")

print("A) Matriz Coluna")
print("B) Matriz Diagonal")
print("C) Matriz Linha") #Correta
print("D) Matriz Triangular")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "C":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print("Temperaturas em sequência horizontal exigem uma matriz linha (alternativa c), que armazena todos os valores em uma única linha com múltiplas colunas.")

MostrarVidas()
print("\n" + "-"*60 + "\n")

print("Em um algoritmo de otimização, é necessário trabalhar com uma matriz onde apenas\n os elementos da diagonal principal são relevantes para os cálculos. Qual tipo atende esse requisito?")

print("A) Matriz Triangular Superior")
print("B) Matriz Identidade")
print("C) Matriz Diagonal") #Correta
print("D) Matriz Nula")

resposta = input("Resposta: ")
while resposta not in OpcoesValidas or resposta == "":
    print("Opção inválida. Por favor, escolha A, B, C ou D.\n")
    resposta = input("Resposta: ")

if resposta.upper() == "C":
    Pontos += 50
    print("\n\033[32m Resposta correta! \033[0m \n")
else:
    print("\n\033[31m Resposta incorreta. \033[0m\n")
    Vidas -= 1

print("Embora a matriz identidade (b) seja um caso especial, a solução geral para este \ncenário é a matriz diagonal (alternativa c), que permite valores arbitrários na diagonal principal.")

MostrarVidas()
print("\n" + "-"*60 + "\n")

print("O chão estremece com o último rugido do dragão.")
print("Com um brilho cegante e uma explosão de luz dourada, a criatura ancestral se desfaz no ar, como poeira estelar sendo levada pelo vento.\n")

print("O silêncio toma conta da torre.")
print("Então... lentamente... as paredes começam a brilhar, revelando inscrições antigas em uma língua esquecida.")
print("À frente, onde antes o dragão guardava sua fúria, \033[36mo chão se abre\033[0m, revelando uma escadaria que desce suavemente.\n")

print("Você desce com passos cautelosos...")
print("Ali, no centro de uma sala oculta, repousa um \033[33mbaú majestoso\033[0m de ouro e madeira negra, envolto por runas que ainda cintilam com a energia da batalha vencida.\n")

print("Com mãos trêmulas, você o abre.")
print("Lá dentro, há apenas um único item: um \033[33mpergaminho dourado\033[0m.\n")

print("Você o desenrola, ansioso... mas ele está vazio.")
print("...Ou assim parece.\n")

print("À medida que a luz da sala toca o pergaminho, \033[36mseu próprio reflexo\033[0m surge nas folhas douradas.")
print("Confuso, você observa melhor.")
print("Então, \033[32ma verdade se revela\033[0m:\n")

print("O verdadeiro tesouro \033[31mnão era ouro, nem armas mágicas, nem poder terreno\033[0m.")
print("O tesouro sempre foi \033[32mvocê mesmo\033[0m –")
print("Cada resposta certa, cada obstáculo vencido, cada enigma resolvido...\n")

print("\033[36mA sabedoria que você conquistou em cada andar foi o prêmio real.\033[0m\n")

print("📜✨ Você fecha o pergaminho com um sorriso.")
print("Com o coração leve e a mente afiada, você deixa a torre.\n")

print("Agora, não como um simples aventureiro…")
print("Mas como um verdadeiro \033[1;33mguardião do conhecimento\033[0m.\n")

print("\033[32mFim. 🏆\033[0m\n")