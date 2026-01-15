import streamlit as st
import requests

# --------------- USER CONFIGURATION ---------------
HF_TOKEN = "" 

API_URL = "https://router.huggingface.co/v1/chat/completions"
MODEL = "HuggingFaceH4/zephyr-7b-beta:featherless-ai"

headers = {
    "Authorization": f"Bearer {HF_TOKEN}",
}

# --------------- HELPER FUNCTION FOR AI CALL ---------------
def generate_action_plan(prompt_text):
    payload = {
        "messages": [
            {
                "role": "user",
                "content": prompt_text
            }
        ],
        "model": MODEL
    }
    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=45)
        result = response.json()
        if "choices" in result:
            return result["choices"][0]["message"]["content"]
        elif "error" in result:
            return f"Sorry, something went wrong: {result['error'].get('message', 'Unknown error')}"
        else:
            return "Sorry, could not get a valid response. Please try again."
    except Exception as e:
        return f"An error occurred while connecting to the AI service: {e}"

# --------------- STREAMLIT APP UI ---------------
st.set_page_config(page_title="Sustainability Action Planner", layout="centered")

st.title("🌱 Sustainability Action Planner")
st.write(
    "Welcome! This app helps you create and edit a tailored sustainability action plan for your neighborhood or project, using the power of AI. Fill in the details, get ideas, and make them your own!"
)

with st.form("action_form"):
    col1, col2 = st.columns(2)
    with col1:
        size = st.selectbox(
            "Neighborhood size",
            ["Small (up to 1,000 residents)", "Medium (1,000–5,000)", "Large (5,000+)"]
        )
        location = st.text_input("Location (City, Country)", "Munich, Germany")
    with col2:
        btype = st.multiselect(
            "Main building types",
            ["Residential", "School", "Mixed-use", "Commercial", "Other"],
            default=["Residential"]
        )
        goals = st.multiselect(
            "Main sustainability goals",
            [
                "Reduce greenhouse gas emissions",
                "Increase green space",
                "Promote sustainable mobility",
                "Improve energy efficiency",
                "Enhance community wellbeing",
                "Reduce resource and water use"
            ],
            default=["Reduce greenhouse gas emissions", "Increase green space"]
        )
    challenges = st.multiselect(
        "Key challenges in this neighborhood",
        [
            "Too many sealed surfaces (asphalt, concrete)",
            "Lack of trees or green areas",
            "Car-dominated mobility",
            "High energy consumption",
            "Poor air quality",
            "Limited public transport",
            "Other"
        ],
        default=["Too many sealed surfaces (asphalt, concrete)", "Lack of trees or green areas"]
    )
    submitted = st.form_submit_button("Generate Action Plan")

if submitted:
    prompt_text = (
        "You are an expert in sustainable urban development.\n"
        f"Neighborhood size: {size}\n"
        f"Location: {location}\n"
        f"Main building types: {', '.join(btype)}\n"
        f"Key challenges: {', '.join(challenges)}\n"
        f"Main sustainability goals: {', '.join(goals)}\n"
        "Draft a concise and practical Sustainability Action Plan, starting with a short intro, followed by 3–5 specific actions (with brief rationale), and end with a summary."
    )

    with st.spinner("AI is creating your action plan..."):
        action_plan = generate_action_plan(prompt_text)

    st.subheader("Your Sustainability Action Plan")
    edited_plan = st.text_area(
        "Review and edit your plan below. Add your own ideas or tweak as needed:",
        value=action_plan,
        height=350,
    )

    left, right = st.columns(2)
    with left:
        st.download_button(
            label="Download Plan as TXT",
            data=edited_plan,
            file_name="sustainability_action_plan.txt",
        )
    with right:
        st.code(edited_plan, language="markdown")
        st.caption("You can copy and use this plan in your reports or presentations.")

# ----------- End of app -----------
