#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Processador PDF Avançado - Três versões de imagem + Consolidação inteligente + Descrição visual LLM
Versão com processamento triplo de imagens e análise visual via LLM
Autor: Hailton David Lemos
Versão: 2.0
Data: 2025
"""

import base64
import glob
import os
import traceback
from io import BytesIO

import cv2
import google.generativeai as genai
import pytesseract
from dotenv import load_dotenv
from PIL import Image

# Imports condicionais removidos para evitar dependência circular

# Carregar variáveis de ambiente
load_dotenv()

# Configurar logger
try:
    from logging_config import pdf_logger

    logger = pdf_logger.get_logger()
except ImportError:
    import logging

    logger = logging.getLogger(__name__)


def configurar_gemini():
    """
    Configura a API do Gemini
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ GEMINI_API_KEY não encontrada no arquivo .env")
        return None

    genai.configure(api_key=api_key)

    # Tentar diferentes modelos disponíveis
    modelos_disponiveis = [
        "gemini-2.5-pro",
        "gemini-2.5-flash",
        "gemini-1.5-flash",
        "gemini-1.5-pro",
        "gemini-pro",
    ]

    for modelo_nome in modelos_disponiveis:
        try:
            model = genai.GenerativeModel(modelo_nome)
            print(f"✅ Gemini configurado com sucesso ({modelo_nome})")
            return model
        except Exception as e:
            print(f"⚠️ Modelo {modelo_nome} não disponível: {e}")
            continue

    print("❌ Nenhum modelo Gemini disponível")
    return None


def extrair_texto_com_ocr_otimizado(imagem, nome_versao=""):
    """
    Extrai texto da imagem usando Tesseract OCR com configurações otimizadas
    """
    configs = [
        "--oem 3 --psm 6 -l por",  # Padrão
        "--oem 3 --psm 4 -l por",  # Coluna única
        "--oem 3 --psm 3 -l por",  # Página completa
    ]

    melhor_texto = ""
    melhor_confianca = 0

    for config in configs:
        try:
            data = pytesseract.image_to_data(
                imagem, config=config, output_type=pytesseract.Output.DICT
            )
            confidences = [int(conf) for conf in data["conf"] if int(conf) > 0]

            if confidences:
                avg_confidence = sum(confidences) / len(confidences)
                texto = pytesseract.image_to_string(imagem, config=config)

                if avg_confidence > melhor_confianca and len(texto.strip()) > len(
                    melhor_texto.strip()
                ):
                    melhor_confianca = avg_confidence
                    melhor_texto = texto

        except Exception as e:
            logger.warning(f"Erro ao processar versão {nome_versao}: {e}")
            continue

    print(f"📊 {nome_versao} - Confiança OCR: {melhor_confianca:.1f}%")
    return melhor_texto.strip(), melhor_confianca


def imagem_para_base64(imagem_array):
    """
    Converte imagem numpy array para base64
    """
    # Converter para PIL Image
    if len(imagem_array.shape) == 3:
        pil_image = Image.fromarray(imagem_array)
    else:
        pil_image = Image.fromarray(imagem_array)

    # Converter para base64
    buffer = BytesIO()
    pil_image.save(buffer, format="PNG")
    img_base64 = base64.b64encode(buffer.getvalue()).decode()

    return img_base64


def descrever_imagem_com_llm(
    imagem_original, imagem_basica, imagem_avancada, modelo_gemini
):
    """
    Usa LLM para descrever as imagens quando OCR falha
    """
    if not modelo_gemini:
        return "Descrição visual não disponível (LLM não configurado)"

    try:
        # Converter imagens para base64
        img1_b64 = imagem_para_base64(imagem_original)
        img2_b64 = imagem_para_base64(imagem_basica)
        img3_b64 = imagem_para_base64(imagem_avancada)

        prompt = """
Você está analisando três versões da mesma página de documento:
1. Imagem original
2. Imagem com filtros básicos
3. Imagem com filtros avançados

Sua tarefa é:
1. Descrever o conteúdo visual do documento
2. Identificar se há texto legível em alguma das versões
3. Transcrever qualquer texto que conseguir ler
4. Descrever elementos visuais (tabelas, gráficos, assinaturas, etc.)
5. Indicar qual versão da imagem tem melhor qualidade visual

Forneça uma análise detalhada do documento.
"""

        # Preparar as imagens para o modelo
        images = [
            {"mime_type": "image/png", "data": img1_b64},
            {"mime_type": "image/png", "data": img2_b64},
            {"mime_type": "image/png", "data": img3_b64},
        ]

        print("🤖 Enviando imagens para análise visual via LLM...")
        response = modelo_gemini.generate_content([prompt] + images)

        if response and response.text:
            print("✅ Descrição visual obtida via LLM")
            return response.text.strip()
        else:
            return "Erro na análise visual via LLM"

    except Exception as e:
        print(f"❌ Erro na descrição visual: {e}")
        return f"Erro na análise visual: {str(e)}"


def corrigir_texto_com_gemini(texto_consolidado, modelo_gemini):
    """
    Corrige o texto consolidado usando Gemini LLM
    """
    if not modelo_gemini or not texto_consolidado.strip():
        return texto_consolidado

    prompt = f"""
Você é um especialista em correção de textos extraídos via OCR de documentos jurídicos brasileiros.

Este texto foi consolidado a partir de múltiplas extrações OCR e pode conter erros típicos como:
- Caracteres mal reconhecidos
- Palavras quebradas ou juntas incorretamente
- Números de processo mal formatados
- Nomes próprios com erros
- Pontuação incorreta

Regras para correção:
1. Mantenha o significado original
2. Corrija apenas erros óbvios de OCR
3. Preserve números de processo, CPF, CNPJ exatamente como devem ser
4. Mantenha a estrutura e formatação do texto
5. Não adicione informações que não estejam no texto original

Texto consolidado para correção:

{texto_consolidado}

Texto corrigido:"""

    try:
        print("🤖 Enviando texto consolidado para correção via Gemini...")
        response = modelo_gemini.generate_content(prompt)
        texto_corrigido = response.text.strip()

        if (
            len(texto_corrigido) > 0
            and len(texto_corrigido) < len(texto_consolidado) * 3
        ):
            print(
                f"✅ Texto consolidado corrigido via LLM ({len(texto_corrigido)} caracteres)"
            )
            return texto_corrigido
        else:
            print("⚠️ Resposta do LLM inválida, mantendo texto consolidado")
            return texto_consolidado

    except Exception as e:
        print(f"❌ Erro na correção via LLM: {e}")
        return texto_consolidado


def salvar_versoes_imagem(versoes_imagem, nome_base, imagem_original):
    """
    Salva as três versões da imagem em arquivos PNG.

    Args:
        versoes_imagem: Dicionário com as versões da imagem
        nome_base: Nome base para os arquivos
        imagem_original: Imagem original para salvar
    """
    cv2.imwrite(
        f"{nome_base}_original.png",
        cv2.cvtColor(imagem_original, cv2.COLOR_RGB2BGR),
    )
    cv2.imwrite(f"{nome_base}_basica.png", versoes_imagem["v2"])
    cv2.imwrite(f"{nome_base}_avancada.png", versoes_imagem["v3"])

    print(f"💾 Três versões salvas: {nome_base}_*.png")


def extrair_numero_pagina(nome_arquivo):
    """Extrai o número da página do nome do arquivo"""
    import re
    match = re.search(r'pagina_?(\d+)', nome_arquivo)
    if match:
        return int(match.group(1))
    return 0


def limpar_comentarios_llm(texto):
    """Remove comentários desnecessários do LLM do texto"""
    linhas = texto.split('\n')
    linhas_limpas = []
    
    for linha in linhas:
        linha_lower = linha.lower().strip()
        # Pular linhas com comentários típicos do LLM
        if any(frase in linha_lower for frase in [
            'com certeza', 'segue o texto', 'texto corrigido:', 
            '**texto corrigido:**', 'claro!', 'vou', 'implementar',
            'como especialista', 'realizei os ajustes', 'seguindo as regras'
        ]):
            continue
        # Manter apenas linhas com conteúdo útil
        if linha.strip():
            linhas_limpas.append(linha)
    
    return '\n'.join(linhas_limpas)


def limpar_arquivos_finais():
    """Remove comentários LLM dos arquivos finais"""
    arquivos_finais = glob.glob("avancado_pagina_*_final.txt")
    print(f"🧹 Limpando comentários LLM de {len(arquivos_finais)} arquivos...")
    
    for arquivo in arquivos_finais:
        try:
            with open(arquivo, 'r', encoding='utf-8') as f:
                conteudo = f.read()
            
            conteudo_limpo = limpar_comentarios_llm(conteudo)
            
            if conteudo_limpo != conteudo:
                with open(arquivo, 'w', encoding='utf-8') as f:
                    f.write(conteudo_limpo)
                print(f"✅ Limpo: {arquivo}")
        except Exception as e:
            print(f"❌ Erro ao limpar {arquivo}: {e}")


def consolidar_textos_processados():
    """Consolida todos os textos processados em um único arquivo"""
    from collections import defaultdict
    
    print("🔄 Consolidando textos em arquivo único...")
    
    # Primeiro, limpar comentários LLM dos arquivos originais
    limpar_arquivos_finais()
    
    # Dicionários para organizar os textos por página
    textos_por_pagina = defaultdict(list)
    
    # Processar arquivos de texto final (corrigidos)
    arquivos_finais = glob.glob("avancado_pagina_*_final.txt")
    print(f"📄 Encontrados {len(arquivos_finais)} arquivos finais")
    
    for arquivo in arquivos_finais:
        pagina = extrair_numero_pagina(arquivo)
        
        try:
            with open(arquivo, 'r', encoding='utf-8') as f:
                conteudo = f.read().strip()
                if conteudo:
                    textos_por_pagina[pagina].append({
                        'conteudo': conteudo,
                        'arquivo': arquivo
                    })
        except Exception as e:
            print(f"❌ Erro ao ler {arquivo}: {e}")
    
    # Criar arquivo consolidado
    nome_arquivo_consolidado = "textos_consolidados.txt"
    
    with open(nome_arquivo_consolidado, 'w', encoding='utf-8') as f:
        f.write("TEXTOS CONSOLIDADOS - PROCESSAMENTO PDF AVANÇADO\n")
        f.write("=" * 50 + "\n\n")
        
        # Obter todas as páginas processadas
        todas_paginas = sorted(textos_por_pagina.keys())
        
        for pagina in todas_paginas:
            f.write(f"PÁGINA {pagina}\n")
            f.write("-" * 20 + "\n\n")
            
            # Escrever textos da página
            for texto in textos_por_pagina[pagina]:
                f.write(f"{texto['conteudo']}\n\n")
            
            f.write("\n")
        
        # Resumo final
        f.write("\n" + "=" * 50 + "\n")
        f.write("RESUMO\n")
        f.write("=" * 50 + "\n")
        f.write(f"Total de páginas processadas: {len(todas_paginas)}\n")
        f.write(f"Total de arquivos processados: {len(arquivos_finais)}\n")
        
        # Estatísticas por página
        for pagina in todas_paginas:
            num_textos = len(textos_por_pagina.get(pagina, []))
            f.write(f"Página {pagina}: {num_textos} texto(s) consolidado(s)\n")
    
    print(f"✅ Arquivo consolidado criado: {nome_arquivo_consolidado}")
    print(f"📊 Páginas processadas: {len(todas_paginas)}")
    print(f"📝 Arquivos consolidados: {len(arquivos_finais)}")
    
    return nome_arquivo_consolidado


def processar_pdf_avancado(caminho_pdf, usar_llm=True, max_paginas=None):
    """
    Processa PDF com três versões de imagem e consolidação inteligente.
    Função principal que utiliza a arquitetura SOLID refatorada.

    Args:
        caminho_pdf: Caminho para o arquivo PDF
        usar_llm: Se deve usar LLM para correção de texto
        max_paginas: Limite máximo de páginas a processar

    Returns:
        dict: Resultados do processamento por página
    """
    # Usar o novo processador SOLID - import local para evitar dependência circular
    from processors import AdvancedPDFProcessor

    processor = AdvancedPDFProcessor()
    return processor.processar_pdf(caminho_pdf, usar_llm, max_paginas)


# Manter funções antigas para compatibilidade com código legado
def limpar_arquivos_avancado():
    """
    Remove arquivos antigos do processamento avançado
    """
    padroes = [
        "avancado_pagina_*.png",
        "avancado_pagina_*.txt",
        "avancado_textos_*.txt",
    ]

    arquivos_removidos = 0
    for padrao in padroes:
        for arquivo in glob.glob(padrao):
            try:
                os.remove(arquivo)
                arquivos_removidos += 1
            except OSError as e:
                logger.debug(f"Não foi possível remover arquivo {arquivo}: {e}")

    if arquivos_removidos > 0:
        print(f"🧹 {arquivos_removidos} arquivos antigos removidos")


def main():
    """
    Função principal
    """
    print("🚀 PROCESSADOR PDF AVANÇADO")
    print("Três versões de imagem + Consolidação inteligente + Análise visual LLM")
    print("=" * 70)

    # Listar PDFs disponíveis
    pdfs = glob.glob("*.pdf")
    if not pdfs:
        print("❌ Nenhum arquivo PDF encontrado no diretório atual")
        return

    print("\n📁 PDFs disponíveis:")
    for i, pdf in enumerate(pdfs, 1):
        print(f"   {i}. {pdf}")

    # Seleção do PDF
    try:
        escolha = input("\n🔢 Digite o número do PDF (ou nome completo): ").strip()

        if escolha.isdigit():
            idx = int(escolha) - 1
            if 0 <= idx < len(pdfs):
                pdf_selecionado = pdfs[idx]
            else:
                print("❌ Número inválido")
                return
        else:
            if escolha in pdfs:
                pdf_selecionado = escolha
            else:
                print("❌ PDF não encontrado")
                return
    except KeyboardInterrupt:
        print("\n👋 Operação cancelada")
        return

    # Configurações
    usar_llm = input(
        "\n🤖 Usar correção e análise visual LLM? (s/N): "
    ).strip().lower() in ["s", "sim", "y", "yes"]

    try:
        max_paginas_input = input(
            "\n📄 Limitar número de páginas (Enter para todas): "
        ).strip()
        max_paginas = int(max_paginas_input) if max_paginas_input else None
    except ValueError:
        max_paginas = None

    # Limpar arquivos antigos
    limpar_arquivos_avancado()

    # Processar PDF
    try:
        processar_pdf_avancado(pdf_selecionado, usar_llm, max_paginas)

        print("\n🎉 Sucesso! Arquivos gerados:")
        print("\n📊 Melhorias implementadas:")
        print("✅ Três versões de cada imagem (original, básica, avançada)")
        print("✅ Extração OCR otimizada de todas as versões")
        print("✅ Consolidação inteligente dos textos")
        print("✅ Correção via LLM (Gemini)")
        print("✅ Análise visual quando OCR falha")
        print("✅ Resolução 3.5x para máxima qualidade")
        
        # Consolidar textos em arquivo único
        print("\n🔄 Iniciando consolidação de textos...")
        arquivo_consolidado = consolidar_textos_processados()
        print(f"✅ Consolidação concluída: {arquivo_consolidado}")

    except Exception as e:
        print(f"\n❌ Erro durante o processamento: {e}")
        traceback.print_exc()


if __name__ == "__main__":
    main()
