"""
Processadores de texto para extração, correção e consolidação.
Autor: Hailton David Lemos
Versão: 2.0
"""

import os
import sys
from collections import Counter
from typing import Dict, Tuple

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from interfaces import ILLMProcessor, ITextConsolidator, ITextExtractor

# Imports condicionais removidos para evitar dependência circular


class OCRTextExtractor(ITextExtractor):
    """
    Extrator de texto usando OCR otimizado.
    """

    def extrair_texto(self, imagem: np.ndarray, versao: str = "") -> tuple[str, float]:
        """
        Extrai texto de uma imagem usando OCR.

        Args:
            imagem: Imagem como array numpy
            versao: Identificador da versão da imagem

        Returns:
            Tupla contendo (texto_extraido, confianca)
        """
        # Import local para evitar dependência circular
        from processador_pdf_avancado import extrair_texto_com_ocr_otimizado

        resultado = extrair_texto_com_ocr_otimizado(imagem, versao)
        # Garantir que o tipo seja explícito para o mypy
        texto, confianca = resultado
        return (str(texto), float(confianca))


class MajorityVoteTextConsolidator(ITextConsolidator):
    """
    Consolidador de texto que usa votação por maioria.
    """

    def consolidar_textos(
        self, textos: Dict[str, str], confiancas: Dict[str, float]
    ) -> Tuple[str, float]:
        """
        Consolida múltiplos textos usando votação por maioria.

        Args:
            textos: Dicionário com os textos por versão
            confiancas: Dicionário com as confianças por versão

        Returns:
            Tupla contendo (texto_consolidado, confianca_consolidada)
        """
        # Filtrar textos válidos
        textos_validos = [
            (texto, conf, versao)
            for versao, texto in textos.items()
            if texto and versao in confiancas
            for conf in [confiancas[versao]]
        ]

        if not textos_validos:
            return "", 0.0

        # Encontrar texto base (maior confiança)
        texto_base, _, nome_base = max(textos_validos, key=lambda x: x[1])

        # Dividir em palavras
        palavras_base = texto_base.split()
        candidatos = {}

        # Para cada posição de palavra
        for i, palavra_base in enumerate(palavras_base):
            candidatos[i] = [palavra_base]

            # Coletar candidatos das outras versões
            for texto, conf, nome in textos_validos:
                if nome != nome_base:
                    palavras = texto.split()
                    if i < len(palavras):
                        candidatos[i].append(palavras[i])

        # Consolidar por votação majoritária
        palavras_finais = []
        for i, candidatos_palavra in candidatos.items():
            # Contar votos
            contador = Counter(candidatos_palavra)
            palavra_escolhida = contador.most_common(1)[0][0]
            palavras_finais.append(palavra_escolhida)

        texto_consolidado = " ".join(palavras_finais)
        confianca_media = sum(confiancas.values()) / len(confiancas)

        return texto_consolidado, confianca_media


class GeminiLLMProcessor(ILLMProcessor):
    """
    Processador LLM usando Gemini.
    """

    def __init__(self, modelo_gemini=None):
        """
        Inicializa o processador com o modelo Gemini.

        Args:
            modelo_gemini: Modelo Gemini configurado
        """
        self.modelo_gemini = modelo_gemini

    def corrigir_texto(self, texto: str) -> str:
        """
        Corrige texto usando Gemini.

        Args:
            texto: Texto a ser corrigido

        Returns:
            Texto corrigido
        """
        if not self.modelo_gemini or not texto:
            return texto

        # Import local para evitar dependência circular
        from processador_pdf_avancado import corrigir_texto_com_gemini

        resultado = corrigir_texto_com_gemini(texto, self.modelo_gemini)
        return str(resultado)

    def analisar_imagem(self, *imagens: np.ndarray) -> str:
        """
        Analisa imagens usando Gemini.

        Args:
            imagens: Imagens a serem analisadas

        Returns:
            Descrição visual das imagens
        """
        if not self.modelo_gemini or not imagens:
            return ""

        # Import local para evitar dependência circular
        from processador_pdf_avancado import descrever_imagem_com_llm

        if len(imagens) >= 3:
            resultado = descrever_imagem_com_llm(
                imagens[0], imagens[1], imagens[2], self.modelo_gemini
            )
        else:
            resultado = "Número insuficiente de imagens para análise"
        return str(resultado)


class NullLLMProcessor(ILLMProcessor):
    """
    Processador LLM nulo para quando LLM não está disponível.
    """

    def corrigir_texto(self, texto: str) -> str:
        """
        Retorna o texto sem modificações.

        Args:
            texto: Texto de entrada

        Returns:
            Mesmo texto de entrada
        """
        return texto

    def analisar_imagem(self, *imagens: np.ndarray) -> str:
        """
        Retorna string vazia pois não há análise disponível.

        Args:
            imagens: Imagens (ignoradas)

        Returns:
            String vazia
        """
        return ""


class TextProcessorFactory:
    """
    Factory para criar processadores de texto.
    """

    @staticmethod
    def create_text_extractor(extractor_type: str = "ocr") -> ITextExtractor:
        """
        Cria um extrator de texto.

        Args:
            extractor_type: Tipo do extrator

        Returns:
            Instância do extrator de texto
        """
        if extractor_type == "ocr":
            return OCRTextExtractor()
        else:
            raise ValueError(f"Tipo de extrator não reconhecido: {extractor_type}")

    @staticmethod
    def create_text_consolidator(
        consolidator_type: str = "majority_vote",
    ) -> ITextConsolidator:
        """
        Cria um consolidador de texto.

        Args:
            consolidator_type: Tipo do consolidador

        Returns:
            Instância do consolidador de texto
        """
        if consolidator_type == "majority_vote":
            return MajorityVoteTextConsolidator()
        else:
            raise ValueError(
                f"Tipo de consolidador não reconhecido: {consolidator_type}"
            )

    @staticmethod
    def create_llm_processor(modelo_gemini=None) -> ILLMProcessor:
        """
        Cria um processador LLM.

        Args:
            modelo_gemini: Modelo Gemini configurado ou None

        Returns:
            Instância do processador LLM
        """
        if modelo_gemini:
            return GeminiLLMProcessor(modelo_gemini)
        else:
            return NullLLMProcessor()
