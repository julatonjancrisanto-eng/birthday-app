import streamlit as st

# Set page title
st.set_page_config(page_title="Happy Birthday!", page_icon="🎂")

st.title("📩 You have a special delivery!")

# Logic for the "Envelope"
if 'opened' not in st.session_state:
    st.session_state.opened = False

if not st.session_state.opened:
    # This acts as your envelope
    st.image("https://cdn-icons-png.flaticon.com/512/6624/6624311.png", width=200)
    if st.button("Click to Slide Open 💌"):
        st.session_state.opened = True
        st.rerun()

if st.session_state.opened:
    st.balloons()
    st.header("🎉 Happy Birthday!")
    
    # Message for the birthday boy
    st.write("""
    To the best birthday boy ever! 
    I hope your day is filled with joy, laughter, and lots of cake.
    """)

    # Display Photos (Replace these URLs with your own photo links)
    col1, col2 = st.columns(2)
    with col1:
        st.image("https://via.placeholder.com/300", caption="Birthday Boy 1")
    with col2:
        st.image("https://via.placeholder.com/300", caption="Birthday Boy 2")
        
    if st.button("Close Envelope"):
        st.session_state.opened = False
        st.rerun()