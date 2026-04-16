# AI Code Explainer - Project Documentation

## Project Overview
An AI-powered web application that analyzes, explains, and debugs code using Groq's LLM API.

## Features
1. **Multi-language Support** - Python, JavaScript, Java, C++, Go, Rust
2. **5 Analysis Modes** - Explain, Line by Line, Brief, Detailed, Complexity
3. **SQLite Database** - Automatically stores all analysis history
4. **Modern UI** - Dark theme with gradient effects
5. **Real-time Analysis** - Fast AI responses

## Technology Stack
| Component | Technology |
|-----------|-----------|
| Frontend | Streamlit (Python) |
| Backend | Groq API (LLM) |
| Database | SQLite |
| Language | Python |

## Project Structure
```
ai code explainer/
├── app.py          # Main application
├── history.db      # SQLite database
├── .env           # API configuration
├── run.bat        # Quick start
└── README.md     # Documentation
```

## How to Run
1. Double-click `run.bat` OR
2. Open terminal: `python -m streamlit run app.py`
3. Open browser: http://localhost:8500

## Usage
1. Select programming language
2. Choose analysis type
3. Paste your code
4. Click "Analyze"
5. View result below
6. Check History section for past analyses

## Screenshots
- Dark modern UI
- Sidebar settings
- History accordion

## API
- Free API from: https://console.groq.com
- Rate limit: 30 requests/min

## Created By
Student Name
Date: 2026

## License
For educational purposes