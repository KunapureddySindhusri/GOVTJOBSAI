import streamlit as st
import os
import json
# Import your exact file mapping module
from chatbot import ask_bot_offline

# 1. Page Configuration and Layout Structure
st.set_page_config(page_title="BTechGovtAI", page_icon="⚡", layout="wide")

# ADVANCED FORCED BRAND VISUAL OVERRIDES
st.markdown("""
<style>
    .stApp { background-color: #F8F9FA; }
    
    /* Conversation Bubble Element Formats Blueprint Layout */
    .user-msg-container { display: flex; justify-content: flex-end !important; margin-bottom: 15px; }
    .user-bubble {
        background-color: #0D6EFD !important; color: white !important;
        padding: 12px 18px; border-radius: 18px 18px 4px 18px;
        max-width: 70%; box-shadow: 0px 2px 5px rgba(0,0,0,0.05);
        font-family: 'Segoe UI', Tahoma, sans-serif;
    }
    
    .bot-msg-container { display: flex; justify-content: flex-start !important; margin-bottom: 15px; }
    .bot-bubble {
        background-color: #FFFFFF !important; color: #212529 !important;
        border: 1px solid #E2E8F0; padding: 14px 20px;
        border-radius: 18px 18px 18px 4px; max-width: 70%;
        box-shadow: 0px 2px 5px rgba(0,0,0,0.03);
    }

    /* Red Action Submission Button Lock Formatting Rules */
    button[data-testid="stChatInputSubmitButton"] {
        background-color: #D32F2F !important; color: white !important; border-radius: 50% !important;
        width: 38px !important; height: 38px !important;
    }
    button[data-testid="stChatInputSubmitButton"]:hover { background-color: #B71C1C !important; }

    div[data-testid="stChatInput"] { padding-bottom: 20px !important; }
</style>
""", unsafe_allow_html=True)

# 2. Stateful Memory Initialization (Ensuring session data tracking is fully responsive)
if "sessions" not in st.session_state:
    st.session_state.sessions = {"New Career Consultation": []}
if "current_session" not in st.session_state:
    st.session_state.current_session = "New Career Consultation"
if "delete_confirm_target" not in st.session_state:
    st.session_state.delete_confirm_target = None

# --- SIDEBAR COMPONENT INTERFACES DESIGN ---
with st.sidebar:
    st.markdown("""
    <div style='display: flex; align-items: center; gap: 8px; margin-bottom: 2px; margin-top: -15px;'>
        <span style='font-size: 24px;'>⚡</span>
        <div style='font-size: 22px; font-weight: 700; color: #1E293B; letter-spacing: -0.5px;'>BTechGovtAI</div>
    </div>
    <span style='color: #64748B; font-size: 12px; display:block; margin-left: 2px; margin-bottom: 25px;'>Engineering Career Gateway Portal</span>
    """, unsafe_allow_html=True)
    
    if st.button("➕ New Chat", use_container_width=True, type="primary"):
        if "New Career Consultation" not in st.session_state.sessions:
            st.session_state.sessions["New Career Consultation"] = []
        st.session_state.current_session = "New Career Consultation"
        st.session_state.delete_confirm_target = None
        st.rerun()

    st.markdown("---")
    st.markdown("🔍 **RECENT CHATS**")
    st.markdown("<span style='font-size:11px; text-transform:uppercase; color:#94A3B8; font-weight:700;'>Consultation History</span>", unsafe_allow_html=True)
    
    # 3. Sidebar History Interaction Loop Blocks
    for session_key in list(st.session_state.sessions.keys()):
        col_name, col_trash = st.columns([0.76, 0.24])
        is_active = (session_key == st.session_state.current_session)
        
        with col_name:
            btn_style = ("📌 " if is_active else "📄 ") + session_key
            if st.button(btn_style, key=f"nav_{session_key}", use_container_width=True):
                st.session_state.current_session = session_key
                st.session_state.delete_confirm_target = None
                st.rerun()
                
        with col_trash:
            if st.button("🗑️", key=f"del_btn_{session_key}"):
                st.session_state.delete_confirm_target = session_key
                st.rerun()
        
        # Inline Confirmation Dialog Block 
        if st.session_state.delete_confirm_target == session_key:
            st.markdown(f"<div style='background-color:#FFF5F5; padding:6px; border-radius:6px; border:1px solid #FEB2B2; margin-top:2px; text-align:center;'><span style='color:#C53030; font-size:12px; font-weight:bold;'>Confirm Delete?</span></div>", unsafe_allow_html=True)
            col_yes, col_no = st.columns([0.5, 0.5])
            with col_yes:
                if st.button("Yes", key=f"conf_yes_{session_key}", use_container_width=True, type="primary"):
                    del st.session_state.sessions[session_key]
                    if not st.session_state.sessions:
                        st.session_state.sessions = {"New Career Consultation": []}
                    st.session_state.current_session = list(st.session_state.sessions.keys())[0]
                    st.session_state.delete_confirm_target = None
                    st.rerun()
            with col_no:
                if st.button("No", key=f"conf_no_{session_key}", use_container_width=True):
                    st.session_state.delete_confirm_target = None
                    st.rerun()
                
    st.markdown("---")
    if st.button("🚨 Clear All Global Sessions", use_container_width=True, type="secondary"):
        st.session_state.sessions = {"New Career Consultation": []}
        st.session_state.current_session = "New Career Consultation"
        st.session_state.delete_confirm_target = None
        st.rerun()

# --- MAIN CHAT SYSTEM DISPATCH PANELS ---
st.markdown("""
<div style="text-align: center; margin-top: -5px; margin-bottom: 5px;">
    <h3 style="color: #1E293B; font-weight: 700; font-family: 'Segoe UI', sans-serif; letter-spacing: -0.5px;">
        ⚡ BTechGovtAI Console
    </h3>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr style='margin-top:0px; margin-bottom:20px; border-color:#E2E8F0;' />", unsafe_allow_html=True)

# Safety Fallback Configuration Rules Check
if st.session_state.current_session not in st.session_state.sessions:
    st.session_state.current_session = list(st.session_state.sessions.keys())[0]

current_chat_history = st.session_state.sessions[st.session_state.current_session]

# RENDER CHAT STREAM DIALOGS HISTORICAL TRACKING LINES
for chat in current_chat_history:
    if chat["role"] == "user":
        st.markdown(f'<div class="user-msg-container"><div class="user-bubble">🧑‍💻 <b>You:</b><br/>{chat["content"]}</div></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-msg-container"><div class="bot-bubble">🤖 <b>BTechGovtAI Agent:</b><br/>{chat["content"]}</div></div>', unsafe_allow_html=True)

# CLEAN HORIZONTAL INPUT CORE FIELD (Fully Operational Text Interface)
user_prompt = st.chat_input("Ask about B.Tech eligibility engineering sector jobs configs...")

# 4. FIXED ACTION CONTROLLER: DYNAMIC LOOKUP LOGIC PASSING PURE TEXT VARIANCE VALUES
if user_prompt and user_prompt.strip() != "":
    # Immediately log user payload interaction record
    current_chat_history.append({"role": "user", "content": user_prompt})
    
    # Execution Spinner indicator display layer
    with st.spinner("Searching structural database records..."):
        try:
            # FIXING THE MAIN CALL LOGIC PIPELINE: Forcing string format validation mapping inputs
            raw_input_string = str(user_prompt).strip()
            
            # Executing your offline function query processing
            reply = ask_bot_offline(raw_input_string)
            
            # Safety verification check boundary logic layers
            if not reply or str(reply).strip() == "":
                reply = "I'm sorry, I couldn't find a direct information metric matching that criteria inside the reference profile structures."
                
        except Exception as query_pipeline_error:
            reply = f"System Error reading data information parameters: {str(query_pipeline_error)}"
    
    # Feed responses metrics structure back into user interface stream arrays
    current_chat_history.append({"role": "assistant", "content": reply})
    st.session_state.sessions[st.session_state.current_session] = current_chat_history

    # Inferred dynamic title management setup blocks
    if st.session_state.current_session == "New Career Consultation" and len(current_chat_history) >= 2:
        words_array = user_prompt.strip().split()
        inferred_title = " ".join(words_array[:3]).title()
        if len(inferred_title) > 22:
            inferred_title = inferred_title[:19] + "..."
            
        if inferred_title not in st.session_state.sessions:
            st.session_state.sessions[inferred_title] = current_chat_history
            del st.session_state.sessions["New Career Consultation"]
            st.session_state.current_session = inferred_title
            
    st.rerun()

   
    
