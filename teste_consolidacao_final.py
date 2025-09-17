#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de teste para verificar a funcionalidade de consolidação
e limpeza de comentários LLM implementada no processador_pdf_avancado.py
"""

import os
from processador_pdf_avancado import consolidar_textos_processados, limpar_arquivos_finais

def main():
    print("🧪 TESTE DE CONSOLIDAÇÃO E LIMPEZA")
    print("=" * 40)
    
    # Verificar se existem arquivos para processar
    import glob
    arquivos_finais = glob.glob("avancado_pagina_*_final.txt")
    
    if not arquivos_finais:
        print("❌ Nenhum arquivo final encontrado!")
        print("   Execute primeiro o processador_pdf_avancado.py")
        return
    
    print(f"📄 Encontrados {len(arquivos_finais)} arquivos finais")
    
    # Testar limpeza de comentários LLM
    print("\n🧹 Testando limpeza de comentários LLM...")
    limpar_arquivos_finais()
    
    # Testar consolidação
    print("\n📋 Testando consolidação de textos...")
    arquivo_consolidado = consolidar_textos_processados()
    
    # Verificar se o arquivo foi criado
    if os.path.exists(arquivo_consolidado):
        with open(arquivo_consolidado, 'r', encoding='utf-8') as f:
            conteudo = f.read()
            
        print(f"\n✅ Arquivo consolidado criado com sucesso!")
        print(f"📊 Tamanho: {len(conteudo)} caracteres")
        print(f"📄 Linhas: {len(conteudo.splitlines())} linhas")
        
        # Verificar se não há comentários LLM no arquivo final
        comentarios_llm = [
            'com certeza', 'segue o texto', 'texto corrigido:',
            'como especialista', 'realizei os ajustes'
        ]
        
        conteudo_lower = conteudo.lower()
        comentarios_encontrados = [c for c in comentarios_llm if c in conteudo_lower]
        
        if comentarios_encontrados:
            print(f"⚠️ Ainda há comentários LLM: {comentarios_encontrados}")
        else:
            print("✅ Nenhum comentário LLM encontrado no arquivo final!")
            
    else:
        print("❌ Erro: Arquivo consolidado não foi criado")
    
    print("\n🎉 Teste concluído!")

if __name__ == "__main__":
    main()