# 🔍 Deep Researcher Agent - Query Guide

## How to Get Relevant Information

Your Deep Researcher Agent is running on `http://localhost:8502` and provides comprehensive research capabilities using both local knowledge and API integration.

## 🚀 Quick Start

### 1. Web Interface (Recommended)
- **URL**: `http://localhost:8502`
- **Features**: Interactive interface with real-time results
- **Best for**: General research, document uploads, visual results

### 2. Command Line Interface
```bash
# Basic query
python cli.py --query "Your question here"

# With specific format
python cli.py --query "What is AI?" --format markdown

# Interactive mode
python cli.py --interactive

# Process documents first
python cli.py --documents file1.pdf file2.txt --query "Research question"
```

## 📊 Current System Status

✅ **Local Knowledge Base**: 11 documents loaded
✅ **Semantic Search**: Using sentence-transformers/all-MiniLM-L6-v2
✅ **Query Refinement**: Automatic follow-up questions
✅ **Multiple Formats**: JSON, Markdown, PDF export
✅ **Conversation Context**: Remembers previous research

## 🔧 Enhanced Capabilities

### Enable API Integration (Optional)
To get even more comprehensive results, you can enable online model support:

1. **Get Hugging Face API Token**:
   - Go to https://huggingface.co/settings/tokens
   - Create a new token
   - Set environment variable: `set HUGGINGFACE_API_TOKEN=your_token_here`

2. **Enable Online Mode**:
   ```python
   # In your code
   researcher = AdvancedDeepResearcher(use_online=True, api_token="your_token")
   ```

### Add More Documents
```bash
# Add documents to expand knowledge base
python cli.py --documents "path/to/document1.pdf" "path/to/document2.txt"
```

## 💡 Query Tips for Best Results

### 1. Be Specific
- ❌ "Tell me about AI"
- ✅ "What are the applications of machine learning in healthcare?"

### 2. Use Context
- ❌ "What is deep learning?"
- ✅ "How does deep learning differ from traditional machine learning approaches?"

### 3. Ask Follow-up Questions
The system automatically suggests follow-up questions. Use them to dive deeper!

### 4. Use Multiple Queries
- Start broad, then get specific
- Use the conversation context feature

## 📈 Example Queries That Work Well

### Technical Topics
- "What are the different types of neural networks?"
- "How does backpropagation work in deep learning?"
- "What are the advantages of convolutional neural networks?"

### Comparative Analysis
- "Compare supervised vs unsupervised learning"
- "What are the differences between RNNs and LSTMs?"

### Practical Applications
- "What are real-world applications of computer vision?"
- "How is natural language processing used in chatbots?"

## 🎯 Advanced Features

### 1. Query Variations
The system automatically generates multiple search variations:
- Original query
- Synonyms and related terms
- Broader and narrower concepts
- Technical and layman terms

### 2. Source Attribution
Every result includes:
- Source document
- Confidence score
- Relevance ranking
- Timestamp

### 3. Export Options
- **JSON**: For programmatic use
- **Markdown**: For documentation
- **PDF**: For reports and presentations

### 4. Conversation Memory
- Remembers previous queries
- Builds context over time
- Suggests related topics

## 🔍 Sample Research Session

```bash
# 1. Start with a broad question
python cli.py --query "What is artificial intelligence?"

# 2. Follow up with specifics
python cli.py --query "What are the main types of AI?"

# 3. Dive deeper
python cli.py --query "How do neural networks work?"

# 4. Get practical info
python cli.py --query "What are real-world AI applications?"
```

## 🚨 Troubleshooting

### If Results Are Limited
1. **Add more documents**: Upload relevant PDFs, text files
2. **Refine your query**: Be more specific or use different terms
3. **Use follow-up questions**: The system suggests them automatically

### If System Is Slow
1. **Use local mode**: Disable online API if not needed
2. **Reduce max results**: Use `--max-results 5` for faster responses
3. **Check system resources**: Ensure sufficient RAM/CPU

## 📞 Support

Your system is fully functional and ready to use! The web interface at `http://localhost:8502` provides the most user-friendly experience.

For technical issues, check the logs in the terminal where you started the application.
