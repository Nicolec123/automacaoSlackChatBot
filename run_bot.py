#!/usr/bin/env python3
"""
Script auxiliar para executar o bot do Slack
Verifica se as configurações estão corretas antes de iniciar
"""

import os
import sys

def check_config():
    """Verifica se as configurações necessárias estão presentes"""
    errors = []
    warnings = []
    
    # Verificar tokens do Slack
    try:
        import config
        slack_bot_token = getattr(config, "SLACK_BOT_TOKEN", None)
        slack_app_token = getattr(config, "SLACK_APP_TOKEN", None)
    except ImportError:
        slack_bot_token = os.environ.get("SLACK_BOT_TOKEN")
        slack_app_token = os.environ.get("SLACK_APP_TOKEN")
    
    if not slack_bot_token:
        errors.append("SLACK_BOT_TOKEN não encontrado (configure em config.py ou variável de ambiente)")
    elif not slack_bot_token.startswith("xoxb-"):
        warnings.append("SLACK_BOT_TOKEN parece estar incorreto (deve começar com 'xoxb-')")
    
    if not slack_app_token:
        errors.append("SLACK_APP_TOKEN não encontrado (configure em config.py ou variável de ambiente)")
    elif not slack_app_token.startswith("xapp-"):
        warnings.append("SLACK_APP_TOKEN parece estar incorreto (deve começar com 'xapp-')")
    
    # Verificar configurações de email
    try:
        import config
        email_from = getattr(config, "EMAIL_FROM", None)
        email_password = getattr(config, "EMAIL_PASSWORD", None)
        email_to = getattr(config, "EMAIL_TO", None)
    except ImportError:
        email_from = os.environ.get("EMAIL_FROM")
        email_password = os.environ.get("EMAIL_PASSWORD")
        email_to = os.environ.get("EMAIL_TO")
    
    if not email_from:
        warnings.append("EMAIL_FROM não configurado (emails não serão enviados)")
    if not email_password:
        warnings.append("EMAIL_PASSWORD não configurado (emails não serão enviados)")
    if not email_to:
        warnings.append("EMAIL_TO não configurado (emails não serão enviados)")
    
    # Verificar configuração do Gemini
    try:
        import config
        gemini_api_key = getattr(config, "GEMINI_API_KEY", None)
    except ImportError:
        gemini_api_key = os.environ.get("GEMINI_API_KEY")
    
    if not gemini_api_key:
        warnings.append("GEMINI_API_KEY não configurado (respostas padrão serão usadas)")
    elif not gemini_api_key.startswith("AIza"):
        warnings.append("GEMINI_API_KEY parece estar incorreto (deve começar com 'AIza')")
    else:
        print("✅ Google Gemini configurado!")
    
    # Exibir resultados
    if errors:
        print("❌ ERROS ENCONTRADOS:")
        for error in errors:
            print(f"   • {error}")
        print()
        return False
    
    if warnings:
        print("⚠️  AVISOS:")
        for warning in warnings:
            print(f"   • {warning}")
        print()
    
    print("✅ Configurações básicas OK!")
    return True

if __name__ == "__main__":
    print("🔍 Verificando configurações...\n")
    
    if not check_config():
        print("Por favor, corrija os erros antes de continuar.")
        sys.exit(1)
    
    print("🚀 Iniciando bot do Slack...\n")
    print("-" * 50)
    
    # Importar e executar o bot
    try:
        import slack_bot
        from slack_bolt.adapter.socket_mode import SocketModeHandler
        
        # Obter token do app
        try:
            import config
            slack_app_token = os.environ.get("SLACK_APP_TOKEN") or getattr(config, "SLACK_APP_TOKEN", None)
        except ImportError:
            slack_app_token = os.environ.get("SLACK_APP_TOKEN")
        
        if not slack_app_token:
            print("❌ SLACK_APP_TOKEN não encontrado!")
            sys.exit(1)
        
        handler = SocketModeHandler(slack_bot.app, slack_app_token)
        handler.start()
    except KeyboardInterrupt:
        print("\n\n👋 Bot encerrado pelo usuário.")
    except Exception as e:
        print(f"\n❌ Erro ao iniciar bot: {e}")
        sys.exit(1)

