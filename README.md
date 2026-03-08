# 📖 BlogAI — AI Curated Blog Recommender

A personalized blog recommendation system powered by **Llama 3.1** via Hugging Face.  
Enter your interests and profession — get tailored blog suggestions instantly. Load more anytime — the feed never ends.

---

## ✨ Features

- 🤖 AI-curated blogs based on your interests and profession
- 🔁 Infinite feed — click **Load 5 More** for endless fresh content
- 🔗 Click any blog title to open it directly
- 🏷️ Supports Medium, Dev.to, Hashnode, freeCodeCamp, Towards Data Science, CSS-Tricks
- 👤 Profession-aware recommendations (Student, Employee, Researcher, and more)
- 🎨 Clean editorial UI with warm amber theme

---

## 🛠️ Tech Stack

| Layer      | Technology                                               |
|------------|--------------------------------------------------------  |
| Frontend   | Streamlit                                                |
| AI Model   | meta-llama/Llama-3.1-8B-InstructB (Hugging Face)         |
| Language   | Python 3.11+                                             |
| Config     | python-dotenv                                            |


---

## 📁 Project Structure

```
blogai/
├── app.py                  # Entry point
├── requirements.txt        # Dependencies
├── .env.example            # Environment variable template
├── .gitignore
├── README.md
│
├── config/                 # config setting and constant
```

---

## ⚙️ Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/omasenikita/BlogAI.git
cd BlogAI
```

**2. Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up your API key**
```bash
cp .env.example .env
# Open .env and replace the placeholder with your real key
```
Get your free key at: https://huggingface.co/settings/tokens

**5. Run the app**
```bash
streamlit run app.py
```

---

## 🚀 Deploy to Streamlit Cloud

1. Push your code to GitHub (**without** `.env`)
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo → set main file to `app.py`
4. Add your secret in **Settings → Secrets**:
```toml
HUGGINGFACE_API_KEY = "hf_xxxxxxxxxxxxxxxx"
```
5. Click **SEE LIVE**
   https://blogai-cshdrqm9z6kpqrb4sgqmud.streamlit.app/

---



---

## 🔒 Security

- API key is loaded from `.env` locally or Streamlit Secrets in production
- `.env` is listed in `.gitignore` — never committed to GitHub
- No keys are hardcoded anywhere in the codebase

---

## 👤 Author

**Your Name**  
GitHub: https://github.com/omasenikita



---

## 📄 License

MIT License — free to use and modify.
