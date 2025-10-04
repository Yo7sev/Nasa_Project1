import streamlit as st
import os

def show_image(path, caption=""):
    """Safely display an image, fallback to text if not found."""
    if os.path.exists(path):
        st.image(path, caption=caption, use_container_width=True)
    else:
        st.warning(f"Image not found: {path}")

def app():
    st.title("🌟 Stars in an Exoplanet World")
    st.subheader("Learn how stars are born, evolve, and affect planets")
    st.markdown("---")

    # How stars are born
    st.header("🌌 How Are Stars Born?")
    st.write("""
    - Stars form from vast clouds of gas and dust called **nebulae**.  
    - Denser pockets collapse under gravity, forming a **protostar**.  
    - Some clouds split into multiple stars, explaining binary or multiple star systems.  
    - Remaining gas and dust may become **planets, moons, asteroids, or comets**.
    """)


    # Main sequence stars
    st.header("☀️ Main Sequence Stars")
    st.write("""
    - A **main sequence star** is a stable star fusing hydrogen into helium in its core.  
    - This stage is the **longest phase** of a star's life (~90% of its lifespan).  
    - Energy from fusion prevents the star from collapsing under its own gravity.
    """)

        # Educational Videos
    st.header("🎥 What are stars? Astro-Investigates")
    st.video("https://youtu.be/Hqo5GGHLARE?si=x-1fIyKvU5ICdr7R")

    # Star color and classification
    st.header("💫 Star Colors and Temperatures")
    st.write("""
    - Star color indicates **temperature**: hotter stars are blue/white, cooler stars are orange/red.  
    - Main sequence stars are classified as:  
      **O (blue) → B → A → F → G (yellow) → K → M (red)**  
    - Star brightness depends on **energy output** and **distance from Earth**.
    """)

    st.subheader("🎨 Explore Star Colors")
    star_temp = st.slider("Select Star Temperature (K)", 2500, 40000, 5800, step=500)
    if star_temp >= 30000:
        color = "Blue"
    elif star_temp >= 10000:
        color = "Blue-White"
    elif star_temp >= 7500:
        color = "White"
    elif star_temp >= 6000:
        color = "Yellow-White"
    elif star_temp >= 5200:
        color = "Yellow"
    elif star_temp >= 3700:
        color = "Orange"
    else:
        color = "Red"
    st.write(f"🌟 A star with {star_temp} K appears **{color}**!")

    # Planet formation
    st.header("🪐 How Do Planets Form Around Stars?")
    st.write("""
    - Planets form from the **gas and dust disk** surrounding young stars.  
    - Dust grains collide and stick together, forming **pebbles → rocks → planetesimals → planets**.  
    - Stars influence planet formation by **accreting nearby gas** and pushing distant material away.
    """)
    

    # Neutron stars and pulsars
    st.header("🌌 Neutron Stars and Pulsars")
    st.write("""
    - If a star's core after a supernova is **1.4–3 solar masses**, it forms a **neutron star**.  
    - Extremely dense with **strong gravity** and magnetic fields.  
    - Rapidly rotating neutron stars with beams of radiation are called **pulsars**.
    """)
    st.video("https://youtu.be/udFxKZRyQt4?si=vOg9kj08hmQSW8at")

    # Black holes
    st.header("🕳 Black Holes")
    st.write("""
    - If the stellar core is **>3 solar masses**, it collapses into a **black hole**.  
    - Invisible, but detected via **accretion disks** or **motions of nearby stars**.  
    - Supermassive black holes exist in the centers of galaxies, like the **Milky Way**.
    """)

    # Stellar remnants and recycling
    st.header("♻️ From Stellar Remnants, New Stars Arise")
    st.write("""
    - Dust and gas from novae, supernovae, and red giants enrich the interstellar medium.  
    - These materials form **new nebulae**, providing building blocks for **new stars and planets**.  
    - This recycling process drives **stellar evolution and galactic chemical enrichment**.
    """)

    st.markdown("---")
    st.success("⭐ Stars shape the universe and the planets around them, from formation to their final remnants!")
