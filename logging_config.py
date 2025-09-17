"""
Configuração de logging estruturado para o processador de PDF.
Autor: Hailton David Lemos
Versão: 2.0
"""

import logging
import sys
from datetime import datetime
from pathlib import Path


class PDFProcessorFormatter(logging.Formatter):
    """Formatter customizado para logs do processador de PDF."""

    def __init__(self):
        super().__init__()


class PDFProcessorLogger:
    """Logger centralizado para o processador de PDF."""

    _instance = None
    _logger = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if self._logger is None:
            self._setup_logger()

    def _setup_logger(self):
        """Configura o logger com handlers para console e arquivo."""
        self._logger = logging.getLogger("pdf_processor")
        self._logger.setLevel(logging.DEBUG)

        # Evitar duplicação de handlers
        if self._logger.handlers:
            return

        formatter = PDFProcessorFormatter()

        # Handler para console
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)

        # Marcar para colorização
        console_handler.addFilter(
            lambda record: setattr(record, "console_output", True) or True
        )

        self._logger.addHandler(console_handler)

        # Handler para arquivo (se possível)
        try:
            log_dir = Path("logs")
            log_dir.mkdir(exist_ok=True)

            file_handler = logging.FileHandler(
                log_dir / f'pdf_processor_{datetime.now().strftime("%Y%m%d")}.log',
                encoding="utf-8",
            )
            file_handler.setLevel(logging.DEBUG)
            file_handler.setFormatter(formatter)

            self._logger.addHandler(file_handler)
        except Exception as e:
            self._logger.warning("Não foi possível criar arquivo de log: %s", e)

    def get_logger(self):
        """Retorna o logger configurado."""
        return self._logger


# Instância global do logger
pdf_logger = PDFProcessorLogger()
