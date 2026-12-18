import streamlit as st
from utils.image_utils import show_image, image_path, list_images


# ============================================================
# PROJECT 3: KUBEAI ENTERPRISE
# ============================================================
def render():
    st.set_page_config(
        page_title="Project 3: KubeAI Enterprise",
        page_icon="🤖",
        layout="wide"
    )

    st.header("Project 3: KubeAI Enterprise – Enterprise RAG & AI Knowledge Assistant")
    st.subheader("End-to-End Kubernetes-Based AI Platform")

    st.markdown("""
    KubeAI Enterprise is a containerized enterprise AI knowledge
    assistant built using Retrieval-Augmented Generation (RAG).

    The platform allows users to upload documents, process and
    convert them into semantic embeddings, retrieve relevant
    information through vector search, and interact with a locally
    hosted Large Language Model (LLM).

    The application combines Streamlit, FastAPI, PostgreSQL,
    Qdrant, Sentence Transformers, Kubernetes, Docker, and
    Qwen2.5-3B-Instruct inference running on Apple Silicon.

    The infrastructure was built incrementally, starting with
    persistent database services, followed by the backend,
    frontend, and application routing.
    """)


    st.divider()

    # ============================================================
    # 1. OVERALL ARCHITECTURE
    # ============================================================

    st.markdown("### 1. KubeAI Enterprise – Overall Architecture")

    st.markdown("""
    <div style="
        border:1px solid #64748b;
        border-radius:12px;
        padding:16px;
        text-align:center;
        margin-bottom:10px;">
        <h4>👤 User / Web Browser</h4>
        Document Upload · AI Chat · Conversation History
    </div>

    <div style="text-align:center;font-size:22px;">⬇️</div>

    <div style="
        border:1px solid #64748b;
        border-radius:12px;
        padding:16px;
        text-align:center;
        margin-bottom:10px;">
        <h4>🌐 Traefik Gateway API</h4>
        Kubernetes Gateway · HTTPRoute · Application Routing
    </div>

    <div style="text-align:center;font-size:22px;">⬇️</div>

    <div style="
        border:1px solid #64748b;
        border-radius:12px;
        padding:16px;
        text-align:center;
        margin-bottom:10px;">
        <h4>🖥️ Streamlit Frontend</h4>
        <b>Namespace: kubeai-frontend</b><br>
        Document Management · Chat Interface · Conversation History
    </div>

    <div style="text-align:center;font-size:22px;">⬇️ REST API</div>

    <div style="
        border:1px solid #64748b;
        border-radius:12px;
        padding:16px;
        text-align:center;
        margin-bottom:10px;">
        <h4>⚙️ FastAPI Backend</h4>
        <b>Namespace: kubeai-backend</b><br>
        REST APIs · Document Processing · Embeddings · RAG Orchestration
    </div>

    <div style="text-align:center;font-size:22px;">⬇️</div>

    <div style="
        display:flex;
        flex-wrap:wrap;
        gap:10px;
        margin-bottom:10px;">
        <div style="
            flex:1;min-width:180px;
            border:1px solid #64748b;
            border-radius:12px;
            padding:15px;text-align:center;">
            <h4>🔎 Qdrant</h4>
            <b>kubeai-database</b><br>
            Vector Database<br>
            Semantic Search<br>
            Collection: kubeai_documents
        </div>
        <div style="
            flex:1;min-width:180px;
            border:1px solid #64748b;
            border-radius:12px;
            padding:15px;text-align:center;">
            <h4>🗄️ PostgreSQL</h4>
            <b>kubeai-database</b><br>
            Document Metadata<br>
            Conversations<br>
            Messages
        </div>
    </div>

    <div style="text-align:center;font-size:22px;">⬇️ LLM API Request</div>

    <div style="
        border:1px solid #64748b;
        border-radius:12px;
        padding:16px;
        text-align:center;">
        <h4>🧠 Local LLM Inference</h4>
        Qwen2.5-3B-Instruct-4bit<br>
        MLX · MLX-LM · vLLM-Metal<br>
        Apple Silicon · macOS Host<br>
        OpenAI-Compatible API · Port 8001
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "Note: PostgreSQL and Qdrant are independent data services. "
        "The backend communicates with both and calls the LLM inference "
        "endpoint running outside Kubernetes on the macOS host."
    )

    st.divider()

    # ============================================================
    # 2. DEPLOYMENT ORDER
    # ============================================================

    st.markdown("### 2. Implementation & Kubernetes Deployment Sequence")

    st.markdown("""
    The project was implemented in stages. Each layer was tested
    before proceeding to the next one.
    """)

    # STEP 1

    st.markdown("#### Step 1 – Kubernetes Infrastructure & Gateway")

    st.markdown("""
    **Objective:** Prepare the Kubernetes environment and application routing.

    - Docker Desktop Kubernetes cluster.
    - Kubernetes namespaces and resource organization.
    - Traefik Gateway API infrastructure.
    - Gateway and HTTPRoute configuration.
    - Kubernetes StorageClasses and persistent storage support.

    **Platform components:**
    - Kubernetes v1.36.4
    - Docker Desktop
    - Traefik 3.8.0
    - Gateway API
    - HTTPRoute
    - Local-path persistent storage

    **Namespaces:**
    - traefik
    - kubeai-database
    - kubeai-backend
    - kubeai-frontend

    The Gateway API infrastructure was already configured before
    the application workloads were deployed.
    """)

    st.divider()

    # STEP 2

    st.markdown("#### Step 2 – Database Layer Deployment")

    st.markdown("""
    **Objective:** Establish persistent storage for documents,
    vector embeddings, and conversation history.

    We created the `kubeai-database` namespace and deployed
    PostgreSQL and Qdrant as Kubernetes StatefulSets.
    """)

    st.markdown("""
    <div style="
        display:flex;gap:10px;flex-wrap:wrap;">
        <div style="
            flex:1;min-width:180px;
            border:1px solid #64748b;
            border-radius:10px;padding:14px;">
            <h4>🗄️ PostgreSQL</h4>
            <b>StatefulSet: postgres</b><br>
            Pod: postgres-0<br>
            Port: 5432<br>
            Version: PostgreSQL 16.6<br>
            Persistent storage
        </div>
        <div style="
            flex:1;min-width:180px;
            border:1px solid #64748b;
            border-radius:10px;padding:14px;">
            <h4>🔎 Qdrant</h4>
            <b>StatefulSet: qdrant</b><br>
            Pod: qdrant-0<br>
            Port: 6333 / 6334<br>
            Collection: kubeai_documents<br>
            Persistent storage
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    **PostgreSQL responsibilities:**
    - Document metadata and processing status.
    - Conversation records.
    - User and assistant messages.
    - Conversation timestamps and history.

    **Qdrant responsibilities:**
    - Store document embeddings.
    - Store document chunk payloads.
    - Perform similarity-based vector retrieval.
    - Return relevant document chunks to the backend.

    **Kubernetes resources:**
    - StatefulSets
    - ClusterIP Services
    - Headless Services
    - PersistentVolumeClaims
    - Persistent Volumes
    """)

    st.divider()

    # STEP 3

    st.markdown("#### Step 3 – Local LLM Inference Environment")

    st.markdown("""
    **Objective:** Configure a locally hosted LLM for AI response generation.

    Instead of hosting the LLM inside Kubernetes, we configured
    native macOS inference on the Apple Silicon machine.

    **Model and inference stack:**
    - Qwen2.5-3B-Instruct-4bit
    - MLX
    - MLX-LM
    - vLLM-Metal
    - OpenAI-compatible API
    - Apple M3 Pro

    **Inference endpoint:**

    `http://127.0.0.1:8001/v1`

    The Kubernetes backend accesses the host inference endpoint through:

    `http://host.docker.internal:8001/v1`

    The OpenAI Python SDK connects the FastAPI backend to the
    locally hosted model.

    This design separates application orchestration from model
    inference and avoids deploying the LLM as a Kubernetes workload.
    """)

    st.divider()

    # STEP 4

    st.markdown("#### Step 4 – FastAPI Backend Deployment")

    st.markdown("""
    **Objective:** Build the central application and RAG orchestration layer.

    We developed the backend using Python and FastAPI, containerized
    it with Docker, and deployed it to the `kubeai-backend` namespace.

    **Backend components:**
    - FastAPI application
    - Document API
    - Chat API
    - Document processor
    - Embedding generator
    - Qdrant retriever
    - LLM integration service
    - PostgreSQL conversation persistence
    - Health and readiness endpoints

    **Document ingestion pipeline:**

    1. Receive uploaded documents.
    2. Validate file type and size.
    3. Extract text from PDF, DOCX, TXT, and Markdown.
    4. Split extracted text into overlapping chunks.
    5. Generate 384-dimensional embeddings.
    6. Store vectors and payloads in Qdrant.
    7. Store document metadata and processing status in PostgreSQL.

    **RAG question-answering pipeline:**

    1. Receive a user's question.
    2. Load relevant conversation history.
    3. Generate a query embedding.
    4. Retrieve relevant document chunks from Qdrant.
    5. Build the LLM context using retrieved content.
    6. Send the question and context to Qwen2.5.
    7. Generate the response.
    8. Persist the conversation and answer in PostgreSQL.
    9. Return the answer and source references to the frontend.

    **Backend technology:**
    - Python 3.11
    - FastAPI
    - Sentence Transformers
    - all-MiniLM-L6-v2
    - Qdrant Client
    - PostgreSQL
    - OpenAI Python SDK
    - Docker

    **Important API endpoints:**

    | Endpoint | Purpose |
    |---|---|
    | `/health/live` | Liveness check |
    | `/health/ready` | Dependency readiness |
    | `/api/documents/upload` | Upload documents |
    | `/api/documents/` | List documents |
    | `/api/chat/` | Send chat message |
    | `/api/chat/{conversation_id}` | Retrieve conversation |
    | `/api/system/info` | Application information |

    **Deployment:**
    - Namespace: kubeai-backend
    - Deployment: kubeai-backend
    - Service: kubeai-backend
    - Container port: 8000
    """)

    st.divider()

    # STEP 5

    st.markdown("#### Step 5 – Streamlit Frontend Deployment")

    st.markdown("""
    **Objective:** Develop the user interface for document management
    and conversational AI.

    We built the frontend using Streamlit and connected it to
    the FastAPI backend through Kubernetes internal DNS.

    **Frontend features:**
    - Document upload interface.
    - PDF, DOCX, TXT, and Markdown support.
    - Document listing and management.
    - Conversational AI chat interface.
    - New conversation creation.
    - Conversation history dropdown.
    - Existing conversation loading.
    - Conversation deletion.
    - Retrieved source references.
    - Chat message history.

    **Frontend configuration:**

    `BACKEND_URL=http://kubeai-backend.kubeai-backend.svc.cluster.local:8000`

    **Deployment:**
    - Namespace: kubeai-frontend
    - Deployment: kubeai-frontend
    - Service: kubeai-frontend
    - Container port: 8501
    - Framework: Streamlit
    """)

    st.divider()

    # STEP 6

    st.markdown("#### Step 6 – Gateway API & Application Routing")

    st.markdown("""
    **Objective:** Expose the Streamlit application through the
    existing Traefik Gateway API infrastructure.

    Instead of relying on Kubernetes port-forwarding for normal
    application access, we configured application routing through
    HTTPRoute.

    **Routing components:**
    - Traefik Gateway Controller
    - Gateway: traefik-gateway
    - GatewayClass: traefik
    - HTTPRoute
    - Frontend Kubernetes Service
    - TLS certificate: local-apps-tls

    **Request flow:**

    Browser → Traefik Gateway → HTTPRoute →
    kubeai-frontend Service → Streamlit Pod

    The frontend then communicates with the FastAPI backend
    through Kubernetes internal service DNS.
    """)

    st.divider()

    # STEP 7

    st.markdown("#### Step 7 – Integration & End-to-End Validation")

    st.markdown("""
    **Objective:** Validate the complete document-to-answer workflow.

    We tested the platform layer by layer:

    - PostgreSQL connectivity.
    - Qdrant connectivity and collection readiness.
    - Backend liveness and readiness.
    - Embedding generation.
    - Document upload and processing.
    - Vector insertion and semantic retrieval.
    - LLM inference through the OpenAI-compatible endpoint.
    - Chat API and conversation persistence.
    - Frontend conversation history.
    - Source references in generated answers.
    - Kubernetes service-to-service communication.

    **Verified example:**

    Question: "What is Role-Based Access Control?"

    The backend retrieved relevant document chunks from Qdrant,
    passed the retrieved context to Qwen2.5, and returned a
    document-grounded answer with source references.

    A follow-up question was also tested using the existing
    conversation history.
    """)

    st.divider()

    # ============================================================
    # 3. TECHNOLOGY STACK
    # ============================================================

    st.markdown("### 3. Complete Technology Stack")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("##### Frontend & Backend")
        st.divider()
        st.write("- Python")
        st.write("- Streamlit")
        st.write("- FastAPI")
        st.write("- REST APIs")
        st.write("- OpenAI Python SDK")
        st.write("- Requests")
        st.write("- Uvicorn")

    with col2:
        st.markdown("##### AI, LLM & Data")
        st.divider()
        st.write("- RAG")
        st.write("- Qwen2.5-3B-Instruct")
        st.write("- MLX")
        st.write("- MLX-LM")
        st.write("- vLLM")
        st.write("- vLLM-Metal")
        st.write("- Sentence Transformers")
        st.write("- Hugging Face")
        st.write("- all-MiniLM-L6-v2")
        st.write("- Embeddings")
        st.write("- Semantic Search")
        st.write("- Qdrant")
        st.write("- PostgreSQL")
        st.write("- Document Processing")

    with col3:
        st.markdown("##### Infrastructure & DevOps")
        st.divider()
        st.write("- Docker")
        st.write("- Docker Desktop")
        st.write("- Kubernetes")
        st.write("- StatefulSets")
        st.write("- Deployments")
        st.write("- Services")
        st.write("- ConfigMaps")
        st.write("- Secrets")
        st.write("- Persistent Volumes")
        st.write("- PersistentVolumeClaims")
        st.write("- Gateway API")
        st.write("- HTTPRoute")
        st.write("- Traefik")
        st.write("- macOS")
        st.write("- Apple Silicon")

    st.divider()

    # ============================================================
    # 4. KUBERNETES DEPLOYMENT TOPOLOGY
    # ============================================================

    st.markdown("### 4. Kubernetes Deployment Topology")

    st.markdown("""
    | Namespace | Kubernetes Resource | Application |
    |---|---|---|
    | traefik | Gateway Controller | Traefik |
    | traefik | Gateway | traefik-gateway |
    | kubeai-database | StatefulSet | PostgreSQL |
    | kubeai-database | StatefulSet | Qdrant |
    | kubeai-backend | Deployment | FastAPI Backend |
    | kubeai-backend | Service | kubeai-backend |
    | kubeai-frontend | Deployment | Streamlit Frontend |
    | kubeai-frontend | Service | kubeai-frontend |

    **Important architecture decision:**

    The LLM inference server runs natively on macOS rather than
    inside Kubernetes. The backend connects to it through
    `host.docker.internal`.
    """)

    st.divider()

    # ============================================================
    # 5. CORE CAPABILITIES
    # ============================================================

    st.markdown("### 5. Core Platform Capabilities")

    capabilities = [
        "Multi-format document ingestion: PDF, DOCX, TXT, and Markdown",
        "Automated text extraction and document chunking",
        "384-dimensional semantic embedding generation",
        "Vector storage and similarity search using Qdrant",
        "Retrieval-Augmented Generation (RAG)",
        "Local Qwen2.5-3B LLM inference using Apple Silicon",
        "OpenAI-compatible LLM integration",
        "Context-aware conversational question answering",
        "Persistent conversation and message history",
        "Document source references and retrieval scores",
        "PostgreSQL-based document and conversation persistence",
        "Kubernetes-based container orchestration",
        "Persistent database workloads using StatefulSets",
        "Gateway API-based frontend access",
        "Health checks and service readiness validation"
    ]

    for capability in capabilities:
        st.markdown(f"✓ {capability}")

    st.divider()

    # ============================================================
    # 6. PROJECT ENGINEERING HIGHLIGHTS
    # ============================================================

    st.markdown("### 6. Key Engineering Decisions & Achievements")

    st.markdown("""
    **1. Separation of application and database workloads**

    Used separate Kubernetes namespaces to organize the frontend,
    backend, and database services.

    **2. Persistent data architecture**

    Used PostgreSQL and Qdrant StatefulSets to maintain document
    metadata, conversation records, and vector data.

    **3. Hybrid AI deployment architecture**

    Kept the LLM inference workload on native Apple Silicon while
    deploying the application and databases in Kubernetes.

    **4. Independent data and retrieval services**

    Used PostgreSQL for relational data and Qdrant for vector
    similarity search, choosing each database for its appropriate role.

    **5. Context-aware conversational AI**

    Implemented retrieval-based question answering with conversation
    history and document source references.

    **6. Kubernetes-native application networking**

    Used Kubernetes Services for internal communication and
    Gateway API with Traefik for frontend routing.

    **7. Containerized application delivery**

    Built separate Docker images for the Streamlit frontend and
    FastAPI backend and deployed them as Kubernetes workloads.
    """)

    st.divider()

    # ============================================================
    # 7. IMPLEMENTATION STATUS & FUTURE ENHANCEMENTS
    # ============================================================

    st.markdown("### 7. Future Enhancements")

    st.markdown("""
    The following are potential extensions beyond the implementation
    described above:

    - JWT-based authentication and user identity management.
    - Backend-enforced Role-Based Access Control (RBAC).
    - Multi-user and tenant-isolated document access.
    - Production-grade TLS and secrets management.
    - GPU-enabled LLM inference on a dedicated Linux/Kubernetes cluster.
    - Horizontal scaling and autoscaling of application services.
    - Observability using Prometheus and Grafana.
    - CI/CD automation for frontend and backend image delivery.
    - GitOps deployment using Argo CD.
    - Distributed inference with dedicated model-serving infrastructure.

    These are roadmap items and should not be confused with
    features already verified in the current implementation.
    """)

    st.divider()

    st.success(
        "KubeAI Enterprise: Successfully integrated document ingestion, "
        "semantic retrieval, conversational AI, persistent storage, "
        "and Kubernetes-based application deployment."
    )
