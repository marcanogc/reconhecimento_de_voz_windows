
#!/usr/bin/env python3
import os
from dotenv import load_dotenv

from speech_helper import (
    falar, carregar_comandos, escutar, resolver_comando, executar
)

def banner():
    print("""
=============================================
  Assistente de Voz (Portugues - Windows)
=============================================
Diga algo como:
  - "abrir navegador"
  - "abrir word"
  - "abrir explorador"
Diga "sair" para encerrar.
""")

def main():
    load_dotenv()
    comandos_path = os.path.join(os.path.dirname(__file__), '..', 'assets', 'commands.json')
    comandos = carregar_comandos(os.path.abspath(comandos_path))
    banner()
    falar("Assistente de voz iniciado. Diga um comando.")
    mic_index = os.getenv('MICROPHONE_INDEX')
    mic_index = int(mic_index) if mic_index else None
    while True:
        texto = escutar(mic_index=mic_index)
        if not texto:
            continue
        if texto and texto.lower().strip() in ("sair", "fechar", "encerrar"):
            falar("Encerrando. Ate logo!")
            print("Encerrando.")
            break
        nome_cmd = resolver_comando(texto, comandos)
        if not nome_cmd:
            falar("Nao reconheci esse comando. Tente novamente.")
            print("Comando nao reconhecido.")
            continue
        ok = executar(nome_cmd, comandos)
        if ok:
            falar(f"Abrindo {nome_cmd}.")
            print(f"Comando '{nome_cmd}' executado.")
        else:
            falar("Nao consegui abrir o programa. Verifique o caminho.")
            print("Falha ao executar o comando.")

if __name__ == "__main__":
    main()
