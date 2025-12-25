


# Assistente de Voz para Windows (pt-BR)

Projeto Python que reconhece comandos de voz em português (pt-BR) e abre programas do Windows automaticamente. Modular, fácil de personalizar e expandir.

---

## 🚀 Como usar

### 1. (Opcional) Crie um ambiente virtual
```sh
python -m venv .venv
.venv\Scripts\activate
```

### 2. Instale as dependências do projeto
```sh
pip install -r requirements.txt
```

### 3. Instale o PyAudio (necessário para microfone)
Já incluímos o arquivo **PyAudio-0.2.11-cp311-cp311-win_amd64.whl** para Python 3.11 64 bits neste repositório.

```sh
pip install PyAudio-0.2.11-cp311-cp311-win_amd64.whl
```

Se você usa outra versão do Python, baixe o .whl correspondente em: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

### 4. (Opcional) Configure variáveis de ambiente
Crie um arquivo `.env` (já existe um exemplo):
```
VOICE_LANG=pt-BR
MICROPHONE_INDEX=0
```
Altere `MICROPHONE_INDEX` se tiver mais de um microfone.

### 5. Execute o assistente
```sh
python src/main.py
```

---

## 🛠️ Personalização de comandos
Basta editar o arquivo `assets/commands.json` para adicionar, remover ou modificar comandos/frases. Não é necessário alterar o código Python.

Exemplo de entrada no JSON:
```json
{
	"navegador": {
		"frases": ["abrir navegador", "abrir chrome"],
		"exec": { "win": [ { "path": "C:/Program Files/Google/Chrome/Application/chrome.exe" } ] }
	}
}
```

---

## ℹ️ Observações importantes

- O PyAudio é obrigatório para o reconhecimento de voz funcionar no Windows.
- O arquivo .whl incluso é para Python 3.11 64 bits. Para outras versões, baixe o arquivo correto.
- O projeto é modular: comandos e frases ficam no JSON, lógica em Python.

---

## 📦 Dependências principais
- SpeechRecognition
- pyttsx3
- python-dotenv

---

## 📁 Estrutura do projeto
- `src/main.py`: fluxo principal do assistente
- `src/speech_helper.py`: funções utilitárias (voz, reconhecimento, execução)
- `assets/commands.json`: comandos/frases configuráveis
- `.env`: variáveis de ambiente (opcional)
- `PyAudio-0.2.11-cp311-cp311-win_amd64.whl`: instalador PyAudio para Python 3.11 64 bits

---

## 🗣️ Exemplos de uso
- "abrir navegador"
- "abrir word"
- "abrir explorador"
- Diga "sair" para encerrar

---

Feito com ❤️ para facilitar automação por voz no Windows!
