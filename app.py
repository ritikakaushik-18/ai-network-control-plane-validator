import streamlit as st
from config_parser import parse_config
from validator import validate_router
from groq_ai import explain_issue

st.set_page_config(
    page_title="Network Control Plane Validator",
    layout="wide"
)

# ---------- HEADER ----------
st.title("Network Control Plane Validator")
st.caption("Configuration Parsing • Routing Validation • AI Diagnostics (Groq)")

st.divider()

# ---------- SIDEBAR ----------
with st.sidebar:
    st.header("System Overview")
    st.markdown("""
    **Core Modules**
    - Config Parser  
    - Control Plane Model  
    - Validation Engine  
    - AI Diagnostic Layer  
    """)
    st.info("Designed for Networking & AI Infrastructure Prototyping")

# ---------- FILE UPLOAD ----------
st.header("Upload Router Configuration")

uploaded_file = st.file_uploader("Upload Cisco-style .txt file", type=["txt"])

if uploaded_file:
    config_text = uploaded_file.read().decode("utf-8")

    col1, col2 = st.columns([1.2, 1])

    # ---------- CONFIG VIEW ----------
    with col1:
        st.subheader("Configuration")
        st.code(config_text, language="text")

    # ---------- PARSED STATE ----------
    with col2:
        router = parse_config(config_text)
        issues = validate_router(router)

        st.subheader("Parsed Control Plane State")

        st.markdown("**Interfaces**")
        for name, iface in router.interfaces.items():
            st.write(f"- {name}: {iface}")

        st.markdown("**Routes**")
        for route in router.routes:
            st.write(f"- {route['destination']} → {route['next_hop']}")

    st.divider()

    # ---------- VALIDATION ----------
    st.header("Validation Results")

    if issues:
        st.error("Configuration issues detected")

        for issue in issues:
            st.write(f"• {issue}")

            if st.button(f"Run AI Diagnostic for: {issue}"):
                with st.spinner("Analyzing..."):
                    try:
                        explanation = explain_issue(issue, config_text)
                        st.subheader("AI Diagnostic Report")
                        st.write(explanation)
                    except Exception as e:
                        st.error(f"AI service error: {e}")
    else:
        st.success("No configuration issues detected")
