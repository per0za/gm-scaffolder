import requests
import urllib.parse
from pathlib import Path

from modules.logger import logger

class GeradorConceitoIA:
    def __init__(self, caminho_projeto):
        self.caminho = Path(caminho_projeto)
        self.pasta_ref = self.caminho / "_Referencias_Visuais"
        self.pasta_ref.mkdir(exist_ok=True)

    def gerar_imagem(self, prompt_usuario):
        logger.info(f"A iniciar geração de IA para o conceito: '{prompt_usuario}'")
        logger.info("Isto pode demorar alguns segundos...")
        
        termos_composicao = "entirely in frame, perfectly centered, wide establishing shot, no cropping"
        termos_estilo = "2d pixel art, crisp pixels, masterpiece, game concept art"
        
        prompt_otimizado = f"{prompt_usuario}, {termos_composicao}, {termos_estilo}"
        prompt_url = urllib.parse.quote(prompt_otimizado)
        
        url_api = f"https://image.pollinations.ai/prompt/{prompt_url}?width=1280&height=1280&nologo=true"

        try:
            resposta = requests.get(url_api)
            
            if resposta.status_code == 200:
                nome_seguro = "".join(c if c.isalnum() else "_" for c in prompt_usuario)[:20]
                nome_arquivo = f"ConceptIA_{nome_seguro}.jpg"
                caminho_final = self.pasta_ref / nome_arquivo

                with open(caminho_final, 'wb') as f:
                    f.write(resposta.content)
                    
                logger.info(f"✔ Conceito gerado com sucesso: {caminho_final}")
            else:
                logger.error(f"A API retornou um erro: {resposta.status_code}")
                
        except Exception as e:
            logger.error(f"Falha ao comunicar com a IA: {e}")


def gerar_conceito_ia(caminho_projeto, prompt):
    gerador = GeradorConceitoIA(caminho_projeto)
    gerador.gerar_imagem(prompt)