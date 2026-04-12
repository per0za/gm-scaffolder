import io
import requests
from pathlib import Path
from PIL import Image, ImageOps
from duckduckgo_search import DDGS

from modules.logger import logger 

class GeradorDeMoodboard:
    def __init__(self, caminho_projeto):
        self.caminho = Path(caminho_projeto)
        self.pasta_ref = self.caminho / "_Referencias_Visuais"
        self.pasta_ref.mkdir(exist_ok=True)

        self.imagens_baixadas = []

    def buscar_imagens(self, termos_busca, max_por_termo=5):
        termos = [t.strip() for t in termos_busca.split(",")]
        logger.info(f"\n[?] A pesquisar referências para: {termos_busca}...")
        
        with DDGS() as ddgs:
            for termo in termos:
                resultados = list(ddgs.images(termo, max_results=max_por_termo))
                for res in resultados:
                    url = res.get("image")
                    if url:
                        try:
                            resp = requests.get(url, timeout=5)
                            if resp.status_code == 200:
                                img = Image.open(io.BytesIO(resp.content)).convert("RGB")
                                self.imagens_baixadas.append(img)
                        except Exception as e:
                            logger.warning(f"Ocorreu um erro durante a busca das imagens{e}")
                            continue

    def montar_painel(self, termos_busca):
        if not self.imagens_baixadas:
            logger.warning("[!] Nenhuma imagem encontrada ou descarregada.")
            return

        tamanho = 300
        colunas = 5
        linhas = (len(self.imagens_baixadas) + colunas - 1) // colunas
        
        painel = Image.new('RGB', (colunas * tamanho, linhas * tamanho), color=(25, 25, 25))

        for i, img in enumerate(self.imagens_baixadas):
            img_quadrada = ImageOps.fit(img, (tamanho, tamanho), Image.Resampling.LANCZOS)
            x = (i % colunas) * tamanho
            y = (i // colunas) * tamanho
            painel.paste(img_quadrada, (x, y))

        termos = [t.strip() for t in termos_busca.split(",")]
        nome_arquivo = f"Moodboard_{termos[0].replace(' ', '_')[:10]}.jpg"
        caminho_final = self.pasta_ref / nome_arquivo
        
        painel.save(caminho_final, quality=85)
        logger.info(f"  ✔ Moodboard gerado: {caminho_final}")

    def executar(self, termos_busca):
        self.buscar_imagens(termos_busca)
        self.montar_painel(termos_busca)


def gerar_moodboard(caminho_projeto, termos_busca):
    gerador = GeradorDeMoodboard(caminho_projeto)
    gerador.executar(termos_busca)