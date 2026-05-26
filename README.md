# 🧪 AI Test Case Generator

[![GitHub](https://img.shields.io/badge/GitHub-View%20Repo-blue?logo=github)](https://github.com/yourusername/test-case-generator)
[![License](https://img.shields.io/badge/License-MIT-green)]()
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)]()

> **Automatically generate comprehensive test cases from user stories and feature descriptions using GPT-4o**

## ✨ Features

- **AI-Powered Generation**: Uses GPT-4o to generate realistic, comprehensive test cases
- **Multiple Output Formats**:
  - 📊 **Table View** - Clean tabular format for easy review
  - 📖 **Gherkin/BDD** - Ready for Cucumber/BDD frameworks
  - 📄 **Plain English** - Detailed, human-readable format
- **Comprehensive Test Coverage**:
  - ✅ Positive scenarios
  - ❌ Negative scenarios
  - 🔄 Edge cases
  - ⚡ Performance considerations
- **Easy Export**:
  - 💾 CSV export for spreadsheets
  - 📊 Excel export with formatting
  - 📋 JSON export for integrations
- **One-Click Copy**: Copy test cases directly to clipboard
- **Web UI**: Built with Streamlit for ease of use
- **Free Deployment**: Deploy on Streamlit Cloud

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API key (GPT-4o access required)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/test-case-generator.git
cd test-case-generator
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up your OpenAI API key**
```bash
export OPENAI_API_KEY="your-api-key-here"  # On Windows: set OPENAI_API_KEY=your-api-key-here
```

5. **Run the application**
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 📖 How to Use

1. **Paste your user story** in the input area
2. **Select output format** from the sidebar
3. **Click "Generate Test Cases"** button
4. **Review the generated test cases** in your preferred format
5. **Export as CSV/Excel** or copy to clipboard

### Example User Story

```
As a user, I want to search for products by category so that I can find relevant items quickly.

Acceptance Criteria:
- Search should filter results by selected category
- Results should display within 2 seconds
- No results message for empty categories
- Search should be case-insensitive
```

## 📊 Generated Test Case Example

```json
{
  "test_case_id": "TC001",
  "type": "positive",
  "title": "Search products by valid category",
  "description": "User searches for products using a valid category filter",
  "preconditions": [
    "User is logged in",
    "Products exist in the system",
    "Category filter is available"
  ],
  "steps": [
    "Navigate to product search page",
    "Select a category from the dropdown",
    "Click Search button",
    "Wait for results to load"
  ],
  "expected_result": "Products matching the selected category are displayed within 2 seconds",
  "priority": "High"
}
```

## 🎯 Test Case Types

### Positive Scenarios ✅
- Happy path testing
- Expected functionality
- Standard use cases

### Negative Scenarios ❌
- Error handling
- Invalid inputs
- Boundary violations

### Edge Cases 🔄
- Unusual but valid scenarios
- Rare combinations
- Special conditions

### Performance ⚡
- Load testing scenarios
- Response time verification
- Scalability checks

## 💾 Export Formats

### CSV Export
Perfect for Excel and TestRail integration
```csv
ID,Type,Title,Priority,Preconditions,Steps,Expected Result
TC001,POSITIVE,Search products by valid category,High,...
```

### Excel Export
Formatted with:
- Headers
- Column width optimization
- Multiple sheet support

### Gherkin/BDD
Ready for Cucumber integration:
```gherkin
Feature: Product Search
  Scenario: Search products by valid category
    Given User is logged in
    And Products exist in the system
    When User selects a category from the dropdown
    And User clicks Search button
    Then Products matching the category are displayed
```

## 🔧 Configuration

Edit `config.py` to customize:
- System prompt for GPT-4o
- Output formats
- Gherkin templates
- Model parameters

## 🌐 Deployment

### Deploy on Streamlit Cloud (Free)

1. Push your code to GitHub
2. Go to [Streamlit Cloud](https://share.streamlit.io)
3. Click "New app"
4. Select your repository
5. Set environment variable: `OPENAI_API_KEY`

**Deployed App**: https://test-case-generator.streamlit.app

## 📋 Requirements

- `streamlit==1.28.1` - Web UI framework
- `openai==1.3.0` - GPT-4o API client
- `pandas==2.0.3` - Data manipulation
- `openpyxl==3.1.2` - Excel export
- `pydantic==2.5.0` - Data validation

## 🎓 Advanced Usage

### Using the Python API

```python
from test_generator import generate_test_cases, create_dataframe

# Generate test cases programmatically
user_story = "As a user, I want to reset my password..."
test_cases = generate_test_cases(user_story)

# Convert to DataFrame
df = create_dataframe(test_cases)
print(df)
```

### Custom Prompts

Edit the `SYSTEM_PROMPT` in `config.py` to:
- Change test case style
- Add domain-specific requirements
- Modify test case structure

## 🐛 Troubleshooting

### "Invalid API Key"
- Verify your OpenAI API key is correct
- Check you have GPT-4o access
- Ensure the key has sufficient quota

### "Could not extract JSON from response"
- The API response wasn't properly formatted
- Try a more specific user story
- Reduce story complexity

### "Rate limit exceeded"
- Wait a few seconds before retrying
- Upgrade your OpenAI plan for higher limits

## 📊 Performance

- **Average generation time**: 15-30 seconds
- **Test cases per story**: 8-15
- **Max input length**: 4000 characters
- **API cost**: ~$0.10-0.20 per generation (GPT-4o pricing)

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io)
- Powered by [OpenAI GPT-4o](https://openai.com)
- Inspired by QA engineering best practices

## 📧 Support

For issues, questions, or suggestions:
- Open an [Issue](https://github.com/yourusername/test-case-generator/issues)
- Start a [Discussion](https://github.com/yourusername/test-case-generator/discussions)
- Contact: your-email@example.com

## 🚀 Roadmap

- [ ] Support for other LLM providers (Claude, Gemini)
- [ ] Test case templates for specific domains
- [ ] Integration with JIRA and TestRail
- [ ] Batch processing for multiple user stories
- [ ] Custom test case fields configuration
- [ ] Team collaboration features
- [ ] Test case versioning and history

---

**Made with ❤️ by the QA Community**

⭐ If this project helps you, please give it a star!
