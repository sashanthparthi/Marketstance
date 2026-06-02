
import streamlit as st
from google import genai
from google.genai import types

# 1. First, set up the webpage settings
st.set_page_config(page_title="AI Marketing Agent", page_icon="🚀", layout="centered")

# 2. Right here is where you paste the background code!
background_image_url = "https://images.unsplash.com/photo-1606857521015-7f9fcf423740?q=80&w=1920&auto=format&fit=crop"

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("{background_image_url}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# 3. Then the rest of your app code follows below...
st.title("🤖 AI Marketing Campaign Generator")
# ... (rest of your code keeps going)
# A cool info box for the user
st.info("💡 Pro-Tip: Be as specific as possible with your target audience for better marketing copy!")

# --- SIDEBAR FOR API KEY ---
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password", value="YOUR_API_KEY_HERE")

# --- USER INPUTS ON THE WEBSITE ---
product = st.text_input("📦 What is your product or business name?", placeholder="e.g., Eco-Friendly Coffee Cups")
audience = st.text_input("🎯 Who is your target audience?", placeholder="e.g., Environmentally conscious college students")

# NEW FEATURE: Dropdown menu for selecting the platform
platform = st.selectbox("📱 Choose your primary marketing platform:", ["Instagram", "TikTok", "LinkedIn", "YouTube Shorts"])

# --- GENERATION LOGIC ---
if st.button("🚀 Generate Marketing Campaign"):
    if not api_key or api_key == "AQ.Ab8RN6InIGH3QZWQ7x4LRRJ7VqWh-FIm7Cw5g8lggqZKIxfeeQ":
        st.error("Please enter a valid Gemini API Key in the sidebar!")
    elif not product or not audience:
        st.warning("Please fill out both the product and audience fields.")
    else:
        with st.spinner("Analyzing market and brainstorming campaign..."):
            try:
                client = genai.Client(api_key=api_key)
                
                persona = (
                    "You are an expert digital marketing strategist and copywriter. "
                    "Your goal is to create high-converting, engaging marketing material."
                )
                
                # Updated prompt including the dynamic platform selection
                prompt = f"""
                Create a mini-marketing campaign for the following:
                - Product/Business: {product}
                - Target Audience: {audience}
                - Primary Platform: {platform}
                
                Please provide:
                1. A core marketing angle or hook customized for {platform}.
                2. 3 highly engaging captions optimized for {platform} (including emojis and hashtags).
                3. One promotional email newsletter subject line and body.
                """
                
                response = client.models.generate_content(
                    model='gemini-2.0-flash',
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=persona,
                        temperature=0.7,
                    )
                )
                
                # Output results cleanly to the webpage
                st.success("✨ Campaign Generated Successfully!")
                st.toast("Campaign ready!", icon="🔥") # Fun pop-up bubble
                st.markdown("---")
                st.markdown(response.text)
                
                # NEW FEATURE: Download button for the marketing team
                st.download_button(
                    label="📥 Download Campaign Report",
                    data=response.text,
                    file_name=f"{product.replace(' ', '_')}_campaign.txt",
                    mime="text/plain"
                )
                
            except Exception as e:
                st.error(f"An error occurred: {e}")
