import streamlit as st


# ============================================================
# PROJECT 3: KUBEAI ENTERPRISE
# ============================================================


def render_diagram(source: str, caption: str | None = None) -> None:
    """Render a Graphviz DOT diagram using Streamlit."""
    st.graphviz_chart(source, use_container_width=True)
    if caption:
        st.caption(caption)


def render():
    st.set_page_config(
        page_title="Project 3: KubeAI Enterprise",
        page_icon="🤖",
        layout="wide",
    )

    st.header("Project 3: KubeAI Enterprise – Enterprise RAG & AI Knowledge Assistant")
    st.subheader("End-to-End Kubernetes-Based AI Platform")

    st.markdown("""
    KubeAI Enterprise is a containerized enterprise AI knowledge assistant
    built using Retrieval-Augmented Generation (RAG). Users upload documents,
    which are processed into semantic embeddings. The backend retrieves
    relevant content through vector search and uses it as context for a
    locally hosted Large Language Model (LLM).

    The platform combines Streamlit, FastAPI, PostgreSQL, Qdrant, Sentence
    Transformers, Docker, Kubernetes, and Qwen2.5-3B-Instruct inference on
    Apple Silicon. Application workloads and databases run in Kubernetes;
    model inference runs natively on the macOS host.
    """)
    st.info("Architecture diagrams are rendered with Streamlit Graphviz. Install the Python graphviz package and the Graphviz system executable in the deployment environment.")
    st.divider()

    # ============================================================
    # 1. OVERALL ARCHITECTURE
    # ============================================================
    st.markdown("### 1. KubeAI Enterprise – Overall Architecture")
    st.markdown("The complete request path from the browser through the application, data services, and native LLM inference.")
    render_diagram(r'''
digraph KubeAI_Overall {
  graph [rankdir=TB, bgcolor="transparent", pad="0.25", nodesep="0.35", ranksep="0.48", fontname="Helvetica", label="KubeAI Enterprise – Overall Architecture", labelloc=t, fontsize=20];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=10, color="#64748b", fillcolor="#eff6ff", margin="0.16,0.10"];
  edge [color="#64748b", penwidth=1.4, arrowsize=0.8];
  user [label="User / Web Browser\nUpload · Chat · History", fillcolor="#f1f5f9"];
  gateway [label="Traefik Gateway API\nExisting Gateway · HTTPRoute", fillcolor="#ede9fe"];
  frontend [label="Streamlit Frontend\nNamespace: kubeai-frontend", fillcolor="#dbeafe"];
  backend [label="FastAPI Backend\nNamespace: kubeai-backend\nDocument API · Chat API · RAG orchestration", fillcolor="#dcfce7"];
  qdrant [label="Qdrant\nVector embeddings · Similarity search\nkubeai_documents", fillcolor="#fef3c7"];
  postgres [label="PostgreSQL\nDocument metadata · Conversations · Messages", fillcolor="#ffedd5"];
  llm [label="Native macOS LLM endpoint\nQwen2.5-3B-Instruct-4bit\nOpenAI-compatible API :8001", fillcolor="#fce7f3"];
  user -> gateway -> frontend -> backend;
  backend -> qdrant [label="vector query / upsert"];
  backend -> postgres [label="metadata / history"];
  backend -> llm [label="prompt + retrieved context"];
  {rank=same; qdrant; postgres; llm;}
}
''', "The backend coordinates PostgreSQL, Qdrant, and the LLM. PostgreSQL and Qdrant are independent services.")

    st.divider()

    # ============================================================
    # 2. IMPLEMENTATION & DEPLOYMENT SEQUENCE
    # ============================================================
    st.markdown("### 2. Implementation & Kubernetes Deployment Sequence")
    st.markdown("The application was built incrementally. The Gateway API infrastructure already existed and was reused by KubeAI.")

    st.markdown("#### Step 1 – Kubernetes Infrastructure & Existing Gateway")
    st.markdown("""
    **Objective:** Prepare the application namespaces, storage support, and Kubernetes workload environment.

    - Docker Desktop Kubernetes v1.36.4.
    - Namespaces: `traefik`, `kubeai-database`, `kubeai-backend`, and `kubeai-frontend`.
    - Existing Traefik Gateway API infrastructure and HTTPRoute routing.
    - StorageClasses with local-path persistent storage support.

    **Platform components:** Docker Desktop, Kubernetes, Traefik 3.8.0,
    Gateway API, HTTPRoute, PersistentVolumes, and PersistentVolumeClaims.

    The Traefik Gateway and Gateway API setup were already configured before
    the KubeAI application workloads were deployed; this project reused them.
    """)
    render_diagram(r'''
digraph K8sFoundation {
  graph [rankdir=TB, bgcolor="transparent", pad="0.2", nodesep="0.35", ranksep="0.45", fontname="Helvetica", label="Kubernetes Infrastructure and Namespace Layout", labelloc=t, fontsize=18];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=10, color="#64748b", fillcolor="#eff6ff"];
  edge [color="#64748b", arrowsize=0.8];
  cluster [label="Docker Desktop Kubernetes v1.36.4", shape=folder, fillcolor="#f1f5f9"];
  gateway [label="Existing Traefik Gateway\nGatewayClass · Gateway · HTTPRoute", fillcolor="#ede9fe"];
  db [label="Namespace: kubeai-database\nPostgreSQL StatefulSet\nQdrant StatefulSet", fillcolor="#fef3c7"];
  be [label="Namespace: kubeai-backend\nFastAPI Deployment + Service", fillcolor="#dcfce7"];
  fe [label="Namespace: kubeai-frontend\nStreamlit Deployment + Service", fillcolor="#dbeafe"];
  storage [label="StorageClasses / PVCs\nPersistent data", fillcolor="#ffedd5"];
  cluster -> gateway; cluster -> db; cluster -> be; cluster -> fe;
  db -> storage [dir=both, label="persistent volumes"];
  {rank=same; db; be; fe;}
}
''')

    st.markdown("#### Step 2 – Database Layer Deployment")
    st.markdown("""
    **Objective:** Establish persistent storage for document metadata, vector
    embeddings, and conversation history. PostgreSQL and Qdrant were deployed
    as StatefulSets in the `kubeai-database` namespace.

    **PostgreSQL:** document metadata and processing status, conversation
    records, user/assistant messages, and timestamps. PostgreSQL version
    observed during validation: 16.6.

    **Qdrant:** document chunk embeddings and payloads, vector similarity
    search, and retrieval of relevant chunks. Collection: `kubeai_documents`.

    **Kubernetes resources:** StatefulSets, ClusterIP Services, headless
    Services, PersistentVolumeClaims, and persistent volumes.
    """)
    render_diagram(r'''
digraph Databases {
  graph [rankdir=LR, bgcolor="transparent", pad="0.2", nodesep="0.55", fontname="Helvetica", label="Database Architecture – Separate Data Responsibilities", labelloc=t, fontsize=18];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=10, color="#64748b", margin="0.18,0.12"];
  edge [color="#64748b", arrowsize=0.8];
  api [label="FastAPI Backend", fillcolor="#dcfce7"];
  pg [label="PostgreSQL StatefulSet\nService: postgres:5432\nRelational metadata\nConversations + messages", fillcolor="#ffedd5"];
  qd [label="Qdrant StatefulSet\nService: qdrant:6333\n384-dimension vectors\nDocument chunk payloads", fillcolor="#fef3c7"];
  api -> pg [label="SQL / persistence"];
  api -> qd [label="embedding upsert / query"];
}
''', "The backend accesses both databases through Kubernetes Services. Neither database is a substitute for the other.")

    st.markdown("#### Step 3 – Local LLM Inference Environment")
    st.markdown("""
    **Objective:** Configure local model inference without placing the LLM
    workload inside Kubernetes.

    - Model: `mlx-community/Qwen2.5-3B-Instruct-4bit`.
    - Hardware: Apple Silicon M3 Pro.
    - Inference tooling in the local environment: MLX / MLX-LM and a
      vLLM-Metal development environment.
    - OpenAI-compatible endpoint: `http://127.0.0.1:8001/v1`.
    - Kubernetes backend endpoint: `http://host.docker.internal:8001/v1`.

    The backend uses the OpenAI Python SDK to call the model endpoint.
    MLX/MLX-LM and vLLM-Metal are listed as technologies in the local
    inference environment; this diagram does not imply that separate
    inference servers are running simultaneously.
    """)
    render_diagram(r'''
digraph LLMHybrid {
  graph [rankdir=LR, bgcolor="transparent", pad="0.2", nodesep="0.45", fontname="Helvetica", label="Hybrid Inference – Kubernetes Backend to Native macOS Host", labelloc=t, fontsize=18];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=10, color="#64748b"];
  edge [color="#64748b", arrowsize=0.8];
  subgraph cluster_k8s { label="Docker Desktop Kubernetes"; color="#93c5fd"; style="rounded"; be [label="FastAPI Backend Pod\nOpenAI Python SDK", fillcolor="#dcfce7"]; }
  subgraph cluster_mac { label="macOS · Apple Silicon"; color="#f9a8d4"; style="rounded"; api [label="OpenAI-compatible API\nPort 8001", fillcolor="#fce7f3"]; model [label="Qwen2.5-3B-Instruct-4bit\nLocal model inference", fillcolor="#ede9fe"]; tools [label="MLX / MLX-LM\n(vLLM-Metal environment also available)", fillcolor="#f1f5f9"]; }
  be -> api [label="host.docker.internal:8001/v1"];
  api -> model [label="inference request"];
  tools -> model [style=dashed, arrowhead=none, label="runtime/tooling context"];
}
''', "Model inference is outside Kubernetes; the backend reaches the host through Docker Desktop's host.docker.internal address.")

    st.markdown("#### Step 4 – FastAPI Backend Deployment")
    st.markdown("""
    **Objective:** Build the central API, document processing, retrieval, and
    RAG orchestration layer.

    **Backend components:** FastAPI application, document API, chat API,
    document processor, embedding generator, Qdrant retriever, LLM service,
    PostgreSQL persistence, and liveness/readiness endpoints.

    **Document ingestion pipeline:**
    1. Receive uploaded files and validate extension/size.
    2. Extract text from PDF, DOCX, TXT, or Markdown.
    3. Split text into overlapping chunks.
    4. Generate 384-dimensional embeddings using `all-MiniLM-L6-v2`.
    5. Store vectors and chunk payloads in Qdrant.
    6. Store document metadata and processing status in PostgreSQL.

    **RAG question-answering pipeline:**
    1. Receive the user's question and conversation identifier.
    2. Load prior conversation history when applicable.
    3. Embed the question and query Qdrant for relevant chunks.
    4. Construct context from retrieved document content.
    5. Send the question, context, and relevant history to Qwen2.5.
    6. Persist the user and assistant messages in PostgreSQL.
    7. Return the answer and source references to the frontend.

    **Technology:** Python 3.11, FastAPI, Sentence Transformers,
    `all-MiniLM-L6-v2`, Qdrant Client, PostgreSQL, OpenAI Python SDK, Docker.

    **Important endpoints:**

    | Endpoint | Purpose |
    |---|---|
    | `/health/live` | Liveness check |
    | `/health/ready` | Dependency readiness |
    | `/api/documents/upload` | Upload documents |
    | `/api/documents/` | List documents |
    | `/api/chat/` | Send a chat message / list conversations by method |
    | `/api/chat/{conversation_id}` | Retrieve or delete a conversation by method |
    | `/api/system/info` | Application information |

    **Deployment:** namespace `kubeai-backend`, Deployment and Service
    `kubeai-backend`, container port `8000`.
    """)
    render_diagram(r'''
digraph Ingestion {
  graph [rankdir=LR, bgcolor="transparent", pad="0.2", nodesep="0.25", ranksep="0.35", fontname="Helvetica", label="Document Ingestion and Embedding Pipeline", labelloc=t, fontsize=18];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=9, color="#64748b", fillcolor="#eff6ff", margin="0.13,0.09"];
  edge [color="#64748b", arrowsize=0.7];
  upload [label="Upload\nPDF · DOCX · TXT · MD"];
  validate [label="Validate\nfile type · size"];
  extract [label="Extract text"];
  chunk [label="Chunk text\noverlap"];
  embed [label="Sentence Transformers\nall-MiniLM-L6-v2\n384 dimensions", fillcolor="#ede9fe"];
  qdrant [label="Qdrant\nVectors + chunk payloads", fillcolor="#fef3c7"];
  pg [label="PostgreSQL\nDocument metadata/status", fillcolor="#ffedd5"];
  upload -> validate -> extract -> chunk -> embed -> qdrant;
  validate -> pg [label="document record"];
  qdrant -> pg [style=dashed, label="processing status update"];
}
''')

    render_diagram(r'''
digraph RAG {
  graph [rankdir=TB, bgcolor="transparent", pad="0.2", nodesep="0.3", ranksep="0.38", fontname="Helvetica", label="RAG Question-Answering Pipeline", labelloc=t, fontsize=18];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=9, color="#64748b", fillcolor="#eff6ff", margin="0.14,0.09"];
  edge [color="#64748b", arrowsize=0.75];
  question [label="User question + conversation ID", fillcolor="#f1f5f9"];
  history [label="Load conversation history\nPostgreSQL", fillcolor="#ffedd5"];
  embed [label="Embed question\nall-MiniLM-L6-v2", fillcolor="#ede9fe"];
  retrieve [label="Similarity search\nQdrant"];
  context [label="Build prompt context\nretrieved document chunks"];
  llm [label="Qwen2.5 local inference\nOpenAI-compatible API", fillcolor="#fce7f3"];
  persist [label="Persist user + assistant messages\nPostgreSQL", fillcolor="#ffedd5"];
  response [label="Answer + source references\nStreamlit frontend", fillcolor="#dcfce7"];
  question -> history -> embed -> retrieve -> context -> llm -> persist -> response;
}
''', "The answer is generated using retrieved document context; source references are returned with the response.")

    st.markdown("#### Step 5 – Streamlit Frontend Deployment")
    st.markdown("""
    **Objective:** Provide the user interface for document management and
    conversational AI. The Streamlit frontend calls the FastAPI backend
    through Kubernetes internal service DNS.

    **Frontend features:** document upload (PDF, DOCX, TXT, Markdown),
    document listing and deletion, chat interface, new conversations,
    conversation history selection, loading/deleting conversations,
    and retrieved source references.

    **Configuration:**
    `BACKEND_URL=http://kubeai-backend.kubeai-backend.svc.cluster.local:8000`

    **Deployment:** namespace `kubeai-frontend`, Deployment and Service
    `kubeai-frontend`, container port `8501`.
    """)
    render_diagram(r'''
digraph AppFlow {
  graph [rankdir=LR, bgcolor="transparent", pad="0.2", nodesep="0.4", fontname="Helvetica", label="Frontend and Backend Application Flow", labelloc=t, fontsize=18];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=10, color="#64748b"];
  edge [color="#64748b", arrowsize=0.8];
  browser [label="User Browser", fillcolor="#f1f5f9"];
  streamlit [label="Streamlit Frontend\nPort 8501", fillcolor="#dbeafe"];
  fastapi [label="FastAPI Backend\nPort 8000\nREST APIs", fillcolor="#dcfce7"];
  pg [label="PostgreSQL\nHistory + metadata", fillcolor="#ffedd5"];
  qd [label="Qdrant\nSemantic retrieval", fillcolor="#fef3c7"];
  llm [label="Local LLM API\nmacOS host :8001", fillcolor="#fce7f3"];
  browser -> streamlit [label="HTTP / HTTPS"];
  streamlit -> fastapi [label="REST API / internal DNS"];
  fastapi -> pg; fastapi -> qd; fastapi -> llm;
}
''')

    st.markdown("#### Step 6 – Gateway API & Application Routing")
    st.markdown("""
    **Objective:** Expose the Streamlit application through the existing
    Traefik Gateway API infrastructure instead of relying on port-forwarding
    for normal browser access.

    **Routing components:** Traefik Gateway Controller, Gateway
    `traefik-gateway`, GatewayClass `traefik`, HTTPRoute, frontend Service,
    and the configured TLS certificate `local-apps-tls`.

    **Browser request path:** Browser → Traefik Gateway → HTTPRoute →
    `kubeai-frontend` Service → Streamlit Pod. The frontend then calls the
    backend through Kubernetes internal service DNS.
    """)
    render_diagram(r'''
digraph Network {
  graph [rankdir=LR, bgcolor="transparent", pad="0.2", nodesep="0.4", fontname="Helvetica", label="Application Networking and Gateway API Routing", labelloc=t, fontsize=18];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=9, color="#64748b"];
  edge [color="#64748b", arrowsize=0.8];
  browser [label="Browser", fillcolor="#f1f5f9"];
  gateway [label="Traefik Gateway\ntraefik-gateway", fillcolor="#ede9fe"];
  route [label="HTTPRoute\nhost/path match", fillcolor="#e0e7ff"];
  svc [label="Service\nkubeai-frontend:8501", fillcolor="#dbeafe"];
  pod [label="Streamlit Pod\nkubeai-frontend", fillcolor="#dcfce7"];
  be [label="FastAPI Service\nkubeai-backend:8000", fillcolor="#dcfce7"];
  browser -> gateway -> route -> svc -> pod;
  pod -> be [label="internal REST API call", style=dashed];
}
''', "The Gateway API routes external browser traffic to the frontend. Frontend-to-backend traffic stays on Kubernetes service networking.")

    st.markdown("#### Step 7 – Integration & End-to-End Validation")
    st.markdown("""
    **Objective:** Validate the complete document-to-answer workflow.

    Validation covered PostgreSQL and Qdrant connectivity, collection
    readiness, backend liveness/readiness, embedding generation, document
    upload and processing, vector insertion, semantic retrieval, LLM
    inference, chat API, conversation persistence, frontend history, source
    references, and Kubernetes service-to-service communication.

    **Verified example:** A question about Role-Based Access Control was
    answered using retrieved document chunks. A follow-up question was
    also tested using persisted conversation history. This demonstrates
    document-grounded conversational retrieval; it does not mean that
    KubeAI currently enforces JWT authentication or backend RBAC.
    """)
    render_diagram(r'''
digraph Validation {
  graph [rankdir=LR, bgcolor="transparent", pad="0.2", nodesep="0.28", ranksep="0.35", fontname="Helvetica", label="End-to-End Validation Workflow", labelloc=t, fontsize=18];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=9, color="#64748b", fillcolor="#eff6ff", margin="0.13,0.09"];
  edge [color="#64748b", arrowsize=0.7];
  db [label="1. Database readiness\nPostgreSQL + Qdrant"];
  health [label="2. Backend health\nlive + ready"];
  upload [label="3. Upload document\nPDF / DOCX / TXT / MD"];
  process [label="4. Process + embed\n384-dimensional vectors"];
  retrieve [label="5. Semantic retrieval\nQdrant results"];
  answer [label="6. LLM response\nQwen2.5 + context"];
  persist [label="7. Persist chat\nPostgreSQL"];
  ui [label="8. Frontend verification\nanswer + sources + history", fillcolor="#dcfce7"];
  db -> health -> upload -> process -> retrieve -> answer -> persist -> ui;
}
''')

    st.divider()

    # ============================================================
    # 3. TECHNOLOGY STACK
    # ============================================================
    st.markdown("### 3. Complete Technology Stack")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("##### Frontend & Backend")
        st.write("- Python 3.11")
        st.write("- Streamlit")
        st.write("- FastAPI")
        st.write("- REST APIs")
        st.write("- OpenAI Python SDK")
        st.write("- Requests")
        st.write("- Uvicorn")
    with col2:
        st.markdown("##### AI, LLM & Data")
        st.write("- Retrieval-Augmented Generation")
        st.write("- Qwen2.5-3B-Instruct-4bit")
        st.write("- MLX / MLX-LM")
        st.write("- vLLM / vLLM-Metal environment")
        st.write("- Sentence Transformers")
        st.write("- Hugging Face")
        st.write("- all-MiniLM-L6-v2")
        st.write("- 384-dimensional embeddings")
        st.write("- Semantic search")
        st.write("- Qdrant")
        st.write("- PostgreSQL")
        st.write("- Document processing")
    with col3:
        st.markdown("##### Infrastructure & DevOps")
        st.write("- Docker / Docker Desktop")
        st.write("- Kubernetes v1.36.4")
        st.write("- StatefulSets")
        st.write("- Deployments")
        st.write("- ClusterIP / Headless Services")
        st.write("- ConfigMaps / Secrets")
        st.write("- PVs / PVCs")
        st.write("- Gateway API / HTTPRoute")
        st.write("- Traefik 3.8.0")
        st.write("- macOS / Apple Silicon")
    st.divider()

    # ============================================================
    # 4. KUBERNETES DEPLOYMENT TOPOLOGY
    # ============================================================
    st.markdown("### 4. Kubernetes Deployment Topology")
    st.markdown("""
    | Namespace | Kubernetes Resource | Application |
    |---|---|---|
    | `traefik` | Gateway Controller | Traefik |
    | `traefik` | Gateway / HTTPRoute | `traefik-gateway` / KubeAI route |
    | `kubeai-database` | StatefulSet + Service | PostgreSQL |
    | `kubeai-database` | StatefulSet + Service | Qdrant |
    | `kubeai-backend` | Deployment + Service | FastAPI Backend |
    | `kubeai-frontend` | Deployment + Service | Streamlit Frontend |

    **Important:** The LLM inference endpoint is hosted natively on macOS,
    outside the Kubernetes cluster. The backend connects to it using
    `host.docker.internal`; it is not a Kubernetes Deployment or Service.
    """)
    render_diagram(r'''
digraph Topology {
  graph [rankdir=TB, compound=true, bgcolor="transparent", pad="0.2", nodesep="0.35", ranksep="0.5", fontname="Helvetica", label="KubeAI Kubernetes Workload Topology", labelloc=t, fontsize=18];
  node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=9, color="#64748b"];
  edge [color="#64748b", arrowsize=0.75];
  subgraph cluster_traefik { label="Namespace: traefik (pre-existing)"; style="rounded"; color="#c4b5fd"; gw [label="Traefik Controller\nGateway + HTTPRoute", fillcolor="#ede9fe"]; }
  subgraph cluster_frontend { label="Namespace: kubeai-frontend"; style="rounded"; color="#93c5fd"; fs [label="Service: kubeai-frontend:8501", fillcolor="#dbeafe"]; fp [label="Deployment / Streamlit Pod", fillcolor="#dbeafe"]; fs -> fp; }
  subgraph cluster_backend { label="Namespace: kubeai-backend"; style="rounded"; color="#86efac"; bs [label="Service: kubeai-backend:8000", fillcolor="#dcfce7"]; bp [label="Deployment / FastAPI Pod", fillcolor="#dcfce7"]; bs -> bp; }
  subgraph cluster_db { label="Namespace: kubeai-database"; style="rounded"; color="#fcd34d"; pg [label="PostgreSQL StatefulSet\npostgres-0", fillcolor="#ffedd5"]; qd [label="Qdrant StatefulSet\nqdrant-0", fillcolor="#fef3c7"]; }
  host [label="macOS Host\nLocal LLM API :8001", fillcolor="#fce7f3"];
  gw -> fs; fp -> bs [label="internal DNS"]; bp -> pg; bp -> qd; bp -> host [label="host.docker.internal"];
}
''')
    st.divider()

    # ============================================================
    # 5. CORE CAPABILITIES
    # ============================================================
    st.markdown("### 5. Core Platform Capabilities")
    capabilities = [
        "Multi-format document ingestion: PDF, DOCX, TXT, and Markdown",
        "Automated text extraction and overlapping document chunking",
        "384-dimensional semantic embedding generation",
        "Vector storage and similarity search using Qdrant",
        "Retrieval-Augmented Generation (RAG)",
        "Local Qwen2.5-3B-Instruct inference using Apple Silicon",
        "OpenAI-compatible LLM integration",
        "Context-aware conversational question answering",
        "Persistent conversation and message history",
        "Document source references and retrieval scores",
        "PostgreSQL-based document and conversation persistence",
        "Kubernetes-based container orchestration",
        "Persistent database workloads using StatefulSets",
        "Gateway API-based frontend access",
        "Health checks and service readiness validation",
    ]
    for capability in capabilities:
        st.markdown(f"✓ {capability}")
    st.divider()

    # ============================================================
    # 6. ENGINEERING DECISIONS
    # ============================================================
    st.markdown("### 6. Key Engineering Decisions & Achievements")
    st.markdown("""
    **1. Separation of application and database workloads**

    Used dedicated Kubernetes namespaces to organize frontend, backend,
    and database services.

    **2. Persistent data architecture**

    Used PostgreSQL and Qdrant StatefulSets to maintain relational metadata,
    conversation records, and vector data.

    **3. Hybrid AI deployment architecture**

    Kept model inference on native Apple Silicon while deploying the
    application and databases in Kubernetes.

    **4. Independent data and retrieval services**

    Used PostgreSQL for relational data and Qdrant for vector similarity
    search, selecting each database for its appropriate role.

    **5. Context-aware conversational AI**

    Implemented retrieval-based question answering with conversation
    history and document source references.

    **6. Kubernetes-native application networking**

    Used Kubernetes Services for internal communication and the existing
    Gateway API with Traefik for frontend routing.

    **7. Containerized application delivery**

    Built separate Docker images for the Streamlit frontend and FastAPI
    backend and deployed them as Kubernetes workloads.
    """)
    st.divider()

    # ============================================================
    # 7. FUTURE ENHANCEMENTS
    # ============================================================
    st.markdown("### 7. Future Enhancements")
    st.markdown("""
    The following are potential extensions beyond the implementation
    described above:

    - JWT-based authentication and user identity management.
    - Backend-enforced Role-Based Access Control (RBAC).
    - Multi-user and tenant-isolated document access.
    - Production-grade TLS and secrets-management improvements.
    - GPU-enabled LLM inference on a dedicated Linux/Kubernetes cluster.
    - Horizontal scaling and autoscaling of application services.
    - Observability using Prometheus and Grafana.
    - CI/CD automation for frontend and backend image delivery.
    - GitOps deployment using Argo CD.
    - Distributed inference with dedicated model-serving infrastructure.

    These are roadmap items and should not be confused with features already
    verified in the current implementation. In particular, JWT authentication
    and backend-enforced RBAC are not claimed as implemented here.
    """)
    st.divider()

    st.success(
        "KubeAI Enterprise: Document ingestion, semantic retrieval, "
        "conversational AI, persistent storage, and Kubernetes-based "
        "application deployment implemented and validated."
    )


if __name__ == "__main__":
    render()
