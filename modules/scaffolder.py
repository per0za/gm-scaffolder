import json
import shutil
import re
from pathlib import Path

from modules.logger import logger

class GMProjectManager:
    def __init__(self, caminho_projeto):
        self.caminho = Path(caminho_projeto)
        self.arquivo_yyp = self._encontrar_yyp()
        self.dados = {}
        self.backup_criado = False
        
        self.pastas_obrigatorias = [
            "Sprites", "Tile Sets", "Sounds", "Paths", 
            "Scripts", "Shaders", "Fonts", "Timelines", 
            "Objects", "Rooms", "Sequences", "Notes"
        ]

        try:
            self.carregar_projeto()
        except Exception as e:
            logger.warning(f"Erro ao inicializar projeto: {e}")

    def _encontrar_yyp(self):
        arquivos = list(self.caminho.glob("*.yyp"))
        if not arquivos:
            logger.warning("Nenhuma pasta .yyp foi encontrada...")
            raise FileNotFoundError("Nenhum ficheiro .yyp encontrado.")
        return arquivos[0]

    def carregar_projeto(self):
        if not self.backup_criado:
            shutil.copy(self.arquivo_yyp, self.arquivo_yyp.with_suffix('.yyp.bak'))
            self.backup_criado = True

        with open(self.arquivo_yyp, 'r', encoding='utf-8-sig') as f:
            conteudo = f.read()
            conteudo_limpo = re.sub(r',\s*([\]}])', r'\1', conteudo)
            self.dados = json.loads(conteudo_limpo)
        logger.info(f"Projeto '{self.arquivo_yyp.name}' carregado na memória.")

    def criar_estrutura_pastas(self):
        if self.dados is None:
            self.carregar_projeto()

        caminho_folders = self.caminho / "folders"
        caminho_folders.mkdir(exist_ok=True)

        pastas_atuais = self.dados.get("Folders", [])
        nomes_existentes = {p.get('name', p.get('%Name')) for p in pastas_atuais}

        for nome in self.pastas_obrigatorias:
            if nome not in nomes_existentes:
                versao_recurso = self.dados.get("resourceVersion", "2.0")
                
                caminho_relativo = f"folders/{nome}.yy"
                entrada_pasta = {
                    "$GMFolder": "",
                    "%Name": nome,
                    "folderPath": caminho_relativo,
                    "name": nome,
                    "resourceType": "GMFolder",
                    "resourceVersion": versao_recurso
                }
                
                pastas_atuais.append(entrada_pasta)
                
                arquivo_yy = self.caminho / caminho_relativo
                with open(arquivo_yy, 'w', encoding='utf-8') as f:
                    json.dump(entrada_pasta, f, indent=2)
                logger.info(f"Estrutura para '{nome}' preparada.")

        self.dados["Folders"] = pastas_atuais

    def guardar_alteracoes(self):
        if self.dados is None:
            return

        with open(self.arquivo_yyp, 'w', encoding='utf-8-sig') as f:
            json.dump(self.dados, f, indent=2, ensure_ascii=False)
        logger.info("Todas as alterações foram gravadas com sucesso.")

def criar_pastas_gm(caminho_projeto):
    try:
        gestor = GMProjectManager(caminho_projeto)
        gestor.carregar_projeto()
        gestor.criar_estrutura_pastas()
        gestor.guardar_alteracoes()
    except Exception as e:
        logger.warning(f"Erro no Scaffolding: {e}")