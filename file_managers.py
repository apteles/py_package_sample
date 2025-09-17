"""
Gerenciadores de arquivo para processamento de PDF.
Autor: Hailton David Lemos
Versão: 2.0
"""

import os
import sys
from typing import Any, Dict

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from interfaces import IFileManager


class StandardFileManager(IFileManager):
    """
    Gerenciador de arquivos padrão para operações de I/O.
    """

    def salvar_imagem(self, imagem: np.ndarray, caminho: str) -> None:
        """
        Salva uma imagem em arquivo.

        Args:
            imagem: Imagem a ser salva
            caminho: Caminho do arquivo
        """
        try:
            # Se a imagem está em RGB, converter para BGR para o OpenCV
            if len(imagem.shape) == 3 and imagem.shape[2] == 3:
                imagem_bgr = cv2.cvtColor(imagem, cv2.COLOR_RGB2BGR)
                cv2.imwrite(caminho, imagem_bgr)
            else:
                cv2.imwrite(caminho, imagem)
        except Exception as e:
            print(f"Erro ao salvar imagem {caminho}: {e}")
            raise

    def salvar_texto(self, texto: str, caminho: str) -> None:
        """
        Salva texto em arquivo.

        Args:
            texto: Texto a ser salvo
            caminho: Caminho do arquivo
        """
        try:
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(texto)
        except Exception as e:
            print(f"Erro ao salvar texto {caminho}: {e}")
            raise

    def salvar_textos_individuais(
        self, resultados: Dict[str, str], nome_base: str
    ) -> None:
        """
        Salva textos individuais das três versões.

        Args:
            resultados: Dicionário com os textos por versão
            nome_base: Nome base para o arquivo
        """
        conteudo = []
        conteudo.append(
            f"=== TEXTO VERSÃO ORIGINAL ===\n{resultados.get('texto_v1', '')}\n\n"
        )
        conteudo.append(
            f"=== TEXTO VERSÃO BÁSICA ===\n{resultados.get('texto_v2', '')}\n\n"
        )
        conteudo.append(
            f"=== TEXTO VERSÃO AVANÇADA ===\n{resultados.get('texto_v3', '')}\n\n"
        )

        self.salvar_texto("".join(conteudo), f"{nome_base}_textos_individuais.txt")

    def salvar_resultados_pagina(
        self, resultado_texto: Dict[str, Any], nome_base: str
    ) -> None:
        """
        Salva todos os resultados de uma página.

        Args:
            resultado_texto: Dicionário com os resultados do processamento
            nome_base: Nome base para os arquivos
        """
        if resultado_texto["texto_final"]:
            # Salvar textos individuais
            self.salvar_textos_individuais(resultado_texto, nome_base)

            # Salvar texto consolidado
            self.salvar_texto(
                resultado_texto["texto_consolidado"], f"{nome_base}_consolidado.txt"
            )

            # Salvar texto final
            self.salvar_texto(resultado_texto["texto_final"], f"{nome_base}_final.txt")

        # Salvar descrição visual se disponível
        if resultado_texto["descricao_visual"]:
            self.salvar_texto(
                resultado_texto["descricao_visual"], f"{nome_base}_descricao_visual.txt"
            )

    def salvar_versoes_imagem(
        self,
        versoes_imagem: Dict[str, np.ndarray],
        nome_base: str,
        imagem_original: np.ndarray,
    ) -> None:
        """
        Salva as três versões da imagem.

        Args:
            versoes_imagem: Dicionário com as versões da imagem
            nome_base: Nome base para os arquivos
            imagem_original: Imagem original
        """
        # Salvar imagem original
        self.salvar_imagem(imagem_original, f"{nome_base}_original.png")

        # Salvar versões processadas
        self.salvar_imagem(versoes_imagem["v2"], f"{nome_base}_basica.png")
        self.salvar_imagem(versoes_imagem["v3"], f"{nome_base}_avancada.png")

        print(f"💾 Três versões salvas: {nome_base}_*.png")


class FileManagerFactory:
    """
    Factory para criar gerenciadores de arquivo.
    """

    @staticmethod
    def create_file_manager(manager_type: str = "standard") -> IFileManager:
        """
        Cria um gerenciador de arquivos.

        Args:
            manager_type: Tipo do gerenciador

        Returns:
            Instância do gerenciador de arquivos
        """
        if manager_type == "standard":
            return StandardFileManager()
        else:
            raise ValueError(f"Tipo de gerenciador não reconhecido: {manager_type}")
