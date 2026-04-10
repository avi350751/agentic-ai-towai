# Agentic AI Engineering

A Python project exploring structured outputs and AI-powered document analysis using OpenAI and Google Generative AI APIs.

## Project Overview

This project demonstrates the implementation of agentic AI patterns with structured outputs, focusing on:
- Document metadata extraction using LLMs
- Structured response handling with Pydantic models
- Multi-provider AI integration (OpenAI and Google Generative AI)
- Practical examples of AI-powered document analysis

## Project Structure

```
agentic-ai-engg/
├── main.py                           # Entry point
├── utils.py                          # Utility functions (pretty_print)
├── pyproject.toml                    # Project metadata and dependencies
├── requirements.txt                  # Python package dependencies
├── .env                              # Environment variables (API keys)
└── 01_structured_outputs/
    └── lab.ipynb                     # Interactive notebook with examples
```

## Requirements

- Python >= 3.12
- OpenAI API key
- Google Generative AI API key
- Package dependencies listed in `requirements.txt`

## Dependencies

- **LangChain**: llm and chain orchestration framework
  - langchain
  - langchain-openai
- **OpenAI**: Official OpenAI Python client
- **Google Generative AI**: Google's generative AI SDK
  - google-genai
  - google-generativeai
- **Pydantic**: Data validation and settings management
- **python-dotenv**: Environment variable management
- **requests**: HTTP library

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd agentic-ai-engg
   ```

2. Create a `.env` file with your API keys:
   ```
   OPENAI_API_KEY=your-openai-key
   GOOGLE_API_KEY=your-google-key
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the project:
   ```bash
   python main.py
   ```

## Notebooks

### 01_structured_outputs/lab.ipynb

An interactive Jupyter notebook demonstrating:
- Document metadata extraction from financial reports
- Structured output using Pydantic BaseModel classes
- Integration with both OpenAI and Google Generative AI APIs
- JSON response parsing and pretty printing

**Key Examples:**
- Extracting summaries, tags, keywords, and metrics from documents
- Creating Pydantic models for structured schema validation
- Comparing responses from different AI providers
- Formatting and displaying structured outputs

## Usage

Run the notebook in Jupyter or VS Code to explore:

```python
from utils import pretty_print
from openai import OpenAI

# Initialize client
openai = OpenAI()

# Make API calls with structured outputs
response = openai.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Your prompt"}]
)

# Pretty print the results
pretty_print(response)
```

## License

This project is provided as-is for educational and development purposes.