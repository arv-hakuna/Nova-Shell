# NovaShell: AI-Powered CLI Task Automator

NovaShell transforms natural language into executable system commands, providing a seamless bridge between human intent and shell execution.

## 🚀 Features
- **Natural Language Processing**: Powered by GPT-4o for high-precision command generation.
- **Safety First**: Built-in restricted path detection and dangerous keyword filtering.
- **Human-in-the-Loop**: Every command requires explicit user confirmation before execution.
- **Cross-Platform**: Automatically detects OS (Windows/Linux/macOS) and generates compatible syntax.
- **Professional CLI**: Rich visual feedback using `Typer` and `Rich`.

## 🛠️ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/novashell.git
   cd novashell
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Setup Environment:
   Create a `.env` file in the root directory and add your OpenAI API key:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 📖 Usage

Run the tool using the following syntax:
```bash
python main.py "your request here"
```

### Examples
- **File Management**: `python main.py "find all logs in the current folder and delete them"`
- **System Info**: `python main.py "check current disk usage in a human-readable format"`
- **Networking**: `python main.py "ping google.com and show me the first 4 results"`

## 🛡️ Security Architecture
NovaShell implements a multi-layer security approach:
1. **LLM Constraints**: The system prompt strictly forbids the AI from providing explanations or executing harmful logic.
2. **Keyword Filtering**: A blacklist of destructive commands (e.g., `rm -rf /`) is checked before execution.
3. **Path Restriction**: Access to critical system directories is blocked by default.
4. **User Approval**: No command is ever executed without a `y/n` prompt.

## ⚙️ Tech Stack
- **Python 3.10+**
- **OpenAI GPT-4o**
- **Typer** (CLI framework)
- **Rich** (Terminal formatting)
- **python-dotenv** (Config management)
