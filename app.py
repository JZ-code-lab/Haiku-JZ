import streamlit as st
import os
import psycopg2
from datetime import datetime
from openai import OpenAI

# the newest OpenAI model is "gpt-5" which was released August 7, 2025.
# do not change this unless explicitly requested by the user

# Initialize OpenAI client
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# Database connection
def get_db_connection():
    return psycopg2.connect(os.environ.get("DATABASE_URL"))

def generate_haiku(topic):
    """Generate a haiku using OpenAI based on the given topic."""
    try:
        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {
                    "role": "system",
                    "content": "You are a haiku poet. Generate a haiku (5-7-5 syllables) based on the given topic. Return only the haiku, with each line separated by a newline. Do not include any explanation or title."
                },
                {
                    "role": "user",
                    "content": f"Write a haiku about: {topic}"
                }
            ],
            max_completion_tokens=100
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error generating haiku: {str(e)}"

def save_haiku(topic, haiku):
    """Save the generated haiku to the database."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO haikus (topic, haiku, created_at) VALUES (%s, %s, %s)",
        (topic, haiku, datetime.now())
    )
    conn.commit()
    cur.close()
    conn.close()

def get_all_haikus():
    """Retrieve all haikus from the database."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT topic, haiku, created_at FROM haikus ORDER BY created_at DESC")
    haikus = cur.fetchall()
    cur.close()
    conn.close()
    return haikus

# Streamlit UI
st.title("Haiku Generator")
st.write("Enter a topic and generate a beautiful haiku!")

# Input section
topic = st.text_input("Enter a topic for your haiku:", placeholder="e.g., sunset, ocean, spring")

# Generate button
if st.button("Generate Haiku"):
    if topic.strip():
        with st.spinner("Generating your haiku..."):
            haiku = generate_haiku(topic)
            if not haiku.startswith("Error"):
                save_haiku(topic, haiku)
                st.success("Haiku generated successfully!")
                st.markdown("---")
                st.markdown(f"**Topic:** {topic}")
                st.markdown(f"```\n{haiku}\n```")
            else:
                st.error(haiku)
    else:
        st.warning("Please enter a topic first.")

# Display previous haikus
st.markdown("---")
st.subheader("Previously Generated Haikus")

haikus = get_all_haikus()
if haikus:
    for topic, haiku, created_at in haikus:
        with st.container():
            st.markdown(f"**Topic:** {topic}")
            st.markdown(f"*Generated on: {created_at.strftime('%Y-%m-%d %H:%M:%S')}*")
            st.markdown(f"```\n{haiku}\n```")
            st.markdown("---")
else:
    st.info("No haikus generated yet. Create your first one above!")
