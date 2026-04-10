import json
import shutil
import re
import sys
from pathlib import Path

from logger import logger

PASTAS_PADRAO = [
    "Sprites", "Tile Sets", "Sounds", "Paths", 
    "Scripts", "Shaders", "Fonts", "Timelines", 
    "Objects", "Rooms", "Sequences", "Notes"
]

def criar_pastas_gm(caminho_projeto_gm):
    caminho = Path(caminho_projeto_gm)
    arquivos_yyp = list(caminho.glob("*.yyp"))
    
    if not arquivos_yyp:
        logger.warning("Erro: Arquivo .yyp não encontrado.")
        return
    
    arquivo_yyp = arquivos_yyp[0]
    caminho_folders = caminho / "folders"
    
    shutil.copy(arquivo_yyp, arquivo_yyp.with_suffix('.yyp.bak'))
    
    caminho_folders.mkdir(exist_ok=True)

    with open(arquivo_yyp, 'r', encoding='utf-8-sig') as f:
        conteudo = f.read()

        conteudo_limpo = re.sub(r',\s*([\]}])', r'\1', conteudo)
        dados = json.loads(conteudo_limpo)

    pastas_no_json = dados.get("Folders", [])
    nomes_existentes = {p.get('name', p.get('%Name')) for p in pastas_no_json}

    for nome in PASTAS_PADRAO:
        if nome not in nomes_existentes:
            caminho_relativo_yy = f"folders/{nome}.yy"
            
            dados_pasta = {
                "$GMFolder": "",
                "%Name": nome,
                "folderPath": caminho_relativo_yy,
                "name": nome,
                "resourceType": "GMFolder",
                "resourceVersion": "2.0"
            }

            pastas_no_json.append(dados_pasta)

            arquivo_pasta_fisico = caminho / caminho_relativo_yy
            with open(arquivo_pasta_fisico, 'w', encoding='utf-8') as f_pasta:
                json.dump(dados_pasta, f_pasta, indent=2)
            
            print(f"✔ Pasta '{nome}' criada com sucesso.")

    dados["Folders"] = pastas_no_json

    with open(arquivo_yyp, 'w', encoding='utf-8-sig') as f_final:
        json.dump(dados, f_final, indent=2, ensure_ascii=False)

    logger.info(f"\nProjeto '{arquivo_yyp.name}' organizado! Feche e abra o GameMaker para ver as mudanças.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        caminho_informado = sys.argv[1]
    else:
        logger.info("=== GameMaker Scaffolder ===")
        caminho_informado = input("Arraste a pasta do seu projeto aqui (ou cole o caminho): ")
    
    caminho_limpo = caminho_informado.strip('"').strip("'")
    
    criar_pastas_gm(caminho_limpo)