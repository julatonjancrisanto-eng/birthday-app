import streamlit as st

st.set_page_config(page_title="Happy Birthday!", page_icon="🎂")

if 'opened' not in st.session_state:
    st.session_state.opened = False

if not st.session_state.opened:
    st.title("📩 A message for you...")
    st.image("https://cdn-icons-png.flaticon.com/512/6624/6624311.png", width=200)
    if st.button("Open Envelope 💌"):
        st.session_state.opened = True
        st.rerun()

if st.session_state.opened:
    st.balloons()
    st.header("🎉 Happy Birthday!")
    st.write("Hope your day is amazing!")
    # Placeholder image - you can change this link later!
    st.image("https://via.placeholder.com/400", caption="Birthday Boy")
    if st.button("Close"):
        st.session_state.opened = False
        st.rerun()
      
