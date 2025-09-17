"""
Interfaces e contratos para processamento de PDF.
Autor: Hailton David Lemos
Versão: 2.0
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Tuple

import numpy as np


class IImageProcessor(ABC):
    """
    Interface para processadores de imagem.
    Define o contrato para diferentes tipos de processamento de imagem.
    """

    @abstractmethod
    def processar_imagem(self, imagem: np.ndarray) -> np.ndarray:
        """
        Processa uma imagem aplicando filtros específicos.

        Args:
            imagem: Imagem de entrada como array numpy

        Returns:
            Imagem processada como array numpy
        """
        pass


class ITextExtractor(ABC):
    """
    Interface para extratores de texto.
    Define o contrato para diferentes métodos de extração de texto.
    """

    @abstractmethod
    def extrair_texto(self, imagem: np.ndarray, versao: str) -> Tuple[str, float]:
        """
        Extrai texto de uma imagem.

        Args:
            imagem: Imagem como array numpy
            versao: Identificador da versão da imagem

        Returns:
            Tupla contendo (texto_extraido, confianca)
        """
        pass


class ITextConsolidator(ABC):
    """
    Interface para consolidadores de texto.
    Define o contrato para consolidação de múltiplos textos.
    """

    @abstractmethod
    def consolidar_textos(
        self, textos: Dict[str, str], confiancas: Dict[str, float]
    ) -> Tuple[str, float]:
        """
        Consolida múltiplos textos em um texto final.

        Args:
            textos: Dicionário com os textos por versão
            confiancas: Dicionário com as confianças por versão

        Returns:
            Tupla contendo (texto_consolidado, confianca_consolidada)
        """
        pass


class ILLMProcessor(ABC):
    """
    Interface para processadores LLM.
    Define o contrato para correção e análise de texto com LLM.
    """

    @abstractmethod
    def corrigir_texto(self, texto: str) -> str:
        """
        Corrige texto usando LLM.

        Args:
            texto: Texto a ser corrigido

        Returns:
            Texto corrigido
        """
        pass

    @abstractmethod
    def analisar_imagem(self, *imagens: np.ndarray) -> str:
        """
        Analisa imagens usando LLM.

        Args:
            imagens: Imagens a serem analisadas

        Returns:
            Descrição visual das imagens
        """
        pass


class IFileManager(ABC):
    """
    Interface para gerenciadores de arquivo.
    Define o contrato para operações de arquivo.
    """

    @abstractmethod
    def salvar_imagem(self, imagem: np.ndarray, caminho: str) -> None:
        """
        Salva uma imagem em arquivo.

        Args:
            imagem: Imagem a ser salva
            caminho: Caminho do arquivo
        """
        pass

    @abstractmethod
    def salvar_texto(self, texto: str, caminho: str) -> None:
        """
        Salva texto em arquivo.

        Args:
            texto: Texto a ser salvo
            caminho: Caminho do arquivo
        """
        pass


class IPDFProcessor(ABC):
    """
    Interface principal para processadores de PDF.
    Define o contrato para processamento completo de PDFs.
    """

    @abstractmethod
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
        pass


class IPageProcessor(ABC):
    """
    Interface para processadores de página.
    Define o contrato para processamento de páginas individuais.
    """

    @abstractmethod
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
        pass
