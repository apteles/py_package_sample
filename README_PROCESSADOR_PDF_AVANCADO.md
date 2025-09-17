# 📄 Processador PDF Avançado

> **Sistema inteligente de extração e processamento de texto de documentos PDF com múltiplas versões de imagem, consolidação automática e correção via IA**

[   ![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[   ![OpenCV](https://img.shields.io/badge/OpenCV-4.0+-green.svg)](https://opencv.org)
[   ![Tesseract](https://img.shields.io/badge/Tesseract-OCR-orange.svg)](https://github.com/tesseract-ocr/tesseract)
[   ![Gemini](https://img.shields.io/badge/Google-Gemini_AI-red.svg)](https://ai.google.dev)


## 📋 Índice



 1. [Visão Geral](#-vis%C3%A3o-geral)
 2. [Características Principais](#-caracter%C3%ADsticas-principais)
 3. [Instalação e Configuração](#-instala%C3%A7%C3%A3o-e-configura%C3%A7%C3%A3o)
 4. [Guia de Uso](#-guia-de-uso)
 5. [Arquitetura do Sistema](#-arquitetura-do-sistema)
 6. [Documentação Técnica](#-documenta%C3%A7%C3%A3o-t%C3%A9cnica)
 7. [API e Funções](#-api-e-fun%C3%A7%C3%B5es)
 8. [Exemplos Práticos](#-exemplos-pr%C3%A1ticos)
 9. [Troubleshooting](#-troubleshooting)
10. [Contribuição](#-contribui%C3%A7%C3%A3o)


## 🎯 Visão Geral

O **Processador PDF Avançado** é um sistema robusto de extração de texto de documentos PDF que utiliza múltiplas técnicas de processamento de imagem e inteligência artificial para maximizar a precisão da extração de texto, especialmente em documentos de baixa qualidade ou digitalizados.

### 🔍 Problema Resolvido

* **Documentos de baixa qualidade**: PDFs escaneados, fotografados ou com ruído
* **OCR inconsistente**: Resultados variáveis dependendo das condições da imagem
* **Texto ilegível**: Documentos com problemas de contraste, borrão ou distorção
* **Processamento manual**: Necessidade de intervenção humana para correção

### 💡 Solução Implementada



1. **Processamento Triplo**: Gera 3 versões otimizadas de cada página
2. **Consolidação Inteligente**: Combina resultados usando algoritmos de votação
3. **Correção via IA**: Utiliza Google Gemini para correção e análise visual
4. **Fallback Inteligente**: Análise visual quando OCR falha completamente


## ⭐ Características Principais

### 🖼️ Processamento de Imagem Avançado

* **Três Versões Simultâneas**:
  * **Original**: Conversão direta para escala de cinza
  * **Básica**: Filtros de contraste, suavização e CLAHE
  * **Avançada**: Filtro bilateral, unsharp masking e otimizações agressivas
* **Resolução Otimizada**: Renderização em 3.5x para máxima qualidade
* **Filtros Adaptativos**: Ajustes automáticos baseados no conteúdo

### 🔤 OCR Inteligente

* **Múltiplas Configurações**: Testa diferentes modos PSM do Tesseract
* **Análise de Confiança**: Seleciona automaticamente o melhor resultado
* **Otimização Portuguesa**: Configurado especificamente para português brasileiro

### 🤖 Integração com IA

* **Google Gemini**: Correção automática de erros de OCR
* **Análise Visual**: Descrição de conteúdo quando OCR falha
* **Processamento Contextual**: Entende o contexto do documento

### 📊 Consolidação Inteligente

* **Algoritmo de Votação**: Combina resultados das três versões
* **Análise de Similaridade**: Usa SequenceMatcher para comparações
* **Métricas de Qualidade**: Calcula confiança consolidada


## 🚀 Instalação e Configuração

### Pré-requisitos

```bash
# Sistema operacional
Windows 10/11, Linux, macOS

# Python
Python 3.8 ou superior

# Tesseract OCR
# Windows: https://github.com/UB-Mannheim/tesseract/wiki
# Linux: sudo apt-get install tesseract-ocr tesseract-ocr-por
# macOS: brew install tesseract tesseract-lang
```

### Instalação das Dependências

```bash
# Clonar o repositório
git clone https://github.com/seu-usuario/processador-pdf-avancado.git
cd processador-pdf-avancado

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Instalar dependências principais
pip install opencv-python
pip install pytesseract
pip install google-generativeai
pip install python-dotenv
pip install PyMuPDF
pip install Pillow
pip install numpy

# Ou instalar todas de uma vez (se houver requirements.txt)
pip install -r requirements.txt
```

### Dependências Principais

```python
# Processamento de imagem e OCR
opencv-python>=4.8.0      # Processamento de imagem
pytesseract>=0.3.10       # OCR com Tesseract
Pillow>=10.0.0            # Manipulação de imagem
numpy>=1.24.0             # Arrays e operações matemáticas

# Processamento de PDF
PyMuPDF>=1.23.0          # Renderização de páginas PDF

# Inteligência Artificial
google-generativeai>=0.3.0  # Google Gemini API

# Utilitários
python-dotenv>=1.0.0      # Gerenciamento de variáveis de ambiente
```

### Configuração da API Gemini



1. **Obter API Key**:
   * Acesse [Google AI Studio](https://makersuite.google.com/app/apikey)
   * Crie uma nova API key
2. **Configurar Variáveis de Ambiente**:

   ```bash
   # Criar arquivo .env
   cp .env.example .env
   
   # Editar .env e adicionar:
   GEMINI_API_KEY=sua_api_key_aqui
   ```

### Verificação da Instalação

```bash
# Testar Tesseract
tesseract --version

# Testar o processador
python processador_pdf_avancado.py
```


## 📖 Guia de Uso

### Uso Básico (Interface Interativa)

```bash
# Executar o processador
python processador_pdf_avancado.py

# Seguir as instruções:
# 1. Selecionar PDF da lista
# 2. Escolher se usar IA (recomendado)
# 3. Definir limite de páginas (opcional)
```

### Uso Programático

#### Método 1: API Principal (Recomendado)

```python
from processors import AdvancedPDFProcessor

# Criar instância do processador
processor = AdvancedPDFProcessor()

# Processamento completo com IA
resultados = processor.processar_pdf(
    caminho_pdf="documento.pdf",
    usar_llm=True,
    max_paginas=10
)

# Processamento apenas OCR
resultados = processor.processar_pdf(
    caminho_pdf="documento.pdf",
    usar_llm=False
)
```

#### Método 2: Compatibilidade com Versão Anterior

```python
from processador_pdf_avancado import processar_pdf_avancado

# Funciona igual à versão anterior (usa internamente a nova arquitetura)
resultados = processar_pdf_avancado(
    caminho_pdf="documento.pdf",
    usar_llm=True,
    max_paginas=10
)
```

#### Método 3: Uso Modular (Avançado)

```python
from processors import PDFPageRenderer, StandardPageProcessor
from text_processors import TextProcessorFactory
from image_processors import ImageProcessorFactory
import fitz

# Configuração personalizada
renderer = PDFPageRenderer(resolution_factor=4.0)  # Resolução customizada
processor = StandardPageProcessor()

# Processar PDF página por página
with fitz.open("documento.pdf") as doc:
    for num_pagina, pagina in enumerate(doc, 1):
        resultado = processor.processar_pagina(pagina, num_pagina, len(doc))
        print(f"Página {num_pagina}: {resultado['confianca_consolidada']:.1f}%")
```

### Consolidação de Textos

```python
from processador_pdf_avancado import consolidar_textos_processados

# Consolidar todos os arquivos *_final.txt
arquivo_consolidado = consolidar_textos_processados()
print(f"Textos consolidados em: {arquivo_consolidado}")
```

### Arquivos Gerados

```
📁 Saída do Processamento:
├── avancado_pagina_1_original.png      # Imagem original
├── avancado_pagina_1_basica.png        # Imagem com filtros básicos
├── avancado_pagina_1_avancada.png      # Imagem com filtros avançados
├── avancado_pagina_1_textos_individuais.txt  # Textos das 3 versões
├── avancado_pagina_1_consolidado.txt   # Texto consolidado
├── avancado_pagina_1_final.txt         # Texto final (corrigido por IA)
├── avancado_pagina_1_descricao_visual.txt    # Análise visual (se aplicável)
├── avancado_textos_consolidados_completo.txt # Todos os resultados
└── avancado_textos_finais_limpo.txt    # Apenas textos finais
```


## 🏗️ Arquitetura do Sistema

### Arquitetura SOLID Refatorada

O sistema foi completamente refatorado seguindo os princípios SOLID, proporcionando maior modularidade, testabilidade e manutenibilidade.

```mermaid
graph TD
    A[PDF Input] --> B[AdvancedPDFProcessor]
    B --> C[PDFPageRenderer]
    C --> D[StandardPageProcessor]
    D --> E[ImageProcessorFactory]
    E --> F[OriginalImageProcessor]
    E --> G[BasicImageProcessor]
    E --> H[AdvancedImageProcessor]
    F --> I[TextProcessorFactory]
    G --> I
    H --> I
    I --> J[OCRTextExtractor]
    J --> K[MajorityVoteTextConsolidator]
    K --> L[GeminiLLMProcessor]
    L --> M[StandardFileManager]
    M --> N[Resultados Salvos]
```

### Componentes da Arquitetura SOLID

#### 1. **Interfaces (Contratos)**

```python
# interfaces.py - Define contratos para todos os componentes
IImageProcessor      # Processamento de imagem
ITextExtractor      # Extração de texto
ITextConsolidator   # Consolidação de textos
ILLMProcessor       # Processamento via IA
IFileManager        # Gerenciamento de arquivos
IPDFProcessor       # Processamento principal
IPageProcessor      # Processamento de páginas
```

#### 2. **Processadores de Imagem**

```python
# image_processors.py - Implementações especializadas
OriginalImageProcessor   # Conversão simples para escala de cinza
BasicImageProcessor     # Filtros básicos (bilateral, threshold)
AdvancedImageProcessor  # Filtros avançados (morfologia, unsharp)
ImageProcessorFactory   # Factory para criação de processadores
```

#### 3. **Processadores de Texto**

```python
# text_processors.py - Extração e consolidação
OCRTextExtractor           # OCR otimizado com Tesseract
MajorityVoteTextConsolidator # Consolidação por votação majoritária
GeminiLLMProcessor         # Correção e análise via Gemini
NullLLMProcessor          # Fallback quando IA não disponível
TextProcessorFactory      # Factory para processadores de texto
```

#### 4. **Gerenciamento de Arquivos**

```python
# file_managers.py - Operações de I/O
StandardFileManager    # Salvamento de imagens e textos
FileManagerFactory     # Factory para gerenciadores
```

#### 5. **Processadores Principais**

```python
# processors.py - Orquestração do fluxo
PDFPageRenderer        # Renderização de páginas em alta resolução
StandardPageProcessor  # Processamento completo de página
AdvancedPDFProcessor   # Coordenador principal do sistema
```

### Benefícios da Arquitetura SOLID

* **Single Responsibility**: Cada classe tem uma única responsabilidade
* **Open/Closed**: Extensível sem modificar código existente
* **Liskov Substitution**: Implementações intercambiáveis via interfaces
* **Interface Segregation**: Interfaces específicas e focadas
* **Dependency Inversion**: Dependências via abstrações, não implementações


## 🔧 Documentação Técnica

### Estrutura Modular SOLID

O sistema foi completamente refatorado em módulos especializados seguindo os princípios SOLID:

```python
# Estrutura de Arquivos
processar_pdf/
├── processador_pdf_avancado.py    # Módulo principal (compatibilidade)
├── processors.py                  # Processadores principais
├── interfaces.py                  # Contratos e interfaces
├── image_processors.py           # Processamento de imagem
├── text_processors.py            # Processamento de texto
├── file_managers.py              # Gerenciamento de arquivos
├── exceptions.py                 # Exceções customizadas
└── logging_config.py             # Configuração de logs
```

### Classes e Interfaces Principais

#### 1. **Interfaces (interfaces.py)**

```python
class IImageProcessor(ABC):
    """Interface para processadores de imagem"""
    @abstractmethod
    def processar_imagem(self, imagem: np.ndarray) -> np.ndarray:
        pass

class ITextExtractor(ABC):
    """Interface para extratores de texto"""
    @abstractmethod
    def extrair_texto(self, imagem: np.ndarray, versao: str) -> Tuple[str, float]:
        pass

class ITextConsolidator(ABC):
    """Interface para consolidadores de texto"""
    @abstractmethod
    def consolidar_textos(self, textos: Dict[str, str], confiancas: Dict[str, float]) -> Tuple[str, float]:
        pass

class ILLMProcessor(ABC):
    """Interface para processadores LLM"""
    @abstractmethod
    def corrigir_texto(self, texto: str) -> str:
        pass
    
    @abstractmethod
    def analisar_imagem(self, *imagens: np.ndarray) -> str:
        pass
```

#### 2. **Processadores de Imagem (image_processors.py)**

```python
class BasicImageProcessor(IImageProcessor):
    """Filtros básicos: bilateral, threshold adaptativo"""
    def processar_imagem(self, imagem: np.ndarray) -> np.ndarray:
        # Filtro bilateral para reduzir ruído
        imagem_filtrada = cv2.bilateralFilter(imagem_gray, 9, 75, 75)
        # Threshold adaptativo
        return cv2.adaptiveThreshold(imagem_filtrada, 255, 
                                   cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                   cv2.THRESH_BINARY, 11, 2)

class AdvancedImageProcessor(IImageProcessor):
    """Filtros avançados: morfologia, unsharp masking"""
    def processar_imagem(self, imagem: np.ndarray) -> np.ndarray:
        # Filtro bilateral + contraste + morfologia
        # Unsharp masking para realçar detalhes
        # Operações morfológicas (erosão/dilatação)
        pass

class ImageProcessorFactory:
    """Factory para criação de processadores de imagem"""
    @staticmethod
    def create_processor(processor_type: str) -> IImageProcessor:
        processors = {
            "original": OriginalImageProcessor(),
            "basic": BasicImageProcessor(),
            "advanced": AdvancedImageProcessor()
        }
        return processors.get(processor_type, OriginalImageProcessor())
```

#### 3. **Processadores de Texto (text_processors.py)**

```python
class OCRTextExtractor(ITextExtractor):
    """Extrator OCR otimizado com múltiplas configurações"""
    def extrair_texto(self, imagem: np.ndarray, versao: str) -> Tuple[str, float]:
        configs = [
            "--oem 3 --psm 6 -l por",  # Bloco uniforme
            "--oem 3 --psm 4 -l por",  # Coluna única
            "--oem 3 --psm 3 -l por"   # Página completa
        ]
        # Testa todas as configurações e retorna a melhor

class MajorityVoteTextConsolidator(ITextConsolidator):
    """Consolidação por votação majoritária"""
    def consolidar_textos(self, textos: Dict[str, str], 
                         confiancas: Dict[str, float]) -> Tuple[str, float]:
        # Algoritmo de votação palavra por palavra
        # Usa Counter para determinar palavra mais votada
        # Calcula confiança consolidada

class GeminiLLMProcessor(ILLMProcessor):
    """Processador LLM usando Google Gemini"""
    def corrigir_texto(self, texto: str) -> str:
        # Correção de texto via Gemini
    
    def analisar_imagem(self, *imagens: np.ndarray) -> str:
        # Análise visual quando OCR falha
```

#### 4. **Processadores Principais (processors.py)**

```python
class PDFPageRenderer:
    """Renderização de páginas em alta resolução"""
    def __init__(self, resolution_factor: float = 3.5):
        self.resolution_factor = resolution_factor
    
    def renderizar_pagina(self, pagina) -> np.ndarray:
        # Renderiza página com fator de resolução 3.5x

class StandardPageProcessor(IPageProcessor):
    """Processador completo de página"""
    def processar_pagina(self, pagina: Any, num_pagina: int, 
                        total_paginas: int) -> Dict[str, Any]:
        # Orquestra todo o fluxo de processamento de uma página
        # 1. Renderização
        # 2. Geração de 3 versões de imagem
        # 3. Extração OCR de todas as versões
        # 4. Consolidação de textos
        # 5. Correção via LLM (opcional)
        # 6. Salvamento de resultados

class AdvancedPDFProcessor(IPDFProcessor):
    """Processador principal do sistema"""
    def processar_pdf(self, caminho_pdf: str, usar_llm: bool = True, 
                     max_paginas: Optional[int] = None) -> Dict[int, Any]:
        # Coordena o processamento completo do PDF
```

### Algoritmos Implementados

#### 1. **Consolidação por Votação Majoritária**

```python
def consolidar_textos(self, textos: Dict[str, str], confiancas: Dict[str, float]):
    """
    Algoritmo:
    1. Identificar texto base (maior confiança)
    2. Para cada posição de palavra:
       a. Coletar candidatos de todas as versões
       b. Aplicar Counter para votação
       c. Selecionar palavra mais votada
    3. Calcular confiança consolidada (média ponderada)
    """
```

#### 2. **OCR Multi-Configuração**

```python
configs = [
    "--oem 3 --psm 6 -l por",  # Bloco uniforme de texto
    "--oem 3 --psm 4 -l por",  # Coluna única de texto  
    "--oem 3 --psm 3 -l por"   # Página completa automaticamente
]
# Critério: maior confiança + maior quantidade de texto
```

### Métricas e Qualidade

```python
# Métricas Calculadas
class MetricasQualidade:
    confianca_ocr: float        # 0-100% por versão
    confianca_consolidada: float # Média ponderada
    similaridade_textos: float   # SequenceMatcher ratio
    caracteres_extraidos: int    # Quantidade de texto
    tempo_processamento: float   # Segundos por página
```


## 📚 API e Funções

### Funções Principais

#### `processar_pdf_avancado(caminho_pdf, usar_llm=True, max_paginas=None)`

**Descrição**: Função principal para processamento completo de PDF

**Parâmetros**:

* `caminho_pdf` (str): Caminho para o arquivo PDF
* `usar_llm` (bool): Se deve usar correção via IA (padrão: True)
* `max_paginas` (int, opcional): Limitar número de páginas processadas

**Retorno**: Dict com resultados por página

**Exemplo**:

```python
resultados = processar_pdf_avancado(
    "documento.pdf", 
    usar_llm=True, 
    max_paginas=5
)

# Estrutura do retorno
{
    1: {
        'texto_v1': str,           # Texto versão original
        'texto_v2': str,           # Texto versão básica
        'texto_v3': str,           # Texto versão avançada
        'texto_consolidado': str,   # Texto consolidado
        'texto_final': str,        # Texto final (corrigido)
        'descricao_visual': str,   # Análise visual
        'confiancas': [float],     # Confiânças individuais
        'confianca_consolidada': float  # Confiança final
    },
    # ... outras páginas
}
```

#### `consolidar_textos_processados()`

**Descrição**: Consolida todos os arquivos `*_final.txt` em um único arquivo

**Uso**:

```python
from processar_pdf.processador_pdf_avancado import consolidar_textos_processados

# Processa todos os arquivos *_final.txt no diretório
consolidar_textos_processados()

# Gera: textos_consolidados.txt
```

#### `limpar_comentarios_llm(texto)`

**Descrição**: Remove comentários e metadados deixados pela IA

**Parâmetros**:

* `texto` (str): Texto com possíveis comentários LLM

**Retorno**: Texto limpo

### Funções Utilitárias

#### `configurar_gemini()`

**Descrição**: Configura e testa conexão com Google Gemini

**Retorno**: Modelo configurado ou None

#### `limpar_arquivos_avancado()`

**Descrição**: Remove arquivos temporários de processamentos anteriores

#### `imagem_para_base64(imagem_array)`

**Descrição**: Converte array numpy para base64 (uso interno)


## 💡 Exemplos Práticos

### Exemplo 1: Processamento Básico com Nova API

```python
#!/usr/bin/env python3
from processors import AdvancedPDFProcessor

def processar_documento_simples():
    """Exemplo básico usando a nova arquitetura SOLID"""
    
    # Criar processador
    processor = AdvancedPDFProcessor()
    
    # Processar PDF com IA
    resultados = processor.processar_pdf(
        caminho_pdf="contrato.pdf",
        usar_llm=True
    )
    
    # Exibir resultados
    for pagina, dados in resultados.items():
        print(f"\n=== PÁGINA {pagina} ===")
        print(f"Confiança: {dados['confianca_consolidada']:.1f}%")
        print(f"Texto: {dados['texto_final'][:200]}...")
        
        # Verificar se houve análise visual
        if dados.get('descricao_visual'):
            print(f"Análise visual disponível: {len(dados['descricao_visual'])} caracteres")

if __name__ == "__main__":
    processar_documento_simples()
```

### Exemplo 2: Processamento em Lote com Arquitetura SOLID

```python
#!/usr/bin/env python3
import glob
import os
from processors import AdvancedPDFProcessor
from file_managers import FileManagerFactory

def processar_lote_pdfs(diretorio="."):
    """Processa todos os PDFs usando a nova arquitetura"""
    
    # Criar instâncias dos processadores
    processor = AdvancedPDFProcessor()
    file_manager = FileManagerFactory.create_file_manager()
    
    pdfs = glob.glob(os.path.join(diretorio, "*.pdf"))
    
    for pdf in pdfs:
        print(f"\n🔄 Processando: {pdf}")
        
        try:
            resultados = processor.processar_pdf(
                caminho_pdf=pdf,
                usar_llm=True,
                max_paginas=10  # Limitar para teste
            )
            
            # Salvar resumo usando o file manager
            nome_base = os.path.splitext(pdf)[0]
            resumo_content = []
            
            for pagina, dados in resultados.items():
                resumo_content.append(f"PÁGINA {pagina}:")
                resumo_content.append(f"Confiança: {dados['confianca_consolidada']:.1f}%")
                resumo_content.append(f"Texto: {dados['texto_final']}")
                resumo_content.append("")  # Linha em branco
            
            file_manager.salvar_texto(
                "\n".join(resumo_content),
                f"{nome_base}_resumo.txt"
            )
            
            print(f"✅ Concluído: {nome_base}_resumo.txt")
            
        except Exception as e:
            print(f"❌ Erro em {pdf}: {e}")

if __name__ == "__main__":
    processar_lote_pdfs()
```

### Exemplo 3: Análise de Qualidade

```python
#!/usr/bin/env python3
from processador_pdf_avancado import processar_pdf_avancado
import statistics

def analisar_qualidade_documento(caminho_pdf):
    """Analisa a qualidade da extração de texto"""
    
    resultados = processar_pdf_avancado(
        caminho_pdf=caminho_pdf,
        usar_llm=True
    )
    
    # Coletar métricas
    confiancas = []
    tamanhos_texto = []
    
    for pagina, dados in resultados.items():
        confiancas.append(dados['confianca_consolidada'])
        tamanhos_texto.append(len(dados['texto_final']))
    
    # Calcular estatísticas
    print(f"\n📊 ANÁLISE DE QUALIDADE")
    print(f"Páginas processadas: {len(resultados)}")
    print(f"Confiança média: {statistics.mean(confiancas):.1f}%")
    print(f"Confiança mínima: {min(confiancas):.1f}%")
    print(f"Confiança máxima: {max(confiancas):.1f}%")
    print(f"Texto total extraído: {sum(tamanhos_texto)} caracteres")
    print(f"Média por página: {statistics.mean(tamanhos_texto):.0f} caracteres")
    
    # Identificar páginas problemáticas
    paginas_baixa_confianca = [
        pagina for pagina, dados in resultados.items()
        if dados['confianca_consolidada'] < 70
    ]
    
    if paginas_baixa_confianca:
        print(f"\n⚠️ Páginas com baixa confiança: {paginas_baixa_confianca}")
    else:
        print(f"\n✅ Todas as páginas com boa qualidade (>70%)")

if __name__ == "__main__":
    analisar_qualidade_documento("documento_teste.pdf")
```

### Exemplo 4: Integração com Sistema Existente

```python
#!/usr/bin/env python3
from processador_pdf_avancado import processar_pdf_avancado
import json
import datetime

class ProcessadorDocumentos:
    """Classe para integração com sistema existente"""
    
    def __init__(self, usar_ia=True, log_resultados=True):
        self.usar_ia = usar_ia
        self.log_resultados = log_resultados
        self.historico = []
    
    def processar_documento(self, caminho_pdf, metadados=None):
        """Processa documento e retorna resultado estruturado"""
        
        inicio = datetime.datetime.now()
        
        try:
            # Processar PDF
            resultados = processar_pdf_avancado(
                caminho_pdf=caminho_pdf,
                usar_llm=self.usar_ia
            )
            
            # Estruturar resultado
            resultado = {
                'arquivo': caminho_pdf,
                'timestamp': inicio.isoformat(),
                'sucesso': True,
                'paginas': len(resultados),
                'tempo_processamento': (datetime.datetime.now() - inicio).total_seconds(),
                'metadados': metadados or {},
                'conteudo': {}
            }
            
            # Extrair conteúdo
            for pagina, dados in resultados.items():
                resultado['conteudo'][f'pagina_{pagina}'] = {
                    'texto': dados['texto_final'],
                    'confianca': dados['confianca_consolidada'],
                    'tem_analise_visual': bool(dados['descricao_visual'])
                }
            
            # Log do resultado
            if self.log_resultados:
                self.historico.append(resultado)
            
            return resultado
            
        except Exception as e:
            # Resultado de erro
            resultado_erro = {
                'arquivo': caminho_pdf,
                'timestamp': inicio.isoformat(),
                'sucesso': False,
                'erro': str(e),
                'metadados': metadados or {}
            }
            
            if self.log_resultados:
                self.historico.append(resultado_erro)
            
            return resultado_erro
    
    def salvar_historico(self, arquivo_json="historico_processamento.json"):
        """Salva histórico de processamentos"""
        with open(arquivo_json, 'w', encoding='utf-8') as f:
            json.dump(self.historico, f, indent=2, ensure_ascii=False)

# Exemplo de uso
if __name__ == "__main__":
    processador = ProcessadorDocumentos(usar_ia=True)
    
    # Processar documento
    resultado = processador.processar_documento(
        "contrato.pdf",
        metadados={"tipo": "contrato", "cliente": "Empresa XYZ"}
    )
    
    # Exibir resultado
    if resultado['sucesso']:
        print(f"✅ Processado: {resultado['paginas']} páginas em {resultado['tempo_processamento']:.1f}s")
    else:
        print(f"❌ Erro: {resultado['erro']}")
    
    # Salvar histórico
    processador.salvar_historico()
```


## 🔧 Troubleshooting

### Problemas Comuns

#### 1. **Erro de Importação de Módulos**

**Erro**: `ModuleNotFoundError: No module named 'processors'`

**Solução**:

* Verifique se todos os arquivos estão no diretório correto
* Certifique-se de que `__init__.py` existe nos diretórios necessários
* Execute a partir do diretório raiz do projeto

#### 2. **Tesseract não encontrado**

**Erro**: `TesseractNotFoundError`

**Solução**:

```bash
# Windows
# Baixar e instalar: https://github.com/UB-Mannheim/tesseract/wiki
# Adicionar ao PATH: C:\Program Files\Tesseract-OCR

# Linux
sudo apt-get install tesseract-ocr tesseract-ocr-por

# macOS
brew install tesseract tesseract-lang

# Verificar instalação
tesseract --version
```

#### 3. **API Gemini não configurada**

**Erro**: `GEMINI_API_KEY não encontrada`

**Solução**:



1. Obter API key em [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Criar arquivo `.env`:

   ```
   GEMINI_API_KEY=sua_api_key_aqui
   ```
3. Verificar se o arquivo `.env` está no diretório correto
4. Use `NullLLMProcessor` se não precisar de IA:

   ```python
   from text_processors import TextProcessorFactory
   
   llm_processor = TextProcessorFactory.create_llm_processor('null')
   ```

#### 4. **Dependências não instaladas**

**Erro**: `ModuleNotFoundError`

**Solução**:

```bash
# Instalar dependências específicas
pip install opencv-python
pip install pytesseract
pip install google-generativeai
pip install python-dotenv
pip install PyMuPDF
pip install Pillow

# Ou instalar todas de uma vez
pip install -r requirements.txt
```

#### 5. **Erro de Interface não implementada**

**Erro**: `TypeError: Can't instantiate abstract class`

**Solução**:

* Use as factories para criar instâncias:

```python
from image_processors import ImageProcessorFactory
from text_processors import TextProcessorFactory

processor = ImageProcessorFactory.create_processor('advanced')
llm_processor = TextProcessorFactory.create_llm_processor('gemini')
```

#### 6. **Erro de memória com PDFs grandes**

**Erro**: `MemoryError` ou `OutOfMemoryError`

**Solução**:

```python
# Use StandardPageProcessor para processamento página por página
from processors import StandardPageProcessor
import gc

processor = StandardPageProcessor()
# Processar com limite de páginas
resultados = processar_pdf_avancado(
    "documento_grande.pdf",
    max_paginas=10  # Processar em lotes
)

# Configure garbage collection
gc.collect()  # Após processar cada página
```

#### 7. **Qualidade baixa de OCR**

**Problema**: Confiança < 50%

**Soluções**:



1. **Use AdvancedImageProcessor para melhor pré-processamento**:

   ```python
   from image_processors import ImageProcessorFactory
   
   # Teste diferentes tipos
   processor = ImageProcessorFactory.create_processor('original')  # Sem filtros
   processor = ImageProcessorFactory.create_processor('basic')     # Filtros básicos
   processor = ImageProcessorFactory.create_processor('advanced')  # Filtros avançados
   ```
2. **Usar análise visual (IA)**:

   ```python
   resultados = processar_pdf_avancado(
       "documento.pdf",
       usar_llm=True  # Ativar análise visual
   )
   ```
3. **Use MajorityVoteTextConsolidator para melhor consolidação**:

   ```python
   from text_processors import TextProcessorFactory
   
   consolidator = TextProcessorFactory.create_consolidator('majority_vote')
   ```

### Logs e Debugging

#### Ativar Logs Detalhados

```python
import logging

# Configurar logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Executar processamento
resultados = processar_pdf_avancado("documento.pdf")
```

#### Verificar Arquivos Intermediários

```bash
# Arquivos gerados durante o processamento
ls -la avancado_pagina_*

# Verificar imagens processadas
# avancado_pagina_1_original.png
# avancado_pagina_1_basica.png
# avancado_pagina_1_avancada.png

# Verificar textos extraídos
cat avancado_pagina_1_textos_individuais.txt
```

### Performance e Otimização

#### Melhorar Performance

```python
# 1. Desativar IA para processamento rápido
resultados = processar_pdf_avancado(
    "documento.pdf",
    usar_llm=False  # Mais rápido
)

# 2. Limitar páginas
resultados = processar_pdf_avancado(
    "documento.pdf",
    max_paginas=5  # Processar apenas 5 páginas
)

# 3. Processar em paralelo (para múltiplos PDFs)
from concurrent.futures import ThreadPoolExecutor

def processar_pdf_wrapper(pdf):
    return processar_pdf_avancado(pdf, usar_llm=False)

with ThreadPoolExecutor(max_workers=4) as executor:
    resultados = list(executor.map(processar_pdf_wrapper, lista_pdfs))
```


## 🤝 Contribuição

### Como Contribuir



1. **Fork do repositório**
2. **Criar branch para feature**: `git checkout -b feature/nova-funcionalidade`
3. **Commit das mudanças**: `git commit -m 'Adicionar nova funcionalidade'`
4. **Push para branch**: `git push origin feature/nova-funcionalidade`
5. **Abrir Pull Request**

### Diretrizes de Desenvolvimento

#### Estrutura de Código

```python
# Padrão de documentação
def nova_funcao(parametro1: str, parametro2: int = 10) -> dict:
    """
    Descrição da função
    
    Args:
        parametro1: Descrição do parâmetro
        parametro2: Descrição do parâmetro (padrão: 10)
    
    Returns:
        Dict com resultado da operação
    
    Raises:
        ValueError: Quando parâmetro inválido
    
    Example:
        >>> resultado = nova_funcao("teste", 20)
        >>> print(resultado)
        {'status': 'sucesso'}
    """
    pass
```

#### Testes

```python
# Criar testes em test_processador.py
import unittest
from processador_pdf_avancado import processar_pdf_avancado

class TestProcessadorPDF(unittest.TestCase):
    
    def test_processar_pdf_basico(self):
        """Testa processamento básico"""
        resultado = processar_pdf_avancado(
            "test_files/documento_teste.pdf",
            usar_llm=False,
            max_paginas=1
        )
        
        self.assertIsInstance(resultado, dict)
        self.assertIn(1, resultado)
        self.assertIn('texto_final', resultado[1])
    
    def test_configurar_gemini(self):
        """Testa configuração do Gemini"""
        from processador_pdf_avancado import configurar_gemini
        
        # Deve retornar modelo ou None
        modelo = configurar_gemini()
        self.assertTrue(modelo is None or hasattr(modelo, 'generate_content'))

if __name__ == '__main__':
    unittest.main()
```

#### Executar Testes

```bash
# Executar todos os testes
python -m pytest

# Executar testes específicos
python -m pytest test_processador.py::TestProcessadorPDF::test_processar_pdf_basico

# Executar com cobertura
pip install pytest-cov
python -m pytest --cov=processador_pdf_avancado
```

### Roadmap de Desenvolvimento

#### Versão 2.1 (Próxima)

- [ ] Suporte a múltiplos idiomas
- [ ] Interface web (Flask/FastAPI)
- [ ] Cache de resultados
- [ ] Processamento em paralelo

#### Versão 2.2

- [ ] Suporte a outros formatos (DOCX, TIFF)
- [ ] API REST completa
- [ ] Dashboard de monitoramento
- [ ] Integração com bancos de dados

#### Versão 3.0

- [ ] Machine Learning personalizado
- [ ] Processamento distribuído
- [ ] Interface gráfica (GUI)
- [ ] Plugins e extensões


## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.


## 👨‍💻 Autor

**Hailton David Lemos**

* 📧 Email: hailton.david@gmail.com
* 🐙 GitHub: [@](https://github.com/seu-usuario)hailtonDavid
* 💼 LinkedIn: <https://www.linkedin.com/in/hailton-david-lemos-6a761421/>

## 🙏 Agradecimentos

* **Google Gemini**: Pela API de IA generativa
* **Tesseract OCR**: Pelo motor de OCR open source
* **OpenCV**: Pelas ferramentas de processamento de imagem
* **PyMuPDF**: Pela biblioteca de manipulação de PDF
* **Comunidade Python**: Pelo ecossistema incrível


## 📊 Status do Projeto

 ![Status](https://img.shields.io/badge/Status-Ativo-green.svg)
 ![Versão](https://img.shields.io/badge/Vers%C3%A3o-2.0-blue.svg)
 ![Testes](https://img.shields.io/badge/Testes-Passando-green.svg)
 ![Cobertura](https://img.shields.io/badge/Cobertura-85%25-yellow.svg)

**Última atualização**: Setembro 2025


*Hailton David Lemos*

hailton.david@gmail.com