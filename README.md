# 🌱 Sustainability Action Planner

The **Sustainability Action Planner** is a simple AI-powered Streamlit web application that helps users generate practical sustainability action plans for neighborhoods, urban development projects, or academic reports.

Users can enter basic information such as location, neighborhood size, building types, sustainability goals, and local challenges. The app then uses a Hugging Face AI model to generate a concise and editable sustainability action plan.

---

## 🚀 Features

- Generate AI-based sustainability action plans
- Customize plans based on neighborhood size, location, goals, and challenges
- Edit the generated action plan directly inside the app
- Download the final plan as a `.txt` file
- Simple and clean Streamlit user interface
- Useful for reports, presentations, urban planning projects, and sustainability studies

---

## 🧠 AI Model Used

This project uses the Hugging Face Router API with the following model:

```text
HuggingFaceH4/zephyr-7b-beta:featherless-ai
```

The AI model is used to generate practical and structured sustainability recommendations based on user input.

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Hugging Face API
- Requests library

---

## 📂 Project Structure

```text
sustainability-action-planner/
│
├── app.py
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/sustainability-action-planner.git
cd sustainability-action-planner
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 📦 Requirements

Create a `requirements.txt` file and add:

```text
streamlit
requests
```

---

## 🔐 Hugging Face API Token

To use the AI model, you need a Hugging Face access token.

1. Create or log in to your Hugging Face account.
2. Generate an access token from your Hugging Face settings.
3. Add the token inside the app:

```python
HF_TOKEN = "your_huggingface_token_here"
```

⚠️ **Important:** Do not upload your real API token to GitHub. Keep it private.

For better security, you can store the token using Streamlit secrets.

---

## ▶️ How to Run the App

Run the following command:

```bash
streamlit run app.py
```

The app will open in your browser at:

```text
http://localhost:8501
```

---

## 📝 How the App Works

1. The user selects the neighborhood size.
2. The user enters the location.
3. The user chooses building types, sustainability goals, and local challenges.
4. The app sends this information to the Hugging Face AI model.
5. The AI generates a sustainability action plan.
6. The user can edit, copy, or download the final plan.

---

## 🌍 Example Use Case

A user working on a sustainable urban development project in Munich can enter:

- Location: Munich, Germany
- Building type: Residential
- Challenges: Sealed surfaces, lack of green areas
- Goals: Reduce greenhouse gas emissions, increase green space

The app will generate a practical action plan with actions such as:

- Increasing green infrastructure
- Reducing sealed surfaces
- Promoting sustainable mobility
- Improving building energy efficiency
- Supporting community wellbeing

---

## 📌 Future Improvements

- Add PDF download option
- Add multiple AI model choices
- Store previous action plans
- Add charts or sustainability indicators
- Improve prompt engineering for more detailed outputs
- Deploy the app online using Streamlit Community Cloud

---

## 🎯 Purpose of the Project

This project demonstrates how AI can support sustainable urban planning by quickly generating practical and editable action plans. It is especially useful for students, researchers, planners, and sustainability-focused communities.

---

## 👨‍💻 Author

Developed by **Pradyumna Baraj**

---

## 📄 License

This project is open-source and available for educational and personal use.
