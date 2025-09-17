"""
Processadores de imagem para extração e análise de PDF.
Autor: Hailton David Lemos
Versão: 2.0
"""

import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from interfaces import IImageProcessor


class BasicImageProcessor(IImageProcessor):
    """
    Processador de imagem básico que aplica filtros simples.
    """

    def processar_imagem(self, imagem: np.ndarray) -> np.ndarray:
        """
        Aplica filtros básicos à imagem.

        Args:
            imagem: Imagem de entrada

        Returns:
            Imagem processada com filtros básicos
        """
        # Converter para escala de cinza se necessário
        if len(imagem.shape) == 3:
            imagem_gray = cv2.cvtColor(imagem, cv2.COLOR_RGB2GRAY)
        else:
            imagem_gray = imagem.copy()

        # Aplicar filtro bilateral para reduzir ruído mantendo bordas
        imagem_filtrada = cv2.bilateralFilter(imagem_gray, 9, 75, 75)

        # Aplicar threshold adaptativo
        imagem_thresh = cv2.adaptiveThreshold(
            imagem_filtrada,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            11,
            2,
        )

        return imagem_thresh


class AdvancedImageProcessor(IImageProcessor):
    """
    Processador de imagem avançado que aplica filtros mais sofisticados.
    """

    def processar_imagem(self, imagem: np.ndarray) -> np.ndarray:
        """
        Aplica filtros avançados à imagem.

        Args:
            imagem: Imagem de entrada

        Returns:
            Imagem processada com filtros avançados
        """
        # Converter para escala de cinza se necessário
        if len(imagem.shape) == 3:
            imagem_gray = cv2.cvtColor(imagem, cv2.COLOR_RGB2GRAY)
        else:
            imagem_gray = imagem.copy()

        # Aplicar CLAHE (Contrast Limited Adaptive Histogram Equalization)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        imagem_clahe = clahe.apply(imagem_gray)

        # Aplicar filtro de mediana para reduzir ruído
        imagem_median = cv2.medianBlur(imagem_clahe, 3)

        # Aplicar filtro gaussiano
        imagem_gaussian = cv2.GaussianBlur(imagem_median, (3, 3), 0)

        # Aplicar threshold de Otsu
        _, imagem_thresh = cv2.threshold(
            imagem_gaussian, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )

        # Aplicar operações morfológicas para limpar a imagem
        kernel = np.ones((2, 2), np.uint8)
        imagem_morph = cv2.morphologyEx(imagem_thresh, cv2.MORPH_CLOSE, kernel)

        return imagem_morph


class OriginalImageProcessor(IImageProcessor):
    """
    Processador que apenas converte a imagem para escala de cinza.
    """

    def processar_imagem(self, imagem: np.ndarray) -> np.ndarray:
        """
        Converte imagem para escala de cinza sem filtros adicionais.

        Args:
            imagem: Imagem de entrada

        Returns:
            Imagem em escala de cinza
        """
        if len(imagem.shape) == 3:
            return cv2.cvtColor(imagem, cv2.COLOR_RGB2GRAY)
        else:
            return imagem.copy()


class ImageProcessorFactory:
    """
    Factory para criar processadores de imagem.
    """

    @staticmethod
    def create_processor(processor_type: str) -> IImageProcessor:
        """
        Cria um processador de imagem baseado no tipo especificado.

        Args:
            processor_type: Tipo do processador ('original', 'basic', 'advanced')

        Returns:
            Instância do processador de imagem

        Raises:
            ValueError: Se o tipo de processador não for reconhecido
        """
        if processor_type == "original":
            return OriginalImageProcessor()
        elif processor_type == "basic":
            return BasicImageProcessor()
        elif processor_type == "advanced":
            return AdvancedImageProcessor()
        else:
            raise ValueError(f"Tipo de processador não reconhecido: {processor_type}")
