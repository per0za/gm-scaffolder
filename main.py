import os

from modules.scaffolder import criar_pastas_gm
from modules.moodboard_gen import gerar_moodboard

def limpar_consola():
    print("\033c", end="")

def obter_caminho():
    caminho = input("\n> Arraste a pasta do projeto GameMaker aqui (ou cole o caminho): ")
    return caminho.strip('"').strip("'")

def main():
    while True:
        limpar_consola()
        print("="*45)
        print("      GAMEMAKER TOOLBOX - PYTHON v1.0")
        print("="*45)
        print(" [1] Estruturar Pastas (Scaffolding)")
        print(" [2] Gerar Moodboard de Referências")
        print(" [3] Executar Ambos (Fluxo Completo)")
        print(" [0] Sair")
        print("-"*45)
        
        opcao = input("Escolha uma opção: ")

        if opcao == '0':
            break
            
        if opcao in ['1', '2', '3']:
            caminho = obter_caminho()
            
            if not os.path.exists(caminho):
                print("[!] Caminho inválido!")
                input("\nPressione Enter para continuar...")
                continue

            if opcao in ['1', '3']:
                criar_pastas_gm(caminho)
            
            if opcao in ['2', '3']:
                print("\nDica: Separe os temas por vírgula (ex: cyberpunk city, neon UI)")
                termos = input("> O que queres pesquisar? ")
                gerar_moodboard(caminho, termos)
                
            input("\nProcesso concluído. Pressione Enter para voltar ao menu...")
        else:
            print("[!] Opção inválida.")
            input("\nPressione Enter...")

if __name__ == "__main__":
    main()