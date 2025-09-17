"""
Processadores principais para análise e extração de PDF.
Autor: Hailton David Lemos
Versão: 2.0
"""

import os
import sys
from typing import Any, Dict, Optional, Tuple

import cv2
import fitz
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from file_managers import FileManagerFactory
from image_processors import ImageProcessorFactory
from text_processors import TextProcessorFactory

from interfaces import IPageProcessor, IPDFProcessor

# Imports condicionais removidos para evitar dependência circular


class PDFPageRenderer:
    """
    Responsável por renderizar páginas do PDF como imagens.
    """

    def __init__(self, resolution_factor: float = 3.5):
        """
        Inicializa o renderizador.

        Args:
            resolution_factor: Fator de resolução para renderização
        """
        self.resolution_factor = resolution_factor

    def renderizar_pagina(self, pagina) -> np.ndarray:
        """
        Renderiza uma página do PDF como imagem em alta resolução.

        Args:
            pagina: Objeto da página do PDF (fitz.Page)

        Returns:
            Imagem da página em RGB
        """
        # Renderizar página como imagem (alta resolução)
        matriz = fitz.Matrix(self.resolution_factor, self.resolution_factor)
        pix = pagina.get_pixmap(matrix=matriz)

        # Converter para array numpy
        img_data = pix.tobytes("ppm")
        nparr = np.frombuffer(img_data, np.uint8)
        imagem_original_bgr = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if imagem_original_bgr is None:
            raise ValueError("Falha ao decodificar imagem da página")

        imagem_original = cv2.cvtColor(imagem_original_bgr, cv2.COLOR_BGR2RGB)

        print(
            f"📏 Dimensões da imagem: {imagem_original.shape[1]}x{imagem_original.shape[0]} pixels"
        )

        return imagem_original


class StandardPageProcessor(IPageProcessor):
    """
    Processador padrão de páginas que implementa o fluxo completo.
    """

    def __init__(self, llm_processor=None):
        """
        Inicializa o processador de página.

        Args:
            llm_processor: Processador LLM configurado
        """
        self.renderer = PDFPageRenderer()
        self.image_processors = {
            "v1": ImageProcessorFactory.create_processor("original"),
            "v2": ImageProcessorFactory.create_processor("basic"),
            "v3": ImageProcessorFactory.create_processor("advanced"),
        }
        self.text_extractor = TextProcessorFactory.create_text_extractor()
        self.text_consolidator = TextProcessorFactory.create_text_consolidator()
        self.llm_processor = llm_processor
        self.file_manager = FileManagerFactory.create_file_manager()

    def processar_pagina(
        self, pagina: Any, num_pagina: int, total_paginas: int
    ) -> Dict[str, Any]:
        """
        Processa uma única página do PDF.

        Args:
            pagina: Objeto da página do PDF
            num_pagina: Número da página (0-indexed)
            total_paginas: Total de páginas sendo processadas

        Returns:
            Dicionário com resultados do processamento
        """
        print(f"\n📖 Processando página {num_pagina + 1}/{total_paginas}")

        # Renderizar página como imagem
        imagem_original = self.renderer.renderizar_pagina(pagina)

        # Gerar três versões da imagem
        versoes_imagem = self._gerar_versoes_imagem(imagem_original)

        # Salvar as três versões
        nome_base = f"avancado_pagina_{num_pagina + 1}"
        self.file_manager.salvar_versoes_imagem(
            versoes_imagem, nome_base, imagem_original
        )

        # Extrair e processar texto
        resultado_texto = self._processar_texto_pagina(versoes_imagem)

        # Salvar arquivos de texto
        self.file_manager.salvar_resultados_pagina(resultado_texto, nome_base)

        return resultado_texto

    def _gerar_versoes_imagem(
        self, imagem_original: np.ndarray
    ) -> Dict[str, np.ndarray]:
        """
        Gera três versões da imagem para processamento OCR.

        Args:
            imagem_original: Imagem original em RGB

        Returns:
            Dicionário com as três versões da imagem
        """
        print("🔄 Gerando três versões da imagem...")

        versoes = {}
        for versao, processor in self.image_processors.items():
            versoes[versao] = processor.processar_imagem(imagem_original)

        return versoes

    def _processar_texto_pagina(
        self, versoes_imagem: Dict[str, np.ndarray]
    ) -> Dict[str, Any]:
        """
        Extrai e processa texto das três versões da imagem.

        Args:
            versoes_imagem: Dicionário com as versões da imagem

        Returns:
            Dicionário com resultados do processamento de texto
        """
        # Extrair texto das três versões
        print("📝 Extraindo texto das três versões...")

        textos = {}
        confiancas = {}

        versao_nomes = {"v1": "Original", "v2": "Básica", "v3": "Avançada"}

        for versao, imagem in versoes_imagem.items():
            nome_versao = versao_nomes[versao]
            texto, conf = self.text_extractor.extrair_texto(imagem, nome_versao)
            textos[versao] = texto
            confiancas[versao] = conf

        # Consolidar os três textos
        if any(textos.values()):
            texto_consolidado, conf_consolidada = (
                self.text_consolidator.consolidar_textos(textos, confiancas)
            )

            # Corrigir texto consolidado com LLM
            if self.llm_processor and texto_consolidado:
                texto_final = self.llm_processor.corrigir_texto(texto_consolidado)
            else:
                texto_final = texto_consolidado

            # Análise visual adicional se disponível
            descricao_visual = ""
            if self.llm_processor:
                descricao_visual = self.llm_processor.analisar_imagem(
                    versoes_imagem["v1"], versoes_imagem["v2"], versoes_imagem["v3"]
                )

            resultado = {
                "texto_v1": textos["v1"],
                "texto_v2": textos["v2"],
                "texto_v3": textos["v3"],
                "texto_consolidado": texto_consolidado,
                "texto_final": texto_final,
                "descricao_visual": descricao_visual,
                "confiancas": [confiancas["v1"], confiancas["v2"], confiancas["v3"]],
                "confianca_consolidada": conf_consolidada,
            }

            print(
                f"📊 Resultado: {len(texto_consolidado)} → {len(texto_final)} caracteres"
            )

        else:
            print("⚠️ Nenhum texto extraído - tentando análise visual...")

            # Se não conseguiu extrair texto, fazer análise visual
            descricao_visual = ""
            if self.llm_processor:
                descricao_visual = self.llm_processor.analisar_imagem(
                    versoes_imagem["v1"], versoes_imagem["v2"], versoes_imagem["v3"]
                )
                print("✅ Análise visual salva")
            else:
                print("❌ Página sem texto e sem análise visual disponível")

            resultado = {
                "texto_v1": "",
                "texto_v2": "",
                "texto_v3": "",
                "texto_consolidado": "",
                "texto_final": "",
                "descricao_visual": descricao_visual,
                "confiancas": [0, 0, 0],
                "confianca_consolidada": 0,
            }

        return resultado


class AdvancedPDFProcessor(IPDFProcessor):
    """
    Processador principal de PDF que coordena todo o fluxo.
    """

    def __init__(self):
        """
        Inicializa o processador de PDF.
        """
        self.page_processor = None

    def processar_pdf(
        self, caminho_pdf: str, usar_llm: bool = True, max_paginas: Optional[int] = None
    ) -> Dict[int, Any]:
        """
        Processa um PDF completo.

        Args:
            caminho_pdf: Caminho para o arquivo PDF
            usar_llm: Se deve usar LLM para correção
            max_paginas: Limite máximo de páginas

        Returns:
            Dicionário com resultados por página
        """
        print(f"🚀 Iniciando processamento avançado de: {caminho_pdf}")

        # Configurar LLM se solicitado
        llm_processor = self._configurar_llm(usar_llm)

        # Configurar processador de página
        self.page_processor = StandardPageProcessor(llm_processor)

        # Abrir e configurar PDF
        doc, total_paginas = self._abrir_e_configurar_pdf(caminho_pdf, max_paginas)

        # Processar cada página
        resultados_por_pagina = {}
        for num_pagina in range(total_paginas):
            pagina = doc[num_pagina]
            resultado = self.page_processor.processar_pagina(
                pagina, num_pagina, total_paginas
            )
            resultados_por_pagina[num_pagina + 1] = resultado

        doc.close()

        # Consolidar e finalizar
        self._finalizar_processamento(
            resultados_por_pagina, total_paginas, usar_llm, llm_processor
        )

        return resultados_por_pagina

    def _configurar_llm(self, usar_llm: bool):
        """
        Configura o processador LLM.

        Args:
            usar_llm: Se deve configurar o LLM

        Returns:
            Processador LLM configurado ou None
        """
        if usar_llm:
            # Import local para evitar dependência circular
            from processador_pdf_avancado import configurar_gemini

            modelo_gemini = configurar_gemini()
            if not modelo_gemini:
                print("⚠️ Continuando sem correção LLM")
            return TextProcessorFactory.create_llm_processor(modelo_gemini)
        else:
            return TextProcessorFactory.create_llm_processor(None)

    def _abrir_e_configurar_pdf(
        self, caminho_pdf: str, max_paginas: Optional[int]
    ) -> Tuple[Any, int]:
        """
        Abre o PDF e configura o número de páginas a processar.

        Args:
            caminho_pdf: Caminho para o arquivo PDF
            max_paginas: Limite máximo de páginas

        Returns:
            Tupla com (documento PDF, total de páginas a processar)
        """
        doc = fitz.open(caminho_pdf)
        total_paginas = len(doc)

        if max_paginas:
            total_paginas = min(total_paginas, max_paginas)
            print(f"📄 Limitado a {total_paginas} páginas (de {len(doc)} total)")
        else:
            print(f"📄 PDF possui {total_paginas} páginas")

        return doc, total_paginas

    def _finalizar_processamento(
        self,
        resultados_por_pagina: Dict[int, Any],
        total_paginas: int,
        usar_llm: bool,
        llm_processor,
    ) -> None:
        """
        Finaliza o processamento consolidando resultados e exibindo estatísticas.

        Args:
            resultados_por_pagina: Resultados do processamento
            total_paginas: Total de páginas processadas
            usar_llm: Se LLM foi usado
            llm_processor: Processador LLM usado
        """
        # Função consolidar_resultados_finais foi removida - processamento direto

        # Exibir estatísticas finais
        print("\n🎉 Processamento avançado concluído!")
        print(f"📊 Páginas processadas: {total_paginas}")
        print(
            f"📝 Páginas com texto: {len([p for p in resultados_por_pagina.values() if p['texto_final']])}"
        )
        print(
            f"👁️ Páginas com análise visual: {len([p for p in resultados_por_pagina.values() if p['descricao_visual']])}"
        )
        print(
            f"🤖 LLM: {'Ativado' if usar_llm and hasattr(llm_processor, 'modelo_gemini') and llm_processor.modelo_gemini else 'Desativado'}"
        )
