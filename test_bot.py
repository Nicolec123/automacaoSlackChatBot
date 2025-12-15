#!/usr/bin/env python3
"""
Script de teste para verificar se tudo está configurado corretamente
"""

import sys
import os

print("🔍 Verificando configuração do bot...\n")

# Verificar Python
print(f"✅ Python: {sys.version}")

# Verificar se config.py existe
try:
    import config
    print("✅ Arquivo config.py encontrado")
except ImportError:
    print("❌ Arquivo config.py não encontrado!")
    print("   Copie config.py.example para config.py e configure")
    sys.exit(1)

# Verificar tokens
print("\n📋 Verificando tokens...")

try:
    bot_token = getattr(config, "SLACK_BOT_TOKEN", None)
    app_token = getattr(config, "SLACK_APP_TOKEN", None)
    
    if bot_token:
        if bot_token.startswith("xoxb-"):
            print(f"✅ SLACK_BOT_TOKEN: {bot_token[:20]}... (válido)")
        else:
            print(f"❌ SLACK_BOT_TOKEN: Formato inválido (deve começar com 'xoxb-')")
    else:
        print("❌ SLACK_BOT_TOKEN: Não configurado")
    
    if app_token:
        if app_token.startswith("xapp-"):
            print(f"✅ SLACK_APP_TOKEN: {app_token[:20]}... (válido)")
        else:
            print(f"❌ SLACK_APP_TOKEN: Formato inválido (deve começar com 'xapp-')")
    else:
        print("❌ SLACK_APP_TOKEN: Não configurado")
        
except Exception as e:
    print(f"❌ Erro ao verificar tokens: {e}")

# Verificar dependências
print("\n📦 Verificando dependências...")

dependencies = [
    "slack_bolt",
    "slack_sdk",
    "google.generativeai"
]

for dep in dependencies:
    try:
        if dep == "google.generativeai":
            import google.generativeai as genai
            print(f"✅ {dep}: instalado")
        else:
            __import__(dep)
            print(f"✅ {dep}: instalado")
    except ImportError:
        print(f"❌ {dep}: NÃO instalado")
        print(f"   Execute: pip install {dep.replace('.', '-')}")

# Verificar Gemini
print("\n🤖 Verificando Google Gemini...")
try:
    gemini_key = getattr(config, "GEMINI_API_KEY", None)
    if gemini_key:
        print(f"✅ GEMINI_API_KEY: {gemini_key[:20]}... (configurado)")
    else:
        print("⚠️  GEMINI_API_KEY: Não configurado (opcional)")
except:
    print("⚠️  GEMINI_API_KEY: Não configurado (opcional)")

print("\n" + "="*50)
print("✅ Verificação concluída!")
print("\n💡 Para executar o bot, use:")
print("   python slack_bot.py")
print("="*50)

