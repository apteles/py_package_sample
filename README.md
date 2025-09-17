# 📄 Processador PDF Avançado

> **Sistema inteligente de extração e análise de texto em PDFs com IA**

[   ![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[   ![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)](https://opencv.org)
[   ![Tesseract](https://img.shields.io/badge/Tesseract-OCR-orange.svg)](https://github.com/tesseract-ocr/tesseract)
[   ![Gemini AI](https://img.shields.io/badge/Gemini-AI-purple.svg)](https://ai.google.dev)

## 🎯 Visão Geral

O **Processador PDF Avançado** é uma solução completa e moderna para extração inteligente de texto de documentos PDF, utilizando múltiplas técnicas de processamento de imagem, OCR otimizado e análise visual com Inteligência Artificial.

### ✨ Principais Características

* **🔄 Processamento Triplo**: Três versões de cada página (original, básica, avançada)
* **🤖 IA Integrada**: Análise visual e correção de texto com Google Gemini
* **📊 Consolidação Inteligente**: Algoritmo de votação majoritária para melhor precisão
* **🏗️ Arquitetura SOLID**: Design modular e extensível
* **⚡ OCR Otimizado**: Múltiplas configurações do Tesseract para máxima precisão
* **📈 Métricas de Confiança**: Avaliação automática da qualidade da extração

## 🚀 Recursos Principais

### 🖼️ Processamento de Imagem Avançado

* **Processador Original**: Mantém imagem sem alterações
* **Processador Básico**: Filtros bilaterais e threshold adaptativo
* **Processador Avançado**: Morfologia, denoising e otimizações avançadas

### 📝 Extração de Texto Inteligente

* **OCR Multi-configuração**: 6 configurações diferentes do Tesseract
* **Consolidação por Votação**: Algoritmo que seleciona o melhor resultado
* **Correção com IA**: Refinamento automático usando Gemini AI
* **Análise Visual**: Descrição contextual das imagens

### 🔧 Arquitetura Modular

* **Interfaces Bem Definidas**: Contratos claros para cada componente
* **Factories Pattern**: Criação simplificada de processadores
* **Extensibilidade**: Fácil adição de novos processadores
* **Testabilidade**: Componentes isolados e testáveis

## 📋 Pré-requisitos

* **Python 3.8+**
* **Tesseract OCR** instalado no sistema
* **API Key do Google Gemini** (opcional, para recursos de IA)

## 🛠️ Instalação

### 1. Clone o Repositório

```bash
git clone https://github.com/seu-usuario/processador-pdf-avancado.git
cd processador-pdf-avancado
```

### 2. Instale as Dependências

```bash
pip install -r requirements.txt
```

### 3. Instale o Tesseract OCR

**Windows:**

```bash
# Baixe e instale de: https://github.com/UB-Mannheim/tesseract/wiki
# Adicione ao PATH ou configure no código
```

**Linux (Ubuntu/Debian):**

```bash
sudo apt-get update
sudo apt-get install tesseract-ocr tesseract-ocr-por
```

**macOS:**

```bash
brew install tesseract
```

### 4. Configure a API do Gemini (Opcional)

```bash
# Crie um arquivo .env na raiz do projeto
echo "GEMINI_API_KEY=sua_api_key_aqui" > .env
```

## 📦 Dependências Principais

| Biblioteca | Versão | Descrição |
|----|----|----|
| `opencv-python` | `>=4.5.0` | Processamento de imagem |
| `pytesseract` | `>=0.3.8` | Interface Python para Tesseract |
| `google-generativeai` | `>=0.3.0` | API do Google Gemini |
| `PyMuPDF` | `>=1.20.0` | Manipulação de arquivos PDF |
| `Pillow` | `>=8.0.0` | Processamento de imagem |
| `numpy` | `>=1.21.0` | Operações numéricas |
| `python-dotenv` | `>=0.19.0` | Gerenciamento de variáveis de ambiente |

## 🏗️ Arquitetura do Sistema

```mermaid
graph TB
    A[PDF Input] --> B[PDFPageRenderer]
    B --> C[StandardPageProcessor]
    
    C --> D[ImageProcessorFactory]
    D --> E[OriginalImageProcessor]
    D --> F[BasicImageProcessor]
    D --> G[AdvancedImageProcessor]
    
    E --> H[OCRTextExtractor]
    F --> H
    G --> H
    
    H --> I[MajorityVoteTextConsolidator]
    I --> J[GeminiLLMProcessor]
    J --> K[StandardFileManager]
    
    L[AdvancedPDFProcessor] --> C
    L --> M[TextProcessorFactory]
    L --> N[FileManagerFactory]
```

### 🧩 Componentes Principais

#### **Interfaces (interfaces.py)**

* `IImageProcessor`: Contrato para processadores de imagem
* `ITextExtractor`: Contrato para extratores de texto
* `ITextConsolidator`: Contrato para consolidadores de texto
* `ILLMProcessor`: Contrato para processadores de IA
* `IFileManager`: Contrato para gerenciadores de arquivo
* `IPDFProcessor`: Contrato para processadores de PDF

#### **Processadores de Imagem (image_processors.py)**

* `OriginalImageProcessor`: Sem processamento
* `BasicImageProcessor`: Filtros básicos
* `AdvancedImageProcessor`: Processamento avançado
* `ImageProcessorFactory`: Factory para criação de processadores

#### **Processadores de Texto (text_processors.py)**

* `OCRTextExtractor`: Extração via OCR
* `MajorityVoteTextConsolidator`: Consolidação por votação
* `GeminiLLMProcessor`: Processamento com IA
* `NullLLMProcessor`: Processador nulo (sem IA)

#### **Processadores Principais (processors.py)**

* `AdvancedPDFProcessor`: Processador principal
* `StandardPageProcessor`: Processamento de páginas
* `PDFPageRenderer`: Renderização de páginas

## 💡 Exemplos de Uso

### 🔥 Uso Básico - Nova API

```python
#!/usr/bin/env python3
from processors import AdvancedPDFProcessor

def processar_documento():
    """Exemplo básico usando a nova arquitetura SOLID"""
    
    # Criar processador
    processor = AdvancedPDFProcessor()
    
    # Processar PDF com IA
    resultados = processor.processar_pdf(
        caminho_pdf="documento.pdf",
        usar_llm=True
    )
    
    # Exibir resultados
    for pagina, dados in resultados.items():
        print(f"\n=== PÁGINA {pagina} ===")
        print(f"Confiança: {dados['confianca_consolidada']:.1f}%")
        print(f"Texto: {dados['texto_final'][:200]}...")
        
        # Verificar análise visual
        if dados.get('descricao_visual'):
            print(f"Análise visual disponível")

if __name__ == "__main__":
    processar_documento()
```

### 🔄 Compatibilidade com Versão Anterior

```python
#!/usr/bin/env python3
from processador_pdf_avancado import processar_pdf_avancado

def usar_funcao_legacy():
    """Usando a função original para compatibilidade"""
    
    resultados = processar_pdf_avancado(
        caminho_pdf="documento.pdf",
        usar_llm=True,
        max_paginas=5
    )
    
    for pagina, dados in resultados.items():
        print(f"Página {pagina}: {dados['confianca_consolidada']:.1f}%")

if __name__ == "__main__":
    usar_funcao_legacy()
```

### 🧩 Uso Modular - Componentes Específicos

```python
#!/usr/bin/env python3
from image_processors import ImageProcessorFactory
from text_processors import TextProcessorFactory
from file_managers import FileManagerFactory
import cv2

def processamento_customizado():
    """Exemplo de uso modular dos componentes"""
    
    # Criar componentes específicos
    image_processor = ImageProcessorFactory.create_processor('advanced')
    text_extractor = TextProcessorFactory.create_text_extractor('ocr')
    consolidator = TextProcessorFactory.create_text_consolidator('majority_vote')
    file_manager = FileManagerFactory.create_file_manager()
    
    # Carregar imagem
    imagem = cv2.imread('pagina.png')
    
    # Processar imagem
    imagem_processada = image_processor.processar_imagem(imagem)
    
    # Extrair texto
    texto, confianca = text_extractor.extrair_texto(imagem_processada)
    
    # Salvar resultado
    file_manager.salvar_texto(texto, 'resultado.txt')
    
    print(f"Texto extraído com {confianca:.1f}% de confiança")

if __name__ == "__main__":
    processamento_customizado()
```

### 📊 Processamento em Lote

```python
#!/usr/bin/env python3
import glob
import os
from processors import AdvancedPDFProcessor
from file_managers import FileManagerFactory

def processar_lote_pdfs(diretorio="."):
    """Processa todos os PDFs de um diretório"""
    
    processor = AdvancedPDFProcessor()
    file_manager = FileManagerFactory.create_file_manager()
    
    pdfs = glob.glob(os.path.join(diretorio, "*.pdf"))
    
    for pdf in pdfs:
        print(f"🔄 Processando: {pdf}")
        
        try:
            resultados = processor.processar_pdf(
                caminho_pdf=pdf,
                usar_llm=True,
                max_paginas=10
            )
            
            # Criar resumo
            nome_base = os.path.splitext(pdf)[0]
            resumo = []
            
            for pagina, dados in resultados.items():
                resumo.append(f"PÁGINA {pagina}:")
                resumo.append(f"Confiança: {dados['confianca_consolidada']:.1f}%")
                resumo.append(f"Texto: {dados['texto_final']}")
                resumo.append("")
            
            file_manager.salvar_texto(
                "\n".join(resumo),
                f"{nome_base}_resumo.txt"
            )
            
            print(f"✅ Concluído: {nome_base}_resumo.txt")
            
        except Exception as e:
            print(f"❌ Erro em {pdf}: {e}")

if __name__ == "__main__":
    processar_lote_pdfs()
```

## 📚 Documentação da API

### 🏭 Factories

#### ImageProcessorFactory

```python
# Criar processadores de imagem
processor = ImageProcessorFactory.create_processor('original')  # Sem filtros
processor = ImageProcessorFactory.create_processor('basic')     # Filtros básicos
processor = ImageProcessorFactory.create_processor('advanced')  # Filtros avançados
```

#### TextProcessorFactory

```python
# Criar extrator de texto
extractor = TextProcessorFactory.create_text_extractor('ocr')

# Criar consolidador
consolidator = TextProcessorFactory.create_text_consolidator('majority_vote')

# Criar processador LLM
llm_processor = TextProcessorFactory.create_llm_processor(modelo_gemini)
llm_null = TextProcessorFactory.create_llm_processor()  # Processador nulo
```

#### FileManagerFactory

```python
# Criar gerenciador de arquivos
file_manager = FileManagerFactory.create_file_manager('standard')
```

### 🔧 Principais Métodos

#### AdvancedPDFProcessor

```python
processor = AdvancedPDFProcessor()

# Processar PDF completo
resultados = processor.processar_pdf(
    caminho_pdf: str,
    usar_llm: bool = True,
    max_paginas: Optional[int] = None
) -> Dict[int, Any]
```

#### StandardPageProcessor

```python
page_processor = StandardPageProcessor(llm_processor=None)

# Processar página individual
resultado = page_processor.processar_pagina(
    pagina: Any,
    num_pagina: int,
    total_paginas: int
) -> Dict[str, Any]
```

## 🔧 Troubleshooting

### ❌ Problemas Comuns

#### 1. **Erro de Importação de Módulos**

```
ModuleNotFoundError: No module named 'processors'
```

**Solução:**

* Verifique se todos os arquivos estão no diretório correto
* Execute a partir do diretório raiz do projeto
* Certifique-se de que não há dependências circulares

#### 2. **Tesseract não encontrado**

```
TesseractNotFoundError
```

**Solução:**

```python
import pytesseract
# Windows
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
# Linux/Mac - geralmente não é necessário
```

#### 3. **API Gemini não configurada**

```
GEMINI_API_KEY não encontrada
```

**Solução:**

* Crie arquivo `.env` com `GEMINI_API_KEY=sua_chave`
* Ou use `NullLLMProcessor` se não precisar de IA:

```python
from text_processors import TextProcessorFactory
llm_processor = TextProcessorFactory.create_llm_processor()  # Retorna NullLLMProcessor
```

#### 4. **Erro de Interface não implementada**

```
TypeError: Can't instantiate abstract class
```

**Solução:**

* Use sempre as factories para criar instâncias:

```python
from image_processors import ImageProcessorFactory
processor = ImageProcessorFactory.create_processor('advanced')
```

#### 5. **Baixa qualidade de OCR**

**Sintomas:** Confiança < 50%, muitos erros no texto

**Soluções:**

* Use `AdvancedImageProcessor` para melhor pré-processamento
* Aumente a resolução do PDF (ajuste `resolution_factor`)
* Experimente diferentes processadores:

```python
# Teste diferentes abordagens
processors = ['original', 'basic', 'advanced']
for proc_type in processors:
    processor = ImageProcessorFactory.create_processor(proc_type)
    # Teste e compare resultados
```

#### 6. **Erro de memória com PDFs grandes**

```
MemoryError ou OutOfMemoryError
```

**Solução:**

```python
import gc
from processors import StandardPageProcessor

# Processar página por página
processor = StandardPageProcessor()
# Processar com limite
resultados = processor.processar_pdf("grande.pdf", max_paginas=5)
gc.collect()  # Limpar memória
```

### 📊 Logs e Debugging

O sistema inclui logging configurável:

```python
from logging_config import pdf_logger

logger = pdf_logger.get_logger()
logger.info("Processamento iniciado")
logger.error("Erro durante processamento")
```

## 🤝 Contribuição

Contribuições são bem-vindas! Por favor:


1. **Fork** o projeto
2. Crie uma **branch** para sua feature (`git checkout -b feature/AmazingFeature`)
3. **Commit** suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. **Push** para a branch (`git push origin feature/AmazingFeature`)
5. Abra um **Pull Request**

### 📋 Diretrizes de Contribuição

* Siga os princípios SOLID
* Mantenha interfaces bem definidas
* Adicione testes para novas funcionalidades
* Documente mudanças na API
* Use type hints quando possível

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

**Hailton David Lemos**

* 📧 Email: hailton.david@gmail.com
* 🐙 GitHub: [@](https://github.com/seu-usuario)hailtonDavid
* 💼 LinkedIn: <https://www.linkedin.com/in/hailton-david-lemos-6a761421/>

  \

## 🙏 Agradecimentos

* **Google Gemini AI** - Pela poderosa API de IA
* **Tesseract OCR** - Pela excelente engine de OCR
* **OpenCV** - Pelas ferramentas de processamento de imagem
* **Comunidade Python** - Pelo ecossistema incrível


---

<div align="center">

**⭐ Se este projeto foi útil, considere dar uma estrela!**

[🐛 Reportar Bug](https://github.com/seu-usuario/processador-pdf-avancado/issues) • [💡 Solicitar Feature](https://github.com/seu-usuario/processador-pdf-avancado/issues) • [📖 Documentação](https://github.com/seu-usuario/processador-pdf-avancado/wiki)

</div>