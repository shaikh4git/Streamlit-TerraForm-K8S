import streamlit as st
from utils.image_utils import show_image, image_path, list_images

def render():

    st.header("Project 3: AI/ML Ops : Enterprise RAG & AI Knowledge Assistant")
    st.subheader("KubeAI Enterprise Architecture")

    st.markdown("""
    ### About KubeAI Enterprise

    KubeAI Enterprise is a containerized AI knowledge platform
    that combines document ingestion, semantic retrieval,
    conversational AI and persistent storage.
    """)

    st.divider()

    st.markdown("### Application Architecture")

    st.markdown("""
    <div style="
        border:1px solid #64748b;
        border-radius:12px;
        padding:18px;
        text-align:center;
        margin-bottom:12px;">
        <h3>🖥️ Streamlit Frontend</h3>
        Document Upload · Chat · History · Sources
    </div>

    <div style="text-align:center;font-size:25px;">⬇️</div>

    <div style="
        border:1px solid #64748b;
        border-radius:12px;
        padding:18px;
        text-align:center;
        margin-bottom:12px;">
        <h3>⚙️ FastAPI Backend</h3>
        REST APIs · Document Processing · RAG Orchestration
    </div>

    <div style="text-align:center;font-size:25px;">⬇️</div>

    <div style="
        display:flex;
        gap:12px;
        flex-wrap:wrap;
        margin-bottom:12px;">
        <div style="
            flex:1;min-width:180px;
            border:1px solid #64748b;
            border-radius:12px;
            padding:18px;text-align:center;">
            <h3>📚 Qdrant</h3>
            Vector Search
        </div>
        <div style="
            flex:1;min-width:180px;
            border:1px solid #64748b;
            border-radius:12px;
            padding:18px;text-align:center;">
            <h3>🗄️ PostgreSQL</h3>
            Metadata & Chat History
        </div>
    </div>

    <div style="text-align:center;font-size:25px;">⬇️</div>

    <div style="
        border:1px solid #64748b;
        border-radius:12px;
        padding:18px;
        text-align:center;">
        <h3>🧠 LLM Inference</h3>
        Qwen2.5-3B-Instruct-4bit
        <br>
        vLLM-Metal · MLX · Apple Silicon
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Technology Stack")

    
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("##### Frontend & Backend")
    st.divider()
    st.write("- Streamlit")
    st.write("- FastAPI")
    st.write("- Python")

with col2:
    st.markdown("##### AI & Data")
    st.divider()
    st.write("- Qwen2.5-3B-Instruct")
    st.write("- MLX / vLLM")
    st.write("- Sentence Transformers")
    st.write("- RAG")
    st.write("- Qdrant")
    st.write("- PostgreSQL")

with col3:
    st.markdown("##### Infrastructure")
    st.divider()
    st.write("- Docker")
    st.write("- Kubernetes")
    st.write("- StatefulSets & Deployments")
    st.write("- Gateway API")
    st.write("- HTTPRoute")
    st.write("- Traefik")


    st.divider()

    st.markdown("### Core Capabilities")

    capabilities = [
        "Multi-format document ingestion",
        "Automated text extraction and chunking",
        "384-dimensional semantic embeddings",
        "Vector-based document retrieval",
        "Context-aware conversational RAG",
        "Persistent conversation history",
        "Document source references",
        "Kubernetes-based application deployment",
    ]

    for capability in capabilities:
        st.markdown(f"✓ {capability}")

