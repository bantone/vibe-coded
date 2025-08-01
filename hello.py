import streamlit as st
import random
from datetime import datetime

def get_random_salutation(user_greeting):
    salutations = [
        f"Well hello there! You said '{user_greeting}' - how delightful!",
        f"Greetings! I see you've offered '{user_greeting}' - wonderful!",
        f"Hey there! Thanks for the '{user_greeting}' - right back at you!",
        f"Salutations! Your '{user_greeting}' has brightened my day!",
        f"Hello! I appreciate your '{user_greeting}' - how kind!",
        f"Hi there! Your '{user_greeting}' is music to my ears!",
        f"Greetings and salutations! '{user_greeting}' to you too!",
        f"Well met! Your '{user_greeting}' is most welcome!",
        f"Hello friend! I love your '{user_greeting}' - very nice!",
        f"Good day! Your '{user_greeting}' has made me smile!"
    ]
    return random.choice(salutations)

def main():
    st.set_page_config(
        page_title="Random Salutation Generator",
        page_icon="👋",
        layout="centered"
    )
    
    st.title("👋 Random Salutation Generator")
    st.markdown("---")
    
    st.write("Enter a greeting below and I'll respond with a random salutation!")
    
    user_greeting = st.text_input(
        "Your greeting:",
        placeholder="e.g., Hello, Hi there, Good morning..."
    )
    
    if st.button("Get Random Salutation", type="primary"):
        if user_greeting.strip():
            salutation = get_random_salutation(user_greeting)
            st.success(salutation)
        else:
            st.warning("Please enter a greeting first!")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.info(f"**Current Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    with col2:
        st.info(f"**Lucky Number:** {random.randint(1, 100)}")

if __name__ == "__main__":
    main()