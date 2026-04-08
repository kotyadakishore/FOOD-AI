 🍏 Food Nutrition Helper — Knowledge-Enhanced App

## 📌 Overview

The **Food Nutrition Helper** is an interactive Streamlit-based web application that provides accurate, educational, and source-backed answers to food and nutrition-related questions. It leverages a powerful language model (via Groq API) combined with a customizable knowledge base of nutrition documents and articles.

Users can upload PDFs, fetch online nutrition resources, and receive intelligent responses grounded in both general knowledge and specific sources.

---

## 🚀 Features

### 💬 Smart Chat Interface

* Ask questions about food, nutrients, diets, and healthy eating
* Get clear, educational, and encouraging responses

### 📚 Knowledge Base Integration

* Upload PDF documents (nutrition guides, research papers, reports)
* Load pre-defined or custom web-based nutrition articles
* Automatically retrieves relevant content to enhance answers

### 🔍 Context-Aware Responses

* Uses document search to find relevant excerpts
* Cites sources directly in responses
* Displays document snippets for transparency

### 🧠 Powered by Groq (LLM)

* Uses **LLaMA 3.3 70B Versatile** model
* Fast and efficient responses via Groq API

---

## 🛠️ Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd <your-project-folder>
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file and add your Groq API key:

```
GROQ_API_KEY=your_api_key_here
```


## 📂 Project Structure

```
├── app.py                  # Main Streamlit app
├── knowledge_base.py       # Document loading & search logic
├── documents/              # Uploaded PDFs
├── .env                    # API keys (not committed)
├── requirements.txt        # Dependencies


## 📖 How It Works

1. User asks a nutrition-related question
2. App searches the knowledge base for relevant documents
3. Builds a prompt including:

   * User query
   * Extracted document context
4. Sends request to Groq LLM
5. Displays response with optional source references



 🌱 Future Improvements

* Add image-based food recognition
* Nutrient tracking & meal planning
* User profiles & saved history
* Multi-language support



 🤝 Contributing

Feel free to fork the repo and submit pull requests to improve functionality, UI, or performance.



📜 License

This project is open-source and available under the MIT License.


 💡 Final Thought

This app is designed to make nutrition knowledge more accessible, reliable, and interactive. Whether you're a student, health enthusiast, or researcher — explore, learn, and eat smarter!
