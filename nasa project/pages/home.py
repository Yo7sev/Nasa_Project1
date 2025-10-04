import streamlit as st
from PIL import Image

def app():
    # Page Setup
    st.title("🪐 OrbitAI Education")
    st.caption("Developed for the NASA Space Apps Challenge 🌍")
    st.markdown("---")

    # Hero Banner
    st.image("assets/logos/solar_system_Cover_rev_40-3_1600.jpg", use_container_width=True)

    st.markdown("""
    <div style="text-align: center; font-size: 22px; font-weight: 600;">
        <em>“Exploring the Wonders of the Solar System and Beyond”</em>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Overview Section
    st.header("🌌 What is OrbitAI Education?")
    st.write("""
    **OrbitAI Education** is an interactive learning platform that combines **astronomy, data visualization, and artificial intelligence**
    to make space exploration accessible and exciting for everyone.  
    It was proudly developed as part of the **NASA Space Apps Challenge**, where creativity meets real science.
    """)

    # Purpose
    st.header("🧠 Our Purpose")
    st.write("""
    Our goal is to make **space education engaging, interactive, and data-driven**.  
    OrbitAI helps you discover:
    - 🌞 The fascinating structure of our **Solar System**
    - 🪐 The diversity of **planets and moons**
    - 🌠 The discovery of **exoplanets** and how scientists detect them
    - 🤖 The role of **AI and data science** in space research
    """)

    # Why we built this
    st.header("🚀 Why We Built This")
    st.write("""
    Space exploration connects humanity — it inspires innovation, curiosity, and a sense of wonder.  
    **OrbitAI Education** bridges **science and technology**, empowering learners to:
    - Visualize complex space data through interactive tools
    - Understand planetary systems in a fun and intuitive way
    - Explore real NASA datasets and simulations
    """)

    # Visual three-column feature section
    st.markdown("---")
    st.subheader("🌟 What You’ll Find Inside")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.image("assets\logos\machine-learning.png", width=80)
        st.markdown("### 📘 Lessons")
        st.write("Learn about each planet, moon, and exoplanet through structured lessons and visuals.")

    with col2:
        st.image("assets/logos/saturn.png", width=80)
        st.markdown("### 🧩 Interactive Learning")
        st.write("Explore quizzes, simulations, and dynamic visualizations that make astronomy hands-on.")

    with col3:
        st.image("https://cdn-icons-png.flaticon.com/512/4712/4712109.png", width=80)
        st.markdown("### 🤖 AI Insights")
        st.write("Discover how artificial intelligence helps astronomers detect exoplanets and study cosmic patterns.")

    st.markdown("---")

    # Final Note
    st.success("✨ Tip: Use the **sidebar** to navigate through lessons and activities.")
    st.markdown("""
    <div style="text-align: center; margin-top: 30px; font-size: 18px;">
        👨‍🚀 <b>Developed with passion for the NASA Space Apps Challenge — because space belongs to everyone.</b>
    </div>
    """, unsafe_allow_html=True)
