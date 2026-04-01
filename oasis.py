import streamlit as st
import sqlite3

conn = sqlite3.connect('portfolio.db')
c = conn.cursor()
c.execute('''
CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    skills TEXT NOT NULL
)
''')
conn.commit()
st.title("Personal Portfolio Website")
st.write("Build a full-stack personal portfolio to showcase your projects and skills.")

st.markdown("### Submit a New Project")
with st.form(key='project_form'):
    title = st.text_input("Project Title")
    description = st.text_area("Project Description")
    skills = st.text_input("Skills Used (comma-separated)")
    submit_button = st.form_submit_button(label='Submit Work')

if submit_button:
    if title and description and skills:
        c.execute("INSERT INTO projects (title, description, skills) VALUES (?, ?, ?)", 
                  (title, description, skills))
        conn.commit()
        st.success(f"Project '{title}' submitted successfully!")
    else:
        st.error("Please fill in all the fields.")
st.markdown("### Your Projects")
c.execute("SELECT * FROM projects")
projects = c.fetchall()

for proj in projects:
    st.subheader(proj[1])  
    st.write(proj[2])      
    st.markdown(f"**Skills:** {proj[3]}")
st.markdown("""
<style>
/* Simple styling */
body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}
</style>
""", unsafe_allow_html=True)
