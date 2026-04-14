import os

from modules.scaffolder import criar_pastas_gm
from modules.moodboard_gen import gerar_moodboard
from modules.ai_concept_gen import gerar_conceito_ia


def limpar_consola():
    print("\033c", end="")

def obter_caminho():
    caminho = input("\n> Arraste a pasta do projeto GameMaker aqui (ou cole o caminho): ")
    return caminho.strip('"').strip("'")

def main():
    while True:
        limpar_consola()
        print("="*45)
        print("      GAMEMAKER TOOLBOX - PYTHON v1.2")
        print("="*45)
        print(" [1] Estruturar Pastas (Scaffolding)")
        print(" [2] Gerar Moodboard (Scraping)")
        print(" [3] Executar Ambos (1 e 2)")
        print(" [4] Gerar Core Concept (Pollinations AI)") 
        print(" [0] Sair")
        print("-"*45)
        
        opcao = input("Escolha uma opção: ")

        if opcao == '0':
            break
            
        if opcao in ['1', '2', '3', '4']:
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

            if opcao == '4':
                print("\n[Módulo de IA Concept Ativado]")
                print("Dica: Use camadas (Estilo, Sujeito, Iluminação). Em inglês funciona melhor!")
                prompt = input("> Prompt detalhado do conceito core: ")
                
                gerar_conceito_ia(caminho, prompt)
                
            input("\nProcesso concluído. Pressione Enter para voltar ao menu...")
        else:
            print("Opção inválida!")
            input("\nPressione Enter...")

if __name__ == "__main__":
    main()