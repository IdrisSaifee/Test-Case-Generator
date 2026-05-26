# AI Test Case Generator - Quick Reference

## 📝 Quick Start

### 1. Setup (First Time)
```bash
# Windows
setup.bat

# macOS/Linux
bash setup.sh
```

### 2. Run the App
```bash
streamlit run app.py
```

### 3. Access
Open browser to: `http://localhost:8501`

---

## 🎯 How to Generate Test Cases

### Input a User Story
```
As a customer, I want to apply discount codes to my order 
so that I can save money on purchases.

Acceptance Criteria:
- Discount code should be case-insensitive
- Invalid codes should show error message
- Maximum of one discount per order
- Expired codes should not be applicable
```

### Click Generate
Wait 15-30 seconds for GPT-4o to process

### Review Output
- **Table View**: Overview of all test cases
- **Gherkin**: Format for BDD/Cucumber
- **Plain English**: Detailed, readable format

### Export
- **CSV**: For Excel/TestRail
- **Excel**: For reporting
- **JSON**: For system integration

---

## 🔧 Configuration

### Change API Key
1. Edit `.env` file
2. Add your `OPENAI_API_KEY`
3. Restart Streamlit

### Customize Prompts
Edit `config.py`:
```python
SYSTEM_PROMPT = """Your custom prompt here"""
```

### Modify Output Formats
Edit `test_generator.py`:
```python
def format_as_custom(test_case):
    # Your formatting logic
    pass
```

---

## 📊 Output Example

### Table Format
| ID | Type | Title | Priority | Steps |
|---|---|---|---|---|
| TC001 | POSITIVE | Apply valid discount code | High | 1. Add items 2. Enter code 3. Apply |

### Gherkin Format
```gherkin
Feature: Discount Code Application
  Scenario: Apply valid discount code
    Given User has items in cart
    When User enters a valid discount code
    Then Discount should be applied to total
```

### Plain English
```
Test Case: TC001
Type: POSITIVE
Title: Apply valid discount code
Priority: High

Preconditions:
• User has items in cart
• Discount code exists and is valid

Steps:
1. Navigate to checkout
2. Enter discount code
3. Click Apply

Expected Result:
Discount is applied and total price is reduced
```

---

## 💾 Export Options

### CSV Export
```
test_case_id,type,title,description,preconditions,steps,expected_result,priority
TC001,positive,Apply valid code,"User applies a valid discount code",...
```

### Excel Export
- Clean formatting
- Column headers
- Easy to share
- Compatible with TestRail

### JSON Export
```json
{
  "test_case_id": "TC001",
  "type": "positive",
  "title": "Apply valid discount code",
  ...
}
```

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| "Invalid API Key" | Check `.env` file and OPENAI_API_KEY |
| "Could not extract JSON" | Simplify your user story |
| "Rate limit exceeded" | Wait 60 seconds and retry |
| App won't start | Run: `pip install -r requirements.txt` |

---

## 📚 File Reference

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit application |
| `config.py` | Configuration and system prompts |
| `test_generator.py` | Core generation logic |
| `requirements.txt` | Python dependencies |
| `.env` | API keys (not committed) |
| `README.md` | Full documentation |

---

## 🚀 Deployment

### Streamlit Cloud
1. Push code to GitHub
2. Visit share.streamlit.io
3. Select repository
4. Add `OPENAI_API_KEY` in settings
5. Deploy!

### Local Server
```bash
streamlit run app.py
```

### Docker
```bash
docker build -t test-case-gen .
docker run -p 8501:8501 test-case-gen
```

---

## 💡 Tips & Tricks

1. **Better Results**
   - Be specific in user stories
   - Include acceptance criteria
   - Add business context

2. **Faster Processing**
   - Keep user stories concise
   - Avoid multiple scenarios in one story

3. **Export Management**
   - Use descriptive filenames
   - Export regularly to prevent loss
   - Version your test cases

4. **Integration**
   - Use CSV for TestRail
   - Use Excel for reporting
   - Use JSON for APIs

---

## 📊 Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+Enter` | Generate test cases (in text area) |
| `Ctrl+S` | Save (browser default) |
| `F5` | Refresh (browser default) |

---

## 🔗 Useful Links

- [OpenAI API Keys](https://platform.openai.com/api-keys)
- [Streamlit Docs](https://docs.streamlit.io)
- [BDD/Gherkin Syntax](https://cucumber.io/docs/gherkin/)
- [GitHub Repository](https://github.com/yourusername/test-case-generator)

---

## ❓ FAQ

**Q: How many test cases will be generated?**
A: Typically 8-15 test cases per user story, depending on complexity.

**Q: Can I use this for free?**
A: Streamlit hosting is free. OpenAI API has costs (~$0.10-0.20 per generation).

**Q: Is my data secure?**
A: User stories are sent to OpenAI. Check their privacy policy.

**Q: Can I customize the system prompt?**
A: Yes, edit `config.py` and modify `SYSTEM_PROMPT`.

**Q: How long does it take to generate test cases?**
A: Typically 15-30 seconds depending on story length and API latency.

---

**Need Help?** 
- Check README.md for detailed documentation
- Open an issue on GitHub
- Contact: your-email@example.com

**Last Updated**: May 25, 2026
