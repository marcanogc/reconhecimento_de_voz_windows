
import os
import json
import subprocess
import re
from typing import Optional, Dict, Any

import speech_recognition as sr
import pyttsx3

VOICE_LANG = os.getenv("VOICE_LANG", "pt-BR")

def falar(texto: str):
    engine = pyttsx3.init()
    # tenta voz pt se disponível
    try:
        for v in engine.getProperty('voices'):
            name = v.name.lower()
            lang = ''.join(getattr(v, 'languages', [])).lower()
            if 'portugu' in name or 'pt' in lang:
                engine.setProperty('voice', v.id)
                break
    except Exception:
        pass
    engine.setProperty('rate', 185)
    engine.say(texto)
    engine.runAndWait()

def carregar_comandos(path_json: str) -> Dict[str, Any]:
    with open(path_json, 'r', encoding='utf-8') as f:
        return json.load(f)

def normalizar(frase: str) -> str:
    frase = frase.lower().strip()
    frase = re.sub(r"[^a-zA-Z0-9áàâãéêíîóôõúûç\s]", "", frase)
    return frase

def escutar(mic_index: Optional[int] = None, timeout: int = 5) -> Optional[str]:
    r = sr.Recognizer()
    with sr.Microphone(device_index=mic_index) as source:
        r.adjust_for_ambient_noise(source, duration=0.8)
        print("Fale agora...")
        try:
            audio = r.listen(source, timeout=timeout, phrase_time_limit=6)
            texto = r.recognize_google(audio, language=VOICE_LANG)
            print(f"Voce disse: {texto}")
            return texto
        except sr.WaitTimeoutError:
            print("Tempo esgotado.")
            return None
        except sr.UnknownValueError:
            print("Nao entendi.")
            return None
        except sr.RequestError as e:
            print(f"Erro no servico de reconhecimento: {e}")
            return None

def abrir_programa(paths):
    """Tenta abrir a primeira opcao valida na lista de caminhos."""
    for item in paths:
        path = item.get('path')
        if not path:
            continue
        path_exp = os.path.expandvars(path)
        try:
            if path_exp.lower() in ("cmd", "calc"):
                subprocess.Popen(path_exp)
            elif path_exp.endswith('.exe') and os.path.exists(path_exp):
                subprocess.Popen([path_exp])
            else:
                subprocess.Popen(path_exp)
            return True
        except Exception as e:
            print(f"Falha ao abrir {path_exp}: {e}")
    return False

def resolver_comando(texto: str, comandos: Dict[str, Any]) -> Optional[str]:
    if not texto:
        return None
    t = normalizar(texto)
    for nome, dados in comandos.items():
        frases = [normalizar(f) for f in dados.get('frases', [])]
        for f in frases:
            if f in t or t in f:
                return nome
    return None

def executar(nome_cmd: str, comandos: Dict[str, Any]) -> bool:
    dados = comandos.get(nome_cmd)
    if not dados:
        return False
    exec_info = dados.get('exec', {}).get('win', [])
    ok = abrir_programa(exec_info)
    return ok
