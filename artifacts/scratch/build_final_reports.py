import json
from pathlib import Path
from PIL import Image as PILImage

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image as RLImage,
    PageBreak,
    Preformatted,
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT

REPO = Path(r"C:\Users\admin\Downloads\Legacy_final")
REPORT_DIR = REPO / "docs" / "final_report"
SHOTS = REPORT_DIR / "screenshots"
DIAGS = REPORT_DIR / "diagrams"
EVIDENCE = REPORT_DIR / "evidence"

DOCX_PATH = REPORT_DIR / "Legacy_Modernization_Complete_Project_Report.docx"
PDF_PATH = REPORT_DIR / "Legacy_Modernization_Complete_Project_Report.pdf"


def read_excerpt(rel_path: str, start: int, end: int) -> str:
    p = REPO / rel_path
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    slice_lines = lines[max(0, start - 1): min(len(lines), end)]
    return "\n".join(f"{i:4d}: {line}" for i, line in enumerate(slice_lines, start=start))


def build_sections():
    """Return ordered list of structured section dicts covering all 35 required sections."""
    # Exact verified values from files and runtime evidence
    ai_status = json.loads((EVIDENCE / "ai_status.json").read_text(encoding="utf-8"))
    ui_summary = json.loads((EVIDENCE / "live_ui_walkthrough_summary.json").read_text(encoding="utf-8"))

    sections = []

    def sec(num, title, blocks):
        sections.append({"num": num, "title": title, "blocks": blocks})

    # 1. Cover page (handled specially in builders, also listed)
    # 2. Project title and abstract
    sec(2, "Project Title and Abstract", [
        ("h2", "Project Title"),
        ("p", "Legacy Code Modernization Platform — Secure, Intelligent and Scalable (LegacyForge)"),
        ("h2", "Abstract"),
        ("p", (
            "Enterprise legacy software systems written in Java EE, COBOL, legacy Python, PHP, or monolithic frameworks "
            "pose high maintenance costs, security risks, and skill-shortage bottlenecks. LegacyForge is a full-stack, "
            "six-agent modernization platform designed to automate repository intake, deterministic AST and security analysis, "
            "current-state architecture reconstruction, human-gated target-stack planning, technology-neutral code generation, "
            "and multi-dimensional validation."
        )),
        ("p", (
            "Built on a React 18 + TypeScript + Vite 5 frontend and a Django 5.2 + Django REST Framework backend backed by "
            "PostgreSQL 18 and LangGraph 1.2 orchestration, the platform enforces two explicit Human-in-the-Loop (HITL) approval "
            "gates with automated rejection routing and rework loops. A defining architectural strength verified during live execution "
            "is its deterministic-first design: even with external LLM calls disabled (AI_PROVIDER=disabled), all six agents execute "
            "end-to-end using Tree-sitter parsers across 11 languages, coverage-aware security scanners, Mermaid/SVG diagram builders, "
            "an Intermediate Representation (ApplicationIR) with 11 registered target adapters, and an evidence-based QA validation engine."
        )),
    ])

    # 3. Executive summary
    sec(3, "Executive Summary", [
        ("p", (
            "This report documents a complete architectural audit, local environment setup, live PostgreSQL-backed execution, "
            "browser walkthrough, and multi-suite test verification of the Legacy Code Modernization Platform at "
            "C:\\Users\\admin\\Downloads\\Legacy_final. All findings are grounded strictly in inspected source files, database schemas, "
            "live HTTP API responses, 29 real Edge browser screenshots, and automated test logs."
        )),
        ("table", ["Dimension", "Verified Observation", "Evidence"], [
            ["Backend Stack", "Python 3.11.16, Django 5.2.20, DRF 3.18.3, LangGraph 1.2.25, LangChain 1.5.2", "backend/.venv, backend/requirements.txt"],
            ["Frontend Stack", "React 18.3.1, TypeScript 5.9.3, Vite 5.4.21, Axios 1.20.0, Mermaid 10.9.8", "frontend/package.json, npm list"],
            ["Database & Persistence", "PostgreSQL 18.6 (24 tables: 9 api_*, 3 state/LLM, 4 LangGraph checkpoints, 8 Django)", "psql \\dt, manage.py check_database"],
            ["Live E2E Workflow", "Uploaded spring_petclinic_subset.zip -> Agents 1-3 -> Gate 1 Reject/Rework (Agent 3) -> Gate 1 Approve (Django 5.0 + React 18 + PostgreSQL) -> Agent 4 -> Gate 2 Approve -> Agent 5 (68 files) -> Agent 6 (96% PASS) -> ZIP Export (69 entries)", "Request 32c46881-f0d0-4846-ac4e-4315c7b47ffe, 29 screenshots"],
            ["Pytest Suite", "1,116 executed: 1,113 passed, 3 known failures, 2 live_ai deselected (0 new failures)", "evidence/pytest_run.log"],
            ["Django API Suite", "153 executed: 142 passed, 11 known failures (0 new failures)", "evidence/django_api_tests.log"],
            ["Frontend Tests & Build", "Node tests: 14/16 passed (2 known in agent1Display); tsc --noEmit & vite build passed (3,197 modules)", "evidence/frontend_node_tests.log"],
            ["Unverified / Blocked", "Live Azure OpenAI calls (no credentials), Docker Compose build (Docker not installed), Azure App Service deployment", "AI_PROVIDER=disabled during run"],
        ]),
    ])

    # 4. Problem statement
    sec(4, "Problem Statement", [
        ("p", (
            "Organizations operating mission-critical legacy codebases face three compounding challenges: (1) undocumented "
            "architectures and hidden business rules scattered across monolithic files; (2) high risk of regression or incomplete "
            "feature parity when manually rewriting applications to modern cloud-native stacks; and (3) opaque 'black-box' AI code "
            "generators that hallucinate files, skip human architectural oversight, or omit verification evidence."
        )),
        ("p", (
            "Modernization therefore requires a structured pipeline that separates deterministic evidence collection from optional "
            "LLM enrichment, enforces human checkpoints before irreversible planning and code generation decisions, preserves domain "
            "rules in a technology-neutral Intermediate Representation, and empirically validates every generated endpoint, entity, and rule."
        )),
    ])

    # 5. Project objectives
    sec(5, "Project Objectives", [
        ("bullets", [
            "Ingest legacy repositories safely via local folder upload, archive upload (ZIP/TAR), or allow-listed public HTTPS Git URLs.",
            "Perform deterministic structural parsing (Tree-sitter + fallback parsers), security scanning, technical debt detection, and knowledge graph construction.",
            "Reconstruct verifiable current-state architecture models, Mermaid/SVG diagrams, and Markdown documentation.",
            "Enforce two human-in-the-loop approval checkpoints (Architecture + Target Stack selection at Gate 1; Migration Plan at Gate 2) with targeted rejection rework.",
            "Support multi-target modernization via a neutral ApplicationIR and pluggable framework adapters (Django, FastAPI, Spring Boot, Quarkus, Express, NestJS, ASP.NET Core, Laravel, Gin, Ktor, React).",
            "Validate generated applications across syntax, build/startup, API parity, database schema, business rule preservation, unit tests, and Docker readiness with transparent confidence scoring.",
            "Persist workflow state, audit logs, LLM caches, and artifacts durably in PostgreSQL and structured artifact directories.",
        ]),
    ])

    # 6. Proposed solution
    sec(6, "Proposed Solution", [
        ("p", (
            "LegacyForge implements a six-agent stateful orchestration pipeline coordinated by LangGraph (StateGraph) and "
            "OrchestratorService. Agents 1, 2, and 3 build an evidence-backed understanding of the legacy repository before pausing "
            "at Approval Gate 1. A human architect reviews the architecture diagrams and selects an Application Scope (Full Stack, "
            "Backend Only, or Frontend Only), Frontend Target, Backend Target, and Database Strategy (Migrate, Preserve, or Stateless) "
            "with real-time server compatibility validation. Agent 4 then runs a 4R assessment (Retain/Refactor/Replace/Decompose) and "
            "generates a phased migration plan, pausing at Approval Gate 2. Upon approval, Agent 5 extracts a DomainContext and "
            "ApplicationIR to generate target code, tests, CI workflows, and Dockerfiles, and Agent 6 executes multi-level validation "
            "and packages the verified deliverables for ZIP export."
        )),
    ])

    # 7. Scope and limitations
    sec(7, "Scope and Limitations", [
        ("h2", "Verified Implemented Scope"),
        ("bullets", [
            "Repository intake for local folders, ZIP/TAR archives, and public GitHub/GitLab/Bitbucket/Azure DevOps HTTPS URLs.",
            "Tree-sitter AST parsing for Python, Java, C#, JavaScript, TypeScript, C, C++, Go, PHP, Kotlin, SQL, plus COBOL fallback.",
            "Full 6-agent pipeline with deterministic execution and two interactive approval gates with rejection rework.",
            "11 registered target adapters (10 backend + React 18/TypeScript frontend) and ZIP export with MANIFEST.json.",
        ]),
        ("h2", "Observed Limitations"),
        ("bullets", [
            "Public workspace model: Authentication and per-user authorization are intentionally disabled in settings.py (AllowAny); any caller shares the workspace.",
            "Background threads are in-process (daemon=False Python threads in background_executor.py); an abrupt server restart interrupts in-flight threads without automatic resume.",
            "Live Azure OpenAI enrichment could not be exercised because no Azure OpenAI credentials exist in the workspace.",
            "AgentExecution rows are not written for Agents 1 and 2 during start_workflow(), causing /analysis/<id>/history to show NOT_REACHED for Agents 1-2 unless reworked.",
        ]),
    ])

    # 8. Requirements and prerequisites
    sec(8, "Requirements and Prerequisites", [
        ("table", ["Prerequisite", "Repository Requirement", "Verified Local Version / Status", "Notes"], [
            ["Python Runtime", "Python 3.11+", "CPython 3.11.16 (via uv)", "Global Python 3.14.7 had conflicting package; isolated backend/.venv created with 3.11.16"],
            ["Node.js & npm", "Node.js 20+ (README)", "Node v24.21.0, npm 11.19.0", "Frontend builds and runs cleanly"],
            ["PostgreSQL", "PostgreSQL 14+ (required outside tests)", "PostgreSQL 18.6 (x64-windows)", "Isolated local cluster initialized on 127.0.0.1:5433"],
            ["Git CLI", "Git on PATH (for GitHub intake)", "git version 2.55.0.windows.5", "Dulwich is also included for pure-Python clone fallback"],
            ["Docker (Optional)", "Docker & Docker Compose", "Not installed locally", "Verified docker-compose.yml and Dockerfiles by inspection only"],
            ["Azure OpenAI (Optional)", "AZURE_OPENAI_* env vars", "Not configured (AI_PROVIDER=disabled)", "Deterministic pipeline runs without credentials"],
        ]),
    ])

    # 9. Technology stack with verified versions
    sec(9, "Technology Stack with Verified Versions", [
        ("h2", "Backend & AI Dependencies (Verified from backend/.venv)"),
        ("table", ["Category", "Package", "Verified Version", "Role in Platform"], [
            ["Web Framework", "Django / djangorestframework / django-cors-headers", "5.2.20 / 3.18.3 / 4.9.0", "REST API, ORM, migrations, CORS"],
            ["AI & Orchestration", "langgraph / langchain / langchain-core / langchain-openai", "1.2.25 / 1.5.2 / 1.9.0 / 1.8.6", "StateGraph workflow, ChatModel & prompt abstractions"],
            ["Checkpointing", "langgraph-checkpoint-postgres / langgraph-checkpoint-sqlite", "3.2.1 / 3.1.3", "PostgreSQL graph checkpoint persistence"],
            ["Database Drivers", "psycopg / psycopg2-binary / SQLAlchemy", "3.3.9 / 2.9.13 / 2.1.9", "PostgreSQL connectivity"],
            ["AST Parsing", "tree-sitter (+ 11 language grammars)", "0.27.0", "Java, Python, C#, JS, TS, C, C++, Go, PHP, Kotlin, SQL"],
            ["Schemas & Config", "pydantic / PyYAML / python-dotenv", "2.14.4 / 6.0.4 / 1.2.4", "Contracts, YAML catalogs, .env loading"],
            ["Git & HTTP", "dulwich / httpx / requests", "1.2.22 / 0.29.0 / 2.34.2", "Repository cloning and HTTP clients"],
            ["Server & Testing", "gunicorn / pytest / pytest-asyncio / pytest-cov", "27.0.1 / 9.2.0 / 1.5.0 / 7.1.0", "WSGI serving and test execution"],
        ]),
        ("h2", "Frontend Dependencies (Verified from npm list --depth=0)"),
        ("table", ["Package", "Verified Version", "Role in Platform"], [
            ["react / react-dom", "18.3.1", "Component UI rendering"],
            ["typescript", "5.9.3", "Static type checking (tsc --noEmit)"],
            ["vite / @vitejs/plugin-react", "5.4.21 / 4.7.0", "Dev server, /api proxy, production bundler"],
            ["react-router-dom", "6.30.6", "Client-side routing (/dashboard, /analysis/*)"],
            ["axios", "1.20.0", "HTTP API client with FormData and Blob download support"],
            ["mermaid", "10.9.8", "Architecture and dependency diagram rendering"],
            ["react-markdown / lucide-react / tailwindcss", "9.1.0 / 0.294.0 / 3.4.19", "Documentation rendering, iconography, utility styling"],
        ]),
    ])

    # 10. Complete repository structure
    sec(10, "Complete Repository Structure", [
        ("p", (
            "The repository tree below excludes generated/dependency directories (node_modules, .venv, __pycache__, .git, dist, "
            "media, artifacts). Full 799-line tree saved at docs/final_report/evidence/clean_repo_tree.txt."
        )),
        ("code", (
            "./\n"
            "  .env.example              # Local environment variable template\n"
            "  .gitlab-ci.yml            # 7-stage GitLab CI/CD pipeline (validate -> test -> build -> Azure deploy)\n"
            "  README.md                 # Primary repository overview\n"
            "  conftest.py               # Pytest root configuration, SQLite test DB isolation, _no_live_ai fixture\n"
            "  pyproject.toml            # Package metadata and pytest configuration\n"
            "  backend/\n"
            "    Dockerfile / startup.sh / requirements.txt / manage.py\n"
            "    config/                 # Django settings.py, urls.py, asgi.py, wsgi.py\n"
            "    api/                    # REST views, serializers, 12 models, 7 migrations, upload_service, tests\n"
            "    app/\n"
            "      adapters/             # TargetAdapterRegistry + 11 target adapters + renderers\n"
            "      agents/               # agent_runner.py + agent1/ .. agent6/\n"
            "      config/               # technologies.yaml, confidence_thresholds.yaml\n"
            "      core/                 # ApplicationIR, ProjectManifest, universal_governance, git_policy, paths\n"
            "      langchain_layer/      # llm_factory, prompt_manager, structured_output, cache, audit_tracker, status\n"
            "      orchestration/        # graph.py, nodes.py, service.py, state.py, routing.py, state_store.py, checkpointer.py\n"
            "      utils/                # openai_client, config_loader, file_utils, path_utils\n"
            "  frontend/\n"
            "    Dockerfile / nginx.conf / package.json / vite.config.ts / tsconfig.json\n"
            "    src/                    # App.tsx, api/, components/ (agents, approval, architecture, workflow), hooks/, pages/, types/, utils/\n"
            "    tests/                  # agent1/agent1Display.test.ts, api/resolveApiBase.test.ts\n"
            "  deploy/                   # Azure non-secret identifier config.env\n"
            "  deployment/               # docker-compose.yml (db, migrate, backend, frontend)\n"
            "  docs/                     # architecture/, contracts/, deployment/, prompts/, reports/, final_report/\n"
            "  scripts/                  # ci/ (known_failures_gate.py, preflight.py), diagnostics/, live/, manual_tests/\n"
            "  tests/                    # unit/, integration/, orchestration/, agent6/, fixtures/ (sample repos & COBOL/JavaEE demos)"
        )),
    ])

    # 11. Detailed folder and file explanations
    sec(11, "Detailed Folder and File Explanations", [
        ("table", ["Path", "Purpose & Key Contents"], [
            ["backend/config/settings.py", "Loads root .env, enforces SECRET_KEY and PostgreSQL outside debug/tests, configures DRF AllowAny + PublicThrottle/HeavyThrottle, CORS regexes, and 2MB/200MB upload limits."],
            ["backend/api/views.py & urls.py", "Defines 23 HTTP routes across health probes, intake uploads, synchronous /analyze/, async /orchestration/*, Gate 1/2 approvals, compatibility checks, analyses history, and ZIP export."],
            ["backend/api/models.py", "12 Django models (AnalysisRecord, AgentExecution, ApprovalRecord, RejectionHistory, ArtifactMetadata, WorkflowTransition, WorkflowStateSnapshot, LLMResponseCacheEntry, LLMInvocationAudit, Team, TeamMembership, UploadedRepository)."],
            ["backend/api/upload_service.py", "Validates uploaded folders, ZIP/TAR archives (zip-bomb <=100:1, no symlinks, path traversal guard, extension allowlist), and public Git clones via dulwich/git."],
            ["backend/app/orchestration/", "Contains StateGraph (graph.py), node execution (nodes.py), HTTP continuation service (service.py), deterministic routing (routing.py), PostgreSQL state store (state_store.py), checkpointer factory (checkpointer.py), and compatibility validator (compatibility.py)."],
            ["backend/app/agents/agent1..6/", "Six specialized agent packages implementing source intake, code/security analysis, architecture docs, 4R planning, IR-driven codegen, and multi-level validation."],
            ["backend/app/adapters/", "TargetAdapterRegistry with universal string normalization (TargetStackNormalizer) and 11 concrete code-generation adapters."],
            ["backend/app/langchain_layer/", "Unified AI integration: LangChainModelFactory, PromptManager (10 versioned prompts), StructuredOutputManager, PostgreSQL-backed cache & audit tracker, and runtime status builder."],
            ["frontend/src/", "React 18 SPA with Dashboard, NewAnalysis, WorkflowDashboard, AnalysisDetailPage, ApprovalGate, 6 AgentPanels, ArchitectureViewer, DependencyGraphModal, and AiIntegrationStatusPanel."],
            ["scripts/ci/", "CI pipeline scripts: preflight.py, known_failures_gate.py, package_backend.py, check_url.py."],
        ]),
    ])

    # 12. High-level architecture
    sec(12, "High-Level Architecture", [
        ("p", (
            "The platform separates user interaction (React SPA), API orchestration and protection (Django REST), stateful multi-agent "
            "execution (LangGraph + AgentRunner), AI provider abstraction (LangChain), and durable storage (PostgreSQL + ARTIFACT_ROOT). "
            "Figure 1 illustrates the verified system architecture."
        )),
        ("img", str(DIAGS / "09_reference_high_level_architecture_reconstruction.png"), "Figure A (Reconstructed Reference): High-Level Platform Architecture (Diagram A reconstruction; original binary image unavailable in workspace).", 6.5),
        ("p", (
            "Notice on Reference Diagrams: Neither original image file for Diagram A or Diagram B exists in C:\\Users\\admin\\Downloads\\Legacy_final "
            "or conversation attachments. Diagram A above is transparently labeled as a reconstruction strictly matching the supplied reference "
            "specification, explaining data flow top-to-bottom and left-to-right from the React 18/Vite SPA -> Django REST API & AgentRunner -> "
            "LangGraph Orchestrator -> Agents 1-6 + Gates 1/2 + rework loops -> Tree-sitter parsers, Storage/Checkpointing, and LangChain layer "
            "(LLM Factory, Prompt Manager, Structured Output, Cache, Audit) -> optional Azure OpenAI / OpenAI."
        )),
        ("img", str(DIAGS / "01_overall_system_architecture.png"), "Figure 1: Verified Implementation System Architecture (grounded in README.md, views.py, graph.py, and settings.py).", 6.6),
    ])

    # 13. Detailed system architecture
    sec(13, "Detailed System Architecture", [
        ("p", (
            "At the module level, incoming HTTP requests traverse RequestSizeLimitMiddleware and DRF throttles before reaching "
            "views.py. Synchronous analysis (/api/analyze/) runs Agent 1 and Agent 2 inline, whereas full modernization workflows "
            "(/api/orchestration/start/) initialize an AnalysisRecord and spawn a non-daemon background thread via BackgroundExecutor. "
            "Agent 5 consumes a technology-neutral ApplicationIR produced from Agent 2 evidence and dispatches generation to the "
            "resolved TargetFrameworkAdapter."
        )),
        ("img", str(DIAGS / "03_backend_service_and_agents.png"), "Figure 2: Backend Service, Orchestration, Agent, Adapter, and Core Module Architecture.", 6.6),
    ])

    # 14. Frontend architecture and implementation
    sec(14, "Frontend Architecture and Implementation", [
        ("p", (
            "The frontend is a TypeScript React 18 SPA bootstrapped by src/main.tsx and routed in src/App.tsx across four routes: "
            "/dashboard (Dashboard), /analysis/new (NewAnalysis), /analysis/:requestId (WorkflowDashboard), and "
            "/analysis/:requestId/history (AnalysisDetailPage). All HTTP communication flows through the singleton AnalysisApi class in "
            "frontend/src/api/analysisApi.ts, which resolves its base URL via resolveApiBase() (empty string in local dev to use Vite's "
            "/api proxy, or explicit VITE_API_BASE_URL for cross-origin or production builds)."
        )),
        ("table", ["Frontend Module", "Responsibility", "Backend Endpoints Consumed"], [
            ["src/pages/Dashboard.tsx", "Displays recent analyses cards with status, current stage, approval badges, and rejection summaries.", "GET /api/analyses/"],
            ["src/pages/NewAnalysis.tsx", "Drag-and-drop folder, ZIP/TAR picker, and GitHub HTTPS URL intake; triggers async workflow.", "POST /api/uploads/{repository,zip,github}/, POST /api/orchestration/start/"],
            ["src/pages/WorkflowDashboard.tsx", "Polls workflow status (4s active, 15s waiting), auto-scrolls on rework, renders AI status, timeline, Agent 1-6 panels, and Gate 1/2.", "GET /api/orchestration/<id>/status/, POST .../approve2/"],
            ["src/components/approval/ApprovalGate.tsx", "Multi-layer Gate 1 configurator (Scope, Frontend, Backend, DB Strategy), debounced compatibility check, and rejection form.", "GET .../options/, POST .../validate-configuration/, POST .../approve/, POST .../reject/"],
            ["src/components/workflow/AiIntegrationStatusPanel.tsx", "Displays provider, verified connection state, per-agent LangChain evidence matrix, and cache stats.", "GET /api/orchestration/<id>/ai-status/"],
            ["src/components/agents/Agent1..6Panel.tsx", "Specialized result panels: Tree-sitter file/symbol explorer, 9-section Agent 2 + DependencyGraphModal, Agent 3 ArchitectureViewer, Agent 4 6-tab planner, Agent 5 file list + ZIP download, Agent 6 QA tabs.", "GET /api/orchestration/<id>/export/"],
            ["src/pages/AnalysisDetailPage.tsx", "Audit history view showing overview, timeline, approvals, rejections, transitions, and Agent panels.", "GET /api/analyses/<id>/"],
        ]),
        ("p", (
            "Note on UI vs. Backend Findings: During live inspection, three minor frontend observations were recorded: (1) Sidebar.tsx "
            "exists as an unused component (Layout.tsx uses a top navbar instead); (2) AiIntegrationStatusPanel.tsx labels the cache "
            "box 'SQLite Tier' even though the backend persists cache rows in PostgreSQL; and (3) Agent2Panel.tsx displays a "
            "'LangChain ChatModel Enhanced' pill whenever project_overview is present, while correctly rendering an amber "
            "'LLM provider is not configured; deterministic analysis was used' notice underneath."
        )),
    ])

    # 15. Backend architecture and implementation
    sec(15, "Backend Architecture and Implementation", [
        ("p", (
            "The Django backend (backend/config/settings.py) enforces strict production guards: when DEBUG is False, it requires "
            "SECRET_KEY, PostgreSQL, AI_PROVIDER=azure_openai, and writable ARTIFACT_ROOT / UPLOAD_ROOT paths. Public API abuse "
            "controls include RequestSizeLimitMiddleware (2 MB JSON, 200 MB upload, chunked upload rejection), PublicThrottle (600/min), "
            "HeavyThrottle (20/hour), and MAX_ACTIVE_WORKFLOWS=5."
        )),
        ("p", (
            "UploadService (backend/api/upload_service.py) enforces strict intake security: traversal segment rejection ('..', drive "
            "letters), extension allowlisting (ALLOWED_EXTENSIONS), extensionless binary sniffing (null-byte check over first 8 KB), "
            "symlink/hardlink refusal in archives, zip-bomb protection (compression ratio <= 100:1, <= 10,000 members, <= 500 MB expanded), "
            "and public HTTPS-only Git cloning on allow-listed hosts (github.com, gitlab.com, bitbucket.org, dev.azure.com)."
        )),
        ("img", str(DIAGS / "02_request_lifecycle.png"), "Figure 3: End-to-End Request Lifecycle from Frontend Intake to Export.", 6.5),
    ])

    # 16. Database schema and persistence
    sec(16, "Database Schema and Persistence", [
        ("p", (
            "PostgreSQL is the authoritative relational database in all non-test executions (SQLite is permitted only when Django's test "
            "runner or pytest sets is_testing / FORCE_SQLITE_TESTS=1). During this investigation, an isolated local PostgreSQL 18.6 "
            "cluster was initialized on 127.0.0.1:5433, migrated across all 7 api migrations (0001–0007), initialized with LangGraph "
            "checkpoint tables via setup_checkpointer, and verified via check_database and psql \\dt (24 tables total)."
        )),
        ("table", ["Table Name", "Django Model / Owner", "Cols", "Primary Purpose"], [
            ["api_analysisrecord", "api.AnalysisRecord", "27", "Root workflow record: request_id (UK), status, stages, approval1/2, target_stack, agent1..6_output JSONB"],
            ["api_agentexecution", "api.AgentExecution", "15", "Versioned agent run history (revision, is_current, SUPERSEDED tracking, duration, output_data)"],
            ["api_approvalrecord", "api.ApprovalRecord", "10", "Human decision log for APPROVAL_1 and APPROVAL_2 (decision, feedback, target_stack)"],
            ["api_rejectionhistory", "api.RejectionHistory", "10", "Structured rework tracking (agent, section, reason, revision, PENDING->RESOLVED)"],
            ["api_artifactmetadata", "api.ArtifactMetadata", "12", "Metadata and storage_path pointers to Mermaid/SVG/Markdown/code files in ARTIFACT_ROOT"],
            ["api_workflowtransition", "api.WorkflowTransition", "8", "Stage transition audit log (from_stage -> to_stage, status, details JSONB)"],
            ["api_uploaded_repositories", "api.UploadedRepository", "4", "Records valid uploads inside UPLOAD_ROOT (folder | archive | github) checked at /start/"],
            ["api_teams / api_team_memberships", "api.Team / TeamMembership", "3 / 5", "Retained for admin CLI commands; not enforced in public workspace"],
            ["workflow_state_snapshots", "api.WorkflowStateSnapshot", "4", "Durable JSONB OrchestratorState keyed by request_id (replaces legacy workflow_state.db)"],
            ["llm_response_cache", "api.LLMResponseCacheEntry", "8", "Content-hashed deterministic LLM cache (prompt_name, version, source_fingerprint)"],
            ["llm_invocation_audit", "api.LLMInvocationAudit", "10", "Verified LangChain invocation telemetry per request_id and agent_name"],
            ["checkpoints / checkpoint_blobs / checkpoint_writes / checkpoint_migrations", "langgraph-checkpoint-postgres", "—", "LangGraph PostgresSaver state checkpoints (7 rows recorded during live PetClinic run)"],
        ]),
        ("p", (
            "Live DB Inspection After PetClinic Run (request_id=32c46881-f0d0-4846-ac4e-4315c7b47ffe): PostgreSQL contained 1 AnalysisRecord "
            "(status=COMPLETED, stage=END, approval1_status=APPROVED, approval2_status=APPROVED, revision_target=AGENT_3), 4 AgentExecution "
            "rows (AGENT_3..6), 3 ApprovalRecord rows (1 REJECTED + 2 APPROVED), 1 RejectionHistory row (AGENT_3/architecture_diagrams, RESOLVED), "
            "5 WorkflowTransition rows, 51 ArtifactMetadata rows (1 MERMAID + 50 SOURCE_CODE), 1 WorkflowStateSnapshot row, and 7 LangGraph checkpoint rows."
        )),
    ])

    # 17. Six-agent engineering handbook (detailed per-agent chapters)
    sec(17, "Six-Agent Engineering Handbook", [
        ("table", ["Agent", "Module Path", "Core Classes", "Deterministic Capabilities", "Optional LLM Role", "Live PetClinic Result"], [
            ["Agent 1", "app/agents/agent1/", "Agent1, RepositoryScanner, FileClassifier, TechnologyDetector, DependencyAnalyzer, TreeSitterParser, SemanticAnalyzer", "File inventory, language/framework/DB/build detection, manifest parsing, Tree-sitter AST (11 grammars + COBOL)", "File semantic explanations & intake synthesis", "27 files, 17 folders, 1,319 LOC, 108 symbols, 15/24 AST parsed, Confidence 53/100"],
            ["Agent 2", "app/agents/agent2/", "Agent2, DeterministicAnalyzer, SecurityScanner, KnowledgeGraph, jpa_entity_analyzer, Agent2AIAnalyzer", "Call/dependency graphs, JPA/DB interactions, 7-point business rules, architectural smells, coverage-aware security scan", "Executive summary, rule interpretation, project overview", "15 files, 17 findings (5 High, 10 Med, 2 Low), 27/27 security scanned (0 vulns), 14 rules, 4 workflows"],
            ["Agent 3", "app/agents/agent3/", "Agent3, VisualArtifactBuilder, DocumentationArtifactGenerator, svg_architecture_renderer", "Canonical StructuredArchitectureModel, 4 Mermaid/SVG diagrams, 3 Markdown guides, architectural risks", "Documentation narrative enhancement", "31 nodes, 15 edges, 3 services, 11 components, 9 risks, Confidence 89; reworked on Gate 1 rejection"],
            ["Agent 4", "app/agents/agent4/", "Agent4, ModernizationAssessment (4A), MigrationPlanner (4B)", "PRE_APPROVAL candidates; POST_APPROVAL 4R assessment (Retain/Refactor/Replace/Decompose), target architecture Mermaid, component mappings, phased roadmap", "AI migration strategy refinement", "13 Refactored, 3 Replaced, 16 mappings, HIGH confidence for Django 5.0 + React 18 + PostgreSQL"],
            ["Agent 5", "app/agents/agent5/ & app/adapters/", "Agent5, DomainExtractor, IRGenerator, TargetAdapterRegistry, Agent5ArtifactGenerator", "Extracts DomainContext & ApplicationIR; generates target models, views/APIs, frontend, tests, CI, Docker via 11 adapters", "Optional code/logic LLM generator", "68 files (297.7 KB) generated for Django 5.0 + React + PostgreSQL; 100% completeness"],
            ["Agent 6", "app/agents/agent6/", "Agent6, ValidationEngine, BuildValidator, APIValidator, DatabaseValidator, BusinessRuleValidator, BehavioralValidator, DockerValidator, ConfidenceEngine", "Static syntax & build, API endpoint/HTML/JSON parity, DB entity parity, business rule matrix, unit test execution, Docker check, weighted confidence score", "OpenAIQualityEvaluator semantic rule judge", "PASSED with 96% confidence: 24/24 tests, 17/17 endpoints, 15/15 HTML pages, 6/6 entities, 14/14 rules"],
        ]),
        ("h2", "17.1 Agent 1 — Polyglot Source Intake & Syntax Parsing"),
        ("bullets", [
            "Purpose & Trigger: First pipeline stage triggered by POST /api/orchestration/start/ (or Gate 1 rework when AGENT_1 is targeted); feeds validate_agent1_output -> Agent 2.",
            "UI & Inputs: Rendered in Agent1Panel.tsx (files, tree, symbols, accounting tabs + filters). Takes Agent1Input(repository_path, project_name, request_id) contained within UPLOAD_ROOT.",
            "Internal Processing: Runs RepositoryScanner -> FileClassifier -> TechnologyDetector -> DependencyAnalyzer -> ArtifactDetector -> LegacyIndicatorDetector -> TreeSitterParser (11 grammars: Java, Python, C#, JS, TS/TSX, C, C++, Go, PHP, Kotlin, SQL + COBOL fallback) -> optional SemanticAnalyzer.",
            "Outputs & Persistence: 39-key Agent1Output persisted to AnalysisRecord.agent1_output and WorkflowStateSnapshot (note: no initial AgentExecution row created until rework). Aborts with FAILED on empty directory; samples files > 1 MB.",
            "Testing & Handoff: 12 pytest unit suites + live PetClinic (27 files, 1,319 LOC, 108 symbols). HandoffValidator.validate_before_agent2 verifies SUCCESS or PARTIAL.",
        ]),
        ("h2", "17.2 Agent 2 — Deep Code Analysis & Knowledge Graph"),
        ("bullets", [
            "Purpose & Trigger: Deep structural, semantic, business-rule, and security analysis following validate_agent1_output (re-executed on AGENT_1 or AGENT_2 Gate 1 rework).",
            "UI & Inputs: Rendered in Agent2Panel.tsx (9 collapsible sections, detection-method badges, Severity/Confidence/Verification filters, DependencyGraphModal). Consumes Agent1Output + analysis_level; isolates runs with copy.copy(self).",
            "Internal Processing: Executes DISCOVER -> PARSE (resolve_jpa_entities, API routes) -> SECURITY SCAN (SecurityScanner / derive_security_status) -> KnowledgeGraph construction -> business rules/debt/smells -> optional Agent2AIAnalyzer -> ConfidenceReport.",
            "Outputs & Persistence: 54-key Agent2Output (17 findings, 14 rules, 27/27 security scanned on PetClinic) stored in AnalysisRecord.agent2_output and WorkflowStateSnapshot.",
            "Error Handling & Handoff: LLM unavailability sets analysis_source='deterministic' + amber UI notice cleanly; HandoffValidator.validate_before_agent3 checks SUCCESS/PARTIAL.",
        ]),
        ("h2", "17.3 Agent 3 — Documentation & Architecture"),
        ("bullets", [
            "Purpose & Trigger: Converts Agent 1 + Agent 2 evidence into architecture models, Mermaid/SVG diagrams, Markdown guides, and risk dossiers prior to Approval Gate 1 (default target of Gate 1 rejection rework).",
            "UI & Inputs: Rendered in Agent3Panel.tsx (ArchitectureViewer interactive canvas, 4 inventory cards, DocumentViewer modal, purple REVISED badge). Consumes Agent3Input(agent2_output, agent1_output).",
            "Internal Processing: VisualArtifactBuilder.extract_architecture_model -> CurrentStateArchitect, ComponentDocumenter, SystemFlowDocumenter, BusinessProcessDocumenter, TechnicalDebtOrganizer, RiskDocumenter -> svg_architecture_renderer & DocumentationArtifactGenerator.",
            "Outputs & Persistence: 49-key Agent3Output (4 Mermaid/SVG artifacts, 3 Markdown docs in PetClinic) stored in AnalysisRecord, ArtifactMetadata, AgentExecution (on rework/approval), and ARTIFACT_ROOT/.../agent3/.",
            "Testing & Handoff: Verified live both initially and after Gate 1 rejection; passes Agent3Output + approved_target_stack to Agent 4 via HandoffValidator.validate_before_agent4_post_approval.",
        ]),
        ("h2", "17.4 Agent 4 — Target Planning & Modernization Strategy"),
        ("bullets", [
            "Purpose & Trigger: Runs in POST_APPROVAL mode right after Gate 1 approves target stack (or PRE_APPROVAL via /api/modernize/pre-approval/), preceding Approval Gate 2.",
            "UI & Inputs: Rendered in Agent4Panel.tsx across 6 tabs (Overview & Stack, Target Architecture, Component Mapping, Migration Roadmap, APIs & Database, Risks & Assumptions) plus embedded Gate #2 card.",
            "Internal Processing: Sub-Agent 4A (ModernizationAssessment) computes 4R decisions; Sub-Agent 4B (MigrationPlanner) generates target Mermaid architecture, source-to-target mappings, API/DB migration plans, phases, and stamps unique plan_id & plan_version.",
            "Outputs & Persistence: 52-key Agent4Output (16 mappings in PetClinic: 13 Refactor, 3 Replace; approval_required=True until Gate 2), stored in AnalysisRecord, AgentExecution, ArtifactMetadata, WorkflowStateSnapshot.",
            "Error Handling & Handoff: Validates non-empty target stack (Agent4.validate_approval); Gate 2 approval binds plan_id/plan_version into approval_decision before Agent 5 can unlock.",
        ]),
        ("h2", "17.5 Agent 5 — IR-Based Code Generation & Modernization"),
        ("bullets", [
            "Purpose & Trigger: Generates complete target application code, config, tests, and Dockerfiles only after Gate 2 approves the plan.",
            "UI & Inputs: Rendered in Agent5Panel.tsx (Migration coverage banner, Generated Target Project summary, Universal Completeness Assessment, scrollable Generated Project Files list, Export Project (ZIP) button; no inline code editor pane).",
            "Internal Processing: TargetStackNormalizer & TargetAdapterRegistry.get_adapter() resolve one of 11 adapters (no silent fallback) -> DomainExtractor -> IRGenerator builds ApplicationIR -> adapters emit code/tests/Docker -> UniversalMigrationGovernanceEngine & AutomatedProjectValidator.",
            "Outputs & Persistence: 49-key Agent5Output (68 files, 297.7 KB, 100% completeness on PetClinic) written to ARTIFACT_ROOT/projects/<id>/generated/<sub_id>/, ProjectManifest, AnalysisRecord, AgentExecution, and up to 50 ArtifactMetadata rows.",
            "Error Handling & Handoff: Rejects empty/unsupported stacks (MISSING_TARGET_STACK / UNSUPPORTED_TARGET_STACK); HandoffValidator.validate_before_agent6 hands artifacts to Agent 6.",
        ]),
        ("h2", "17.6 Agent 6 — Quality Gate, Parity Testing & Validation"),
        ("bullets", [
            "Purpose & Trigger: Deterministic quality gate following Agent 5 (final stage before COMPLETED/END in HTTP flow; retries Agent 5 < 3 times in direct StateGraph runs on FAIL).",
            "UI & Inputs: Rendered in Agent6Panel.tsx (PASSED pill, Confidence Score progress bar, 6 KPI cards, Download Report JSON button, 11 inspection tabs).",
            "Internal Processing: ValidationEngine runs static syntax & build checks (BuildValidator), API parity (APIValidator), DB entity parity (DatabaseValidator), business rule verification (BusinessRuleValidator + optional OpenAIQualityEvaluator), test metrics (BehavioralValidator), Docker checks (DockerValidator), and ConfidenceEngine scoring.",
            "Outputs & What PASS Means: 56-key Agent6Output (PASS, 96% confidence on PetClinic). IMPORTANT: A static/deterministic PASS verifies structural parity, generated tests, API/DB/rule coverage, and Docker file presence; it does NOT substitute for executing containers, live DB migrations, or penetration testing in staging.",
        ]),
    ])

    # 18. LangChain, LangGraph & Reference Diagram B orchestration
    sec(18, "LangChain, LangGraph & End-to-End Orchestration", [
        ("img", str(DIAGS / "10_reference_end_to_end_architecture_reconstruction.png"), "Figure B (Reconstructed Reference): End-to-End Platform Architecture Diagram (Diagram B reconstruction; original binary unavailable).", 6.3),
        ("p", (
            "Top-to-Bottom & Left-to-Right Walkthrough (Figure B Reconstruction): (1) User Interaction Layer captures uploads, "
            "multi-layer technology selection, dashboard polling, interactive reviews, and ZIP/JSON exports; (2) LangChain & LangGraph "
            "Orchestration Layer coordinates OrchestratorState checkpointing alongside PostgreSQL caching and audit telemetry; "
            "(3) End-to-End Pipeline executes Intake -> Deep Analysis -> Architecture & Debt -> Approval Gate 1 -> Target Planning -> "
            "Approval Gate 2 -> IR Code Generation -> Validation Quality Gate with bounded rework loops; and (4) Final Deliverables emit "
            "Modernized Application code, Architecture/Documentation dossiers, and Validation Quality dossiers."
        )),
        ("p", (
            "Orchestration is defined in backend/app/orchestration/graph.py (create_orchestrator_graph) over an OrchestratorState "
            "TypedDict (state.py). Important Architectural Nuance: While graph.py declares conditional rework and continuation edges "
            "out of both approval nodes (used directly in orchestration tests), HTTP API endpoints route through OrchestratorService "
            "(service.py), which persists state to WorkflowStateStore (PostgreSQL WorkflowStateSnapshot + AnalysisRecord) and resumes "
            "via resume_after_approval_1(), reject_workflow(), resume_after_approval_2(), and reject_workflow_2()."
        )),
        ("img", str(DIAGS / "11_legacyforge_implementation_workflow.png"), "Figure 3B: Implementation-Accurate End-to-End Workflow & Routing Graph (verified from graph.py, routing.py, nodes.py, service.py).", 6.3),
        ("img", str(DIAGS / "04_six_agent_workflow.png"), "Figure 4: LangGraph StateGraph Nodes and Conditional Routing (backend/app/orchestration/graph.py).", 5.5),
    ])

    # 19. Approval Gate 1 & Gate 2 deep dive
    sec(19, "Human-in-the-Loop Approval Gates (Gate 1 & Gate 2 Deep Dive)", [
        ("h2", "19.1 Approval Gate 1 — Architecture Sign-Off & Target Stack Selection"),
        ("bullets", [
            "Why Gate 1 Exists: Prevents irreversible target planning and code generation before a human architect validates Agent 1-3 findings and chooses the target architecture stack.",
            "UI & Acceptance Controls: ApprovalGate.tsx (gateNumber=1) presents Agent 3 summary plus 4 configurable layers (1. Application Scope: Full Stack / Backend Only / Frontend Only; 2. Frontend Target; 3. Backend Target across 10 permitted adapters; 4. Database Strategy: Migrate / Preserve / None), live 300ms-debounced POST /validate-configuration/, Approve & Continue button, and Reject & Revise button.",
            "Acceptance Behavior: Calls POST /api/orchestration/<id>/approve/ -> OrchestratorService.approve_workflow() -> validates compatibility -> stores approved_target_stack -> executes Agent 4 POST_APPROVAL via resume_after_approval_1() -> moves to WAITING_APPROVAL_2.",
            "Rejection & Dependent Rework Verification (service.py L378-422 vs routing.py): RejectionRoutingRules infers AGENT_1 (missing source/scan), AGENT_2 (call graph/business rules/dependency), or AGENT_3 (diagram/unclear/fallback) plus rejection_section. Crucially: routing to AGENT_1 re-runs Agent 1 -> Agent 2 -> Agent 3; AGENT_2 preserves Agent 1 and re-runs Agent 2 -> Agent 3; AGENT_3 preserves Agents 1-2 and re-runs ONLY Agent 3 (verified live with PetClinic feedback 'Diagram presentation is unclear...' -> AGENT_3 REVISED). Note: nodes.py enforces max_rejections=3, whereas HTTP service.py reject_workflow() does not check that cap.",
        ]),
        ("h2", "19.2 Approval Gate 2 — Modernization Plan Verification & Plan Version Binding"),
        ("bullets", [
            "Why Gate 2 Exists: Ensures component transformation choices (Refactor/Replace/Retain), API mappings, DB migration strategy, and risks match engineering standards before unlocking Agent 5 generation.",
            "UI & Controls: Embedded inside Agent4Panel.tsx (lines 709-796) below all 6 planning tabs: Approve Plan & Proceed to Code Generation and Reject Plan -> Rejection Feedback textarea -> Confirm Rejection & Re-plan (POST /api/orchestration/<id>/approve2/).",
            "Plan Staleness Guard: HandoffValidator.validate_before_agent5() enforces second_approval_status == 'APPROVED', non-anonymous approver metadata, approval_required != True, and exact plan_id + plan_version equality between Agent 4 output and approval_decision.",
            "Gate 2 Rejection & Rework (Implemented in Code; Not Exercised Live): Approval2RoutingRules defaults to AGENT_4 (re-running Agent 4 POST_APPROVAL) unless feedback contains upstream architecture keywords (architecture, design, structure, component, etc.), which route to AGENT_3 -> AGENT_4 (or AGENT_1..4 inside direct StateGraph). Note: views.py:921 calls save_workflow_approval_2_rejected() a second time after reject_workflow_2() already logged and resolved RejectionHistory.",
        ]),
    ])

    # 20. Rejection, rework, and retry mechanisms
    sec(20, "Rejection, Rework, and Retry Mechanisms", [
        ("p", (
            "Rejections are non-terminal and support targeted rework rather than restarting the entire pipeline from scratch. "
            "RejectionRoutingRules (Gate 1) uses regex phrase matching to infer AGENT_1 (missing source/scan), AGENT_2 (call graph, "
            "business logic, dependency), or AGENT_3 (diagram, unclear, default fallback). Approval2RoutingRules (Gate 2) defaults to "
            "AGENT_4 unless architecture/design keywords trigger upstream routing to AGENT_3. Both gates also infer a specific "
            "rejection_section (e.g., architecture_diagrams) and track RejectionHistory rows from PENDING to RESOLVED."
        )),
        ("p", (
            "In LangGraph graph mode (nodes.py), Gate 1 and Gate 2 rejections are bounded by max_rejections=3 (escalating to BLOCKED "
            "with REJECTION_EXHAUSTED), and Agent 6 validation failures loop back to Agent 5 up to max_revalidation_attempts=3."
        )),
        ("img", str(DIAGS / "05_approval_and_rework_loops.png"), "Figure 5: Human Approval Gates, Targeted Rejection Routing, and Rework Loops.", 6.5),
    ])

    # 21. AI/LLM integration
    sec(21, "AI/LLM Integration", [
        ("p", (
            "All LLM interactions are centralized in backend/app/langchain_layer/ so credentials never appear in agent code or logs:"
        )),
        ("bullets", [
            "LangChainModelFactory (llm_factory.py): Supports AI_PROVIDER=azure_openai | openai | auto | disabled; instantiates AzureChatOpenAI or ChatOpenAI with max_completion_tokens handling for gpt-5/o1/o3/o4 models.",
            "PromptManager (prompt_manager.py): Registers 10 versioned ChatPromptTemplates across Agents 1-6, computing a 16-char SHA-256 prompt hash for cache invalidation.",
            "StructuredOutputManager (structured_output.py): Strips markdown fences and includes a stateful bracket-matching JSON truncation repair algorithm.",
            "LangChainResponseCache (cache.py): Two-tier (200-entry in-memory + PostgreSQL llm_response_cache) deterministic SHA-256 cache; never caches failed/partial responses.",
            "LangChainAuditTracker (audit_tracker.py): Records every invocation to llm_invocation_audit, powering GET /api/orchestration/<id>/ai-status/ with truthful per-agent evidence (INVOKED, SERVED_FROM_CACHE, INVOCATION_FAILED, LLM_DISABLED, NOT_INVOKED).",
            "execute_with_resilience (error_handling.py): Bounded exponential backoff retries for transient errors (429, 502, 503, timeouts) with mask_sensitive_info() credential scrubbing.",
        ]),
        ("img", str(DIAGS / "07_langchain_llm_integration.png"), "Figure 6: Shared LangChain Integration, Caching, Resilience, and Audit Architecture.", 6.5),
    ])

    # 22. Complete User Journey & End-to-End Walkthrough
    sec(22, "Complete 20-Step User Journey & Live Walkthrough", [
        ("p", (
            "A full live walkthrough was executed on December 4, 2026 in headless Microsoft Edge against the running Vite frontend "
            "(http://localhost:5179) and Django backend (http://127.0.0.1:8011) connected to PostgreSQL 18.6 (127.0.0.1:5433) with "
            "AI_PROVIDER=disabled. Input repository: spring_petclinic_subset.zip (31,888 bytes). Below is the verified 20-step user journey "
            "mapping UI components, exact controls, backend APIs, outcomes, and screenshots."
        )),
        ("table", ["Step", "Page / Control Label", "User Action & App Behavior / API", "Screenshot / Evidence"], [
            ["1-2", "Services & Dashboard.tsx (Welcome back)", "Start PostgreSQL, Django, Vite; open /dashboard -> GET /api/analyses/?page=1&per_page=10", "01_initial_dashboard.png"],
            ["3-4", "NewAnalysis.tsx (Local Project | GitHub, Browse ZIP, Browse Folder)", "Click Start New Analysis; pick ZIP (#zipInput) or folder (#folderInput) or HTTPS GitHub URL", "02..04 screenshots"],
            ["5-6", "Project Name, Language, Analysis Depth, Start Analysis", "Click Start Analysis -> POST /api/uploads/* -> POST /api/orchestration/start/ (HTTP 202)", "05_workflow_in_progress.png"],
            ["7", "WorkflowDashboard, WorkflowProgress, AiIntegrationStatusPanel", "Polls GET .../status/ (4s active, 15s idle) and GET .../ai-status/ across 8 stages", "06_workflow_progress_ai_status.png"],
            ["8-10", "Agent1Panel, Agent2Panel, Agent3Panel", "Inspect files/symbols, 17 findings & DependencyGraphModal, 4 Mermaid/SVG diagrams & 3 Markdown docs", "07..13 screenshots"],
            ["11-12", "ApprovalGate (Reject & Revise -> Rejection Feedback -> Confirm Rejection)", "Reject Gate 1 diagram clarity -> POST .../reject/ -> Agent 3 re-runs -> AGENT_3 REVISED banner", "14..16 screenshots"],
            ["13", "Layers 1-4 Configurator + Approve & Continue", "Select Full Stack, React 18, Django 5.0, PostgreSQL -> POST .../validate-configuration/ & .../approve/", "17_gate1_target_stack_validated.png"],
            ["14-15", "Agent4Panel (6 tabs) + Gate #2 Approve Plan & Proceed", "Review 16 mappings & roadmap; click Approve Plan & Proceed to Code Generation -> POST .../approve2/", "18..22 screenshots"],
            ["16", "Gate 2 Reject Plan (Source-verified)", "Approve2 rejected with feedback -> Approval2RoutingRules re-runs Agent 4 (or Agent 3 -> Agent 4)", "routing.py, service.py:644"],
            ["17-18", "Agent5Panel (Export Project ZIP) & Agent6Panel (Download Report)", "View 68 generated files (297.7 KB) and 96% PASS QA metrics across 11 tabs", "23..26 screenshots"],
            ["19-20", "/analysis/:id/history (AnalysisDetailPage) & /dashboard", "Download 69-entry ZIP & JSON report; review timeline (note Agents 1-2 NOT_REACHED history bug) & troubleshoot", "27..29 screenshots, evidence/*.zip"],
        ]),
    ])

    # 23. API endpoint reference
    sec(23, "API Endpoint Reference", [
        ("p", "All 23 routes verified from backend/config/urls.py and backend/api/urls.py (prefixed by /api/)."),
        ("table", ["Endpoint", "Method", "Purpose", "Request / Response Summary", "Source"], [
            ["/api/health/live/", "GET", "Liveness probe (no DB)", "Returns 200 {status: 'alive'}", "views.liveness"],
            ["/api/health/", "GET", "DB readiness probe", "Executes SELECT 1; returns 200 {status: 'ok', database: 'connected'} or 503", "views.health"],
            ["/api/uploads/repository/", "POST", "Upload local folder files", "Multipart files + paths[]; returns {repository_path, request_id}", "views.upload_local_repository"],
            ["/api/uploads/zip/", "POST", "Upload ZIP/TAR archive", "Multipart file; validates & extracts; returns {repository_path, request_id}", "views.upload_zip_repository"],
            ["/api/uploads/github/", "POST", "Clone public HTTPS Git repo", "JSON {repository_url|url, branch?}; returns {repository_path, request_id, project_name}", "views.upload_github_repository"],
            ["/api/analyze/", "POST", "Sync Agent 1 + Agent 2 run", "JSON {repository_path, project_name?, analysis_level?}; returns agent1/2 outputs", "views.analyze"],
            ["/api/modernize/pre-approval/", "POST", "Standalone Agent 4 pre-approval", "JSON {request_id, agent3_output}; returns candidates", "views.modernize_pre_approval"],
            ["/api/modernize/post-approval/", "POST", "Standalone Agent 4 post-approval", "JSON {request_id, agent3_output, approved_target_stack}; returns plan", "views.modernize_post_approval"],
            ["/api/orchestration/start/", "POST", "Start async 6-agent workflow", "JSON {repository_path, project_name?, analysis_level?}; 202 {request_id, status, current_stage}", "views.orchestration_start"],
            ["/api/orchestration/<id>/status/", "GET", "Poll workflow state & outputs", "Returns current_stage, status, agent1..6_output, ai_status, completeness_report", "views.orchestration_status"],
            ["/api/orchestration/<id>/", "GET", "Alias for orchestration status", "Same as /status/", "views.orchestration_status"],
            ["/api/orchestration/<id>/ai-status/", "GET", "Evidence-based AI telemetry", "Returns llm_configuration, agent_execution, langgraph_workflow, response_cache, details", "views.orchestration_ai_status"],
            ["/api/orchestration/supported-options/ & <id>/options/", "GET", "List supported target options", "Returns scopes, 2 frontend, 11 backend (10+preserve), DB & deployment options", "views.orchestration_supported_options"],
            ["/api/orchestration/validate-configuration/ & <id>/validate-configuration/", "POST", "Validate target stack compatibility", "JSON target config; returns 200/400 {is_valid, errors, warnings, config}", "views.orchestration_validate_configuration"],
            ["/api/orchestration/<id>/approve/", "POST", "Gate 1 approve + run Agent 4", "JSON {approved_target_stack | flat layer fields}; returns Agent 4 output", "views.orchestration_approve"],
            ["/api/orchestration/<id>/reject/", "POST", "Gate 1 reject + targeted rework", "JSON {feedback}; infers AGENT_1/2/3, re-runs, returns WAITING_APPROVAL_1", "views.orchestration_reject"],
            ["/api/orchestration/<id>/target-stack/", "POST", "Persist stack & run Agent 4", "JSON {backend?, frontend?, database?, cloud?, architecture?}", "views.orchestration_target_stack"],
            ["/api/orchestration/<id>/approve2/", "POST", "Gate 2 approve or reject", "JSON {approval_status: APPROVED|REJECTED, feedback?}; runs Agents 5-6 or reworks", "views.orchestration_approve2"],
            ["/api/orchestration/<id>/export/", "GET", "Download modernized ZIP", "Returns application/zip stream containing generated files + MANIFEST.json", "views.orchestration_export"],
            ["/api/analyses/", "GET", "List paginated analyses", "Query ?page=1&per_page=20; returns {items, total_count, page, per_page}", "views.list_analyses"],
            ["/api/analyses/<id>/", "GET", "Full analysis + audit history", "Returns record + executions, approvals, rejections, transitions, artifact_records", "views.get_analysis"],
            ["/api/analyses/<id>/export/", "GET", "Alias for orchestration export", "Same as /api/orchestration/<id>/export/", "views.orchestration_export"],
        ]),
    ])

    # 24. Actual running application screenshots
    screenshot_captions = [
        ("01_initial_dashboard.png", "Figure 7: Initial LegacyForge Dashboard showing empty shared workspace before first run."),
        ("02_new_analysis_local.png", "Figure 8: Repository Intake (/analysis/new) — Local Project drag-and-drop, Browse Folder, and Browse ZIP controls."),
        ("03_new_analysis_github.png", "Figure 9: Repository Intake — GitHub HTTPS URL input and format validation."),
        ("04_zip_uploaded_ready.png", "Figure 10: spring_petclinic_subset.zip selected and ready for upload and MEDIUM analysis."),
        ("05_workflow_in_progress.png", "Figure 11: Live workflow polling immediately after HTTP 202 start response."),
        ("06_workflow_progress_ai_status.png", "Figure 12: AI Integration Status Panel displaying honest LLM Disabled / Disconnected state and LangGraph 3/8 progress."),
        ("07_agent1_source_intake.png", "Figure 13: Agent 1 Output Panel (27 files, 17 folders, 108 symbols, 15/24 Tree-sitter AST parsed, Confidence 53/100)."),
        ("08_agent1_folder_tree.png", "Figure 14: Agent 1 Interactive Folder Tree tab showing Java package hierarchy."),
        ("09_agent2_code_analysis.png", "Figure 15: Agent 2 Panel showing 17 findings, severity breakdown, and deterministic fallback notice."),
        ("10_agent2_security_findings.png", "Figure 16: Agent 2 Coverage-Aware Security Scanner (27/27 files scanned: 15 AST, 12 pattern-only, NO_FINDINGS)."),
        ("11_agent2_dependency_graph_modal.png", "Figure 17: Interactive Dependency Graph & Architecture Topology Modal (7 modules, 6 paths, 156 raw entities)."),
        ("12_agent3_architecture_diagram.png", "Figure 18: Agent 3 Interactive Current-State Architecture Canvas (31 nodes, 3 layers, Confidence 65/89)."),
        ("13_agent3_inventory_and_docs.png", "Figure 19: Agent 3 Architectural Inventory (1 app, 3 services, 11 components, 9 risks) and 3 Documentation Artifacts."),
        ("14_approval_gate_1.png", "Figure 20: Transition from Agent 3 documentation into Approval Gate #1."),
        ("15_gate1_rejection_form.png", "Figure 21: Approval Gate #1 Database Strategy, Live Compatibility Validation, and Rejection Feedback Form."),
        ("16_gate1_rework_completed.png", "Figure 22: Post-rejection workflow state showing AGENT_3 REVISED badge and targeted rework banner."),
        ("17_gate1_target_stack_validated.png", "Figure 23: Gate #1 Multi-Layer Target Stack Configurator after rework completion."),
        ("18_agent4_overview_and_stack.png", "Figure 24: Agent 4 POST_APPROVAL Overview showing Approved Target Stack (Django 5.0 + React 18 + PostgreSQL + Docker) and 4R counts."),
        ("19_agent4_target_architecture.png", "Figure 25: Agent 4 Dynamic Target Architecture Mermaid Diagram."),
        ("20_agent4_component_mapping.png", "Figure 26: Agent 4 Source-to-Target Component & File Transformation Matrix."),
        ("21_agent4_migration_roadmap.png", "Figure 27: Agent 4 Phased Execution Roadmap."),
        ("22_approval_gate_2.png", "Figure 28: Approval Gate #2 (Target Architecture & Modernization Plan Approval) controls."),
        ("23_agent5_generated_code.png", "Figure 29: Agent 5 Output showing 68 generated files (297.7 KB), 100% Universal Completeness, and Export Project (ZIP) button."),
        ("24_agent6_validation_overview.png", "Figure 30: Agent 6 Quality Gate PASSED (96% Confidence: 24/24 tests, 17/17 endpoints, 6/6 entities, 14/14 rules, Docker READY)."),
        ("25_agent6_api_parity.png", "Figure 31: Agent 6 API Parity tab (17/17 source endpoints matched)."),
        ("26_agent6_build_tests.png", "Figure 32: Agent 6 Build & Tests tab confirming isolated test suite execution."),
        ("27_workflow_completed_ai_status.png", "Figure 33: Final AI Integration Status matrix showing all 6 agents Completed in deterministic mode."),
        ("28_analysis_detail_history.png", "Figure 34: Analysis Detail & Audit History page (/analysis/<id>/history) showing status COMPLETED and timeline discrepancy for Agents 1-2."),
        ("29_dashboard_with_completed_run.png", "Figure 35: LegacyForge Dashboard updated with completed Spring PetClinic Modernization card."),
    ]
    shot_blocks = [("p", "All 29 screenshots below were captured from the live running application on http://localhost:5179 backed by Django on 127.0.0.1:8011 and PostgreSQL 18.6.")]
    for fname, cap in screenshot_captions:
        shot_blocks.append(("img", str(SHOTS / fname), cap, 6.2))
    sec(24, "Actual Running Application Screenshots", shot_blocks)

    # 25. Source-code screenshots or readable code excerpts
    sec(25, "Key Source-Code Excerpts", [
        ("h2", "A. Frontend Routing (frontend/src/App.tsx)"),
        ("code", read_excerpt("frontend/src/App.tsx", 1, 26)),
        ("h2", "B. Backend API Routes (backend/api/urls.py)"),
        ("code", read_excerpt("backend/api/urls.py", 1, 32)),
        ("h2", "C. LangGraph StateGraph Definition (backend/app/orchestration/graph.py, lines 58-140)"),
        ("code", read_excerpt("backend/app/orchestration/graph.py", 58, 140)),
        ("h2", "D. Gate 1 & Gate 2 Rejection Routing Rules (backend/app/orchestration/routing.py, lines 13-60)"),
        ("code", read_excerpt("backend/app/orchestration/routing.py", 13, 60)),
        ("h2", "E. LangChain Model Factory Provider Selection (backend/app/langchain_layer/llm_factory.py, lines 69-123)"),
        ("code", read_excerpt("backend/app/langchain_layer/llm_factory.py", 69, 123)),
    ])

    # 26. Database diagrams and explanations
    sec(26, "Database Diagrams and Explanations", [
        ("p", (
            "Figure 36 depicts the verified PostgreSQL entity-relationship model derived directly from backend/api/models.py and "
            "inspected via psql against PostgreSQL 18.6. Cascade deletes protect referential integrity from AnalysisRecord down to "
            "executions, approvals, rejections, artifacts, and transitions, while AuthUser deletions use SET_NULL so historical "
            "modernization records are preserved."
        )),
        ("img", str(DIAGS / "06_database_er_diagram.png"), "Figure 36: Verified PostgreSQL Entity-Relationship Diagram (backend/api/models.py).", 6.5),
    ])

    # 27. Testing strategy and actual test results
    sec(27, "Testing Strategy and Actual Test Results", [
        ("p", (
            "The repository uses a three-tier automated testing strategy plus CI gating (scripts/ci/known_failures_gate.py against "
            "tests/known_baseline_failures.txt). All suites were executed cleanly on December 4, 2026 without altering any tests."
        )),
        ("table", ["Suite", "Command Executed", "Total", "Passed", "Failed / Errors", "Skipped / Deselected", "Gate Result"], [
            ["Pytest (Unit, Integration, Orchestration, E2E)", ".\\backend\\.venv\\Scripts\\python.exe scripts\\ci\\known_failures_gate.py pytest", "1,116", "1,113", "3 failed (known)", "2 deselected (live_ai)", "PASS (0 new)"],
            ["Django REST API (SQLite test mode)", ".\\backend\\.venv\\Scripts\\python.exe manage.py test api --noinput", "153", "142", "8 failures, 3 errors (11 known)", "0", "PASS (0 new)"],
            ["Frontend Node Tests", "node --test tests/agent1/agent1Display.test.ts tests/api/resolveApiBase.test.ts", "16", "14", "2 failed (known in agent1Display)", "0", "PASS (0 new)"],
            ["Frontend Type Check & Build", "cd frontend && npm run type-check && npm run build", "3,197 modules", "Pass", "0", "—", "PASS"],
        ]),
        ("p", (
            "Pre-existing Known Failures Verified: (1) Pytest: test_agent1_overall_confidence_evidence_based (got 46, expected >=50), "
            "test_disallowed_registered_backend_rejected_by_server_validation & test_dynamic_options_provider_discovers_capabilities "
            "(tests expect Spring Boot to be disallowed, while compatibility.py now permits all 10 backends); (2) Django: 7 failures/errors "
            "in api/services/test_agent_runner.py (empty temp dir causes Agent 1 to abort before Agent 2) and 4 in api/test_integration.py "
            "(deterministic PARTIAL vs expected SUCCESS); (3) Node: 2 assertions in agent1Display.test.ts outdated against the expanded 9 coverage rows."
        )),
    ])

    # 28. Security and reliability considerations
    sec(28, "Security and Reliability Considerations", [
        ("bullets", [
            "Public Workspace Model: By design (settings.py lines 55-63), authentication is disabled; anyone reaching the frontend/API can view and modify analyses. Confidential codebases must not be hosted on an open deployment without adding an auth layer or network WAF.",
            "Upload & Git Hardening: Path traversal checks, extension allowlisting, 8 KB null-byte sniffing, symlink/hardlink blocking, 100:1 zip-bomb limits, 200 MB upload ceiling, and strict HTTPS allow-listed Git cloning (git_policy.py) mitigate ingestion attacks.",
            "Secret Masking: mask_sensitive_info() scrubs API keys, Bearer tokens, and password assignments from LangChain error logs and telemetry.",
            "Rate & Concurrency Limits: PublicThrottle (600/min), HeavyThrottle (20/hr), and MAX_ACTIVE_WORKFLOWS=5 protect backend resources per worker process (not shared across Gunicorn workers unless backed by a shared cache or edge WAF).",
            "In-Flight Thread Durability: Background threads do not auto-resume after process crashes; WorkflowStateStore retains the last completed stage snapshot.",
        ]),
    ])

    # 29. Local setup and execution guide
    sec(29, "Local Setup and Execution Guide", [
        ("p", "Reproducible local setup verified on Windows 11 with Python 3.11.16 (via uv), Node.js v24.21.0, and PostgreSQL 18.6:"),
        ("code", (
            "# 1. Backend virtual environment (Python 3.11)\n"
            "uv venv --python 3.11 backend\\.venv\n"
            "uv pip install --python backend\\.venv\\Scripts\\python.exe -r backend\\requirements.txt\n\n"
            "# 2. Configure PostgreSQL and environment variables (copy .env.example -> .env)\n"
            "# Ensure PostgreSQL is running and POSTGRES_DB, POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_HOST, POSTGRES_PORT are set.\n"
            "cd backend\n"
            ".\\.venv\\Scripts\\python.exe manage.py migrate --noinput\n"
            ".\\.venv\\Scripts\\python.exe manage.py setup_checkpointer   # when ORCHESTRATOR_CHECKPOINTER=postgres\n"
            ".\\.venv\\Scripts\\python.exe manage.py check_database\n"
            ".\\.venv\\Scripts\\python.exe manage.py runserver 127.0.0.1:8000\n\n"
            "# 3. Frontend (separate terminal)\n"
            "cd frontend\n"
            "npm ci\n"
            "npm run dev   # http://localhost:5173 (proxies /api -> 127.0.0.1:8000)"
        )),
    ])

    # 30. Deployment architecture and readiness
    sec(30, "Deployment Architecture and Readiness", [
        ("p", (
            "The repository includes container definitions (deployment/docker-compose.yml, backend/Dockerfile, frontend/Dockerfile, "
            "frontend/nginx.conf) and a 7-stage GitLab CI/CD pipeline (.gitlab-ci.yml) targeting Azure App Service (separate Python 3.11 "
            "Gunicorn backend and Node 20 serve SPA frontend), Azure Database for PostgreSQL (DB_SSLMODE=verify-full), and Azure OpenAI "
            "using OIDC federation (no stored Azure secrets in GitLab)."
        )),
        ("img", str(DIAGS / "08_deployment_topology.png"), "Figure 37: Containerized Local Topology vs. Target Azure Production Deployment Topology.", 6.5),
        ("p", (
            "Readiness Assessment: Core application logic, database migrations, health probes, and CI failure gates are production-grade. "
            "Before production go-live, the items documented in docs/deployment/DEPLOYMENT_READINESS_CHECKLIST.md remain open: Azure "
            "OIDC federated credential configuration, /home/data storage persistence & backup verification, WAF/edge rate limiting, "
            "verify-full PostgreSQL TLS check in Azure, and authorized live Azure OpenAI smoke testing."
        )),
    ])

    # 31. Limitations and known issues
    sec(31, "Limitations and Known Issues", [
        ("bullets", [
            "Missing Agent 1 & 2 AgentExecution Rows on Initial Run: start_workflow() does not invoke AnalysisRecord.record_execution() for Agents 1-2, causing /analysis/<id>/history to label them NOT_REACHED unless reworked.",
            "Stale 'SQLite Tier' Cache Label in UI: AiIntegrationStatusPanel.tsx still displays 'SQLite Tier' despite PostgreSQL migration 0006.",
            "Misleading 'LangChain ChatModel Enhanced' Badge in Agent2Panel: Shown whenever deterministic project_overview is populated, even when AI_PROVIDER=disabled.",
            "16 Known Baseline Test Failures Across Suites: 3 pytest, 11 Django API, and 2 Node display tests are outdated relative to recent feature updates (e.g., permitting all 10 adapters at Gate 1).",
            "Stale Documentation Drift: docs/architecture/ARCHITECTURE.md, docs/reports/SETUP.md, and docs/reports/TEST_BASELINE.md reference earlier layouts or removed auth features.",
        ]),
    ])

    # 32. Future enhancements
    sec(32, "Future Enhancements", [
        ("bullets", [
            "Persist AgentExecution rows inside OrchestratorNodes.execute_agent1/2/3 so /analysis/<id>/history accurately reflects all completed agents.",
            "Replace threading-based BackgroundExecutor with Celery/Redis or Azure Service Bus workers so in-flight jobs survive container restarts.",
            "Synchronize known_baseline_failures tests (e.g., update compatibility tests for the 10-adapter policy and agent1Display tests for 9 coverage rows).",
            "Update AiIntegrationStatusPanel ('PostgreSQL Tier') and Agent2Panel badge logic so deterministic vs. LLM-enhanced badges are 100% consistent.",
            "Execute authorized live_ai integration tests against Azure OpenAI and deploy to staging via .gitlab-ci.yml.",
        ]),
    ])

    # 33. Conclusion
    sec(33, "Conclusion", [
        ("p", (
            "The Legacy Code Modernization Platform (LegacyForge) is a substantially complete, architecturally cohesive six-agent "
            "modernization system. Live execution against PostgreSQL 18.6 confirmed that repository intake, Tree-sitter AST parsing, "
            "coverage-aware security scanning, interactive Mermaid/SVG architecture modeling, Gate 1 rejection & targeted rework, "
            "compatibility-validated multi-layer stack selection, 4R migration planning, Gate 2 plan approval, ApplicationIR-driven "
            "Django+React code generation (68 files), 96%-confidence QA validation, and ZIP export all work end-to-end in deterministic "
            "mode, backed by 1,269 passing automated test cases across pytest, Django, and Node.js."
        )),
    ])

    # 34. Glossary of technical terms
    sec(34, "Glossary of Technical Terms", [
        ("table", ["Term", "Definition in Context of LegacyForge"], [
            ["ApplicationIR", "Technology-neutral Intermediate Representation (backend/app/core/intermediate_representation.py) decoupling Agent 2 source evidence from Agent 5 target adapters."],
            ["HITL Gate", "Human-in-the-Loop approval checkpoint (Gate 1 after Agent 3 for architecture & stack; Gate 2 after Agent 4 for migration plan)."],
            ["4R Strategy", "Retain, Refactor, Replace, and Decompose recommendations computed by Sub-Agent 4A (ModernizationAssessment)."],
            ["Tree-sitter", "Incremental concrete syntax tree parser used by Agent 1 and Agent 2 across 11 programming/query languages."],
            ["LangGraph StateGraph", "Directed stateful workflow graph with conditional edges, checkpointing, and interrupt points (graph.py)."],
            ["PostgresSaver", "LangGraph PostgreSQL checkpointer storing serialized graph checkpoints in checkpoints/checkpoint_blobs/checkpoint_writes."],
            ["WorkflowStateStore", "Dual in-memory + PostgreSQL (workflow_state_snapshots & AnalysisRecord) persistence layer for HTTP interrupt/resume."],
            ["TargetAdapterRegistry", "Plugin registry normalizing frontend stack strings and resolving 11 code-generation adapters."],
        ]),
    ])

    # 35. Appendix
    sec(35, "Appendix: Useful Commands and Artifact Locations", [
        ("h2", "Generated Report Deliverables (docs/final_report/)"),
        ("bullets", [
            "docs/final_report/Legacy_Modernization_Complete_Project_Report.docx",
            "docs/final_report/Legacy_Modernization_Complete_Project_Report.pdf",
            "docs/final_report/LegacyForge_User_Guide.md",
            "docs/final_report/LegacyForge_Agent_Handbook.md",
            "docs/final_report/LegacyForge_End_to_End_Workflow.md",
            "docs/final_report/LegacyForge_Architecture_Specification.md (and Legacy_Modernization_Architecture.md)",
            "docs/final_report/LegacyForge_Database_Reference.md",
            "docs/final_report/LegacyForge_API_Reference.md",
            "docs/final_report/LegacyForge_Test_and_Verification_Report.md (and Legacy_Modernization_Test_Report.md)",
            "docs/final_report/screenshots/ (29 live browser PNG captures)",
            "docs/final_report/diagrams/ (11 Mermaid .mmd sources, .svg vectors, and .png renders incl. Reconstructed Reference Diagrams A & B)",
            "docs/final_report/evidence/ (sanitized API JSONs, DB schema dump, exported ZIP, pip/npm lists, test logs, junit-pytest.xml)",
        ]),
        ("h2", "Verification Commands Executed"),
        ("code", (
            "python scripts/ci/known_failures_gate.py pytest\n"
            "python scripts/ci/known_failures_gate.py django\n"
            "python scripts/ci/known_failures_gate.py node\n"
            "cd backend && .\\.venv\\Scripts\\python.exe manage.py check_database\n"
            "cd frontend && npm run type-check && npm run build"
        )),
    ])

    return sections


def add_docx_footer_page_number(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r1 = p.add_run("Legacy Code Modernization Platform — Complete Technical Project Report   |   Page ")
    r1.font.size = Pt(8.5)
    r1.font.color.rgb = RGBColor(100, 116, 139)
    fldSimple = OxmlElement("w:fldSimple")
    fldSimple.set(qn("w:instr"), "PAGE")
    p._p.append(fldSimple)


def build_docx(sections):
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.8)
        s.right_margin = Inches(0.8)
        add_docx_footer_page_number(s)
        hdr = s.header.paragraphs[0]
        hdr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        hr = hdr.add_run("LegacyForge — Complete Technical Project Report")
        hr.font.size = Pt(8.5)
        hr.font.color.rgb = RGBColor(100, 116, 139)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)

    # 1. Cover Page
    doc.add_paragraph().paragraph_format.space_before = Pt(72)
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rt = t.add_run("Legacy Code Modernization Platform\nComplete Technical Project Report")
    rt.bold = True
    rt.font.size = Pt(24)
    rt.font.color.rgb = RGBColor(15, 23, 42)

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rs = sub.add_run("Secure, Intelligent and Scalable (LegacyForge)\nSource-Code Audit, Live Execution, Architecture, Testing & Evidence Documentation")
    rs.font.size = Pt(13)
    rs.font.color.rgb = RGBColor(37, 99, 235)

    doc.add_paragraph().paragraph_format.space_before = Pt(36)
    meta_tbl = doc.add_table(rows=6, cols=2)
    meta_tbl.style = "Table Grid"
    meta_rows = [
        ("Project Name", "Legacy Code Modernization Platform (LegacyForge)"),
        ("Workspace Path", "C:\\Users\\admin\\Downloads\\Legacy_final"),
        ("Verification Date", "December 4, 2026"),
        ("Runtime Verified", "React 18.3.1 / Vite 5.4.21 + Django 5.2.20 / Python 3.11.16 + PostgreSQL 18.6"),
        ("Live Demo Request ID", "32c46881-f0d0-4846-ac4e-4315c7b47ffe (Spring PetClinic -> Django 5.0 + React 18)"),
        ("AI Execution Mode", "Deterministic offline mode (AI_PROVIDER=disabled; no live LLM credentials)"),
    ]
    for i, (k, v) in enumerate(meta_rows):
        meta_tbl.rows[i].cells[0].text = k
        meta_tbl.rows[i].cells[1].text = v
        for p in meta_tbl.rows[i].cells[0].paragraphs:
            for r in p.runs:
                r.bold = True

    doc.add_page_break()

    # Table of Contents listing
    h_toc = doc.add_heading("1. Cover Page & Table of Contents", level=1)
    toc_p = doc.add_paragraph("Document Sections:")
    toc_p.runs[0].bold = True
    for s in sections:
        tp = doc.add_paragraph(f"{s['num']}. {s['title']}", style="List Number")
        tp.paragraph_format.space_after = Pt(2)
    doc.add_page_break()

    for s in sections:
        h = doc.add_heading(f"{s['num']}. {s['title']}", level=1)
        for run in h.runs:
            run.font.color.rgb = RGBColor(15, 23, 42)
        for blk in s["blocks"]:
            kind = blk[0]
            if kind == "h2":
                doc.add_heading(blk[1], level=2)
            elif kind == "p":
                p = doc.add_paragraph(blk[1])
                p.paragraph_format.space_after = Pt(6)
            elif kind == "bullets":
                for item in blk[1]:
                    bp = doc.add_paragraph(item, style="List Bullet")
                    bp.paragraph_format.space_after = Pt(3)
            elif kind == "code":
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.2)
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(6)
                r = p.add_run(blk[1])
                r.font.name = "Consolas"
                r.font.size = Pt(8.2)
            elif kind == "table":
                headers, rows = blk[1], blk[2]
                tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
                tbl.style = "Table Grid"
                tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                for j, col_name in enumerate(headers):
                    cell = tbl.rows[0].cells[j]
                    cell.text = col_name
                    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="1E293B"/>')
                    cell._tc.get_or_add_tcPr().append(shading)
                    for cp in cell.paragraphs:
                        for cr in cp.runs:
                            cr.bold = True
                            cr.font.size = Pt(9)
                            cr.font.color.rgb = RGBColor(255, 255, 255)
                for r_idx, row in enumerate(rows):
                    for c_idx, val in enumerate(row):
                        cell = tbl.rows[r_idx + 1].cells[c_idx]
                        cell.text = str(val)
                        for cp in cell.paragraphs:
                            for cr in cp.runs:
                                cr.font.size = Pt(8.5)
                doc.add_paragraph().paragraph_format.space_after = Pt(4)
            elif kind == "img":
                img_path, caption, max_w = Path(blk[1]), blk[2], blk[3]
                if img_path.exists():
                    with PILImage.open(img_path) as im:
                        w_px, h_px = im.size
                    aspect = h_px / max(w_px, 1)
                    width_in = min(max_w, 6.6)
                    if width_in * aspect > 7.8:
                        width_in = 7.8 / aspect
                    ip = doc.add_paragraph()
                    ip.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    ip.add_run().add_picture(str(img_path), width=Inches(width_in))
                    cp = doc.add_paragraph()
                    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    cr = cp.add_run(caption)
                    cr.italic = True
                    cr.font.size = Pt(9)
                    cr.font.color.rgb = RGBColor(71, 85, 105)

    doc.save(str(DOCX_PATH))
    print(f"[SAVED DOCX] {DOCX_PATH}")


def _pdf_header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748B"))
    canvas.drawString(0.7 * inch, LETTER[1] - 0.45 * inch, "Legacy Code Modernization Platform — Complete Technical Project Report")
    canvas.drawRightString(LETTER[0] - 0.7 * inch, 0.45 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf(sections):
    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=LETTER,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch,
        title="Legacy Code Modernization Platform — Complete Technical Project Report",
    )
    styles = getSampleStyleSheet()
    s_title = ParagraphStyle("CoverTitle", parent=styles["Title"], fontSize=22, leading=28, textColor=colors.HexColor("#0F172A"), alignment=TA_CENTER)
    s_sub = ParagraphStyle("CoverSub", parent=styles["Normal"], fontSize=12, leading=16, textColor=colors.HexColor("#2563EB"), alignment=TA_CENTER)
    s_h1 = ParagraphStyle("H1Custom", parent=styles["Heading1"], fontSize=15, leading=20, textColor=colors.HexColor("#0F172A"), spaceBefore=12, spaceAfter=6)
    s_h2 = ParagraphStyle("H2Custom", parent=styles["Heading2"], fontSize=12, leading=16, textColor=colors.HexColor("#1E40AF"), spaceBefore=8, spaceAfter=4)
    s_body = ParagraphStyle("BodyCustom", parent=styles["Normal"], fontSize=9.5, leading=13.5, spaceAfter=5)
    s_bullet = ParagraphStyle("BulletCustom", parent=s_body, leftIndent=14, firstLineIndent=-8)
    s_cap = ParagraphStyle("CaptionCustom", parent=styles["Normal"], fontSize=8.5, leading=11, alignment=TA_CENTER, textColor=colors.HexColor("#475569"), spaceAfter=8)
    s_code = ParagraphStyle("CodeCustom", fontName="Courier", fontSize=7.2, leading=9.2, backColor=colors.HexColor("#F8FAFC"), leftIndent=6, rightIndent=6)
    s_cell = ParagraphStyle("CellCustom", parent=styles["Normal"], fontSize=8, leading=10.5)
    s_cell_hdr = ParagraphStyle("CellHdr", parent=s_cell, textColor=colors.white, fontName="Helvetica-Bold")

    def esc(text: str) -> str:
        return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    story = []
    # Cover Page
    story.append(Spacer(1, 1.5 * inch))
    story.append(Paragraph("Legacy Code Modernization Platform<br/>Complete Technical Project Report", s_title))
    story.append(Spacer(1, 0.25 * inch))
    story.append(Paragraph("Secure, Intelligent and Scalable (LegacyForge)<br/>Architecture, Live Execution, Screenshot Evidence, and Quality Verification", s_sub))
    story.append(Spacer(1, 0.6 * inch))

    meta_data = [
        [Paragraph("<b>Attribute</b>", s_cell_hdr), Paragraph("<b>Verified Detail</b>", s_cell_hdr)],
        [Paragraph("Project Name", s_cell), Paragraph("Legacy Code Modernization Platform (LegacyForge)", s_cell)],
        [Paragraph("Workspace", s_cell), Paragraph("C:\\Users\\admin\\Downloads\\Legacy_final", s_cell)],
        [Paragraph("Verification Date", s_cell), Paragraph("December 4, 2026", s_cell)],
        [Paragraph("Runtime Stack", s_cell), Paragraph("React 18.3.1 / Vite 5.4.21 + Django 5.2.20 / Python 3.11.16 + PostgreSQL 18.6", s_cell)],
        [Paragraph("Live Workflow Run", s_cell), Paragraph("32c46881-f0d0-4846-ac4e-4315c7b47ffe (Spring PetClinic -&gt; Django 5.0 + React 18, 96% QA PASS)", s_cell)],
        [Paragraph("AI Execution Mode", s_cell), Paragraph("Deterministic offline mode (AI_PROVIDER=disabled)", s_cell)],
    ]
    meta_t = Table(meta_data, colWidths=[1.8 * inch, 5.1 * inch])
    meta_t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E293B")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(meta_t)
    story.append(PageBreak())

    # Section 1 TOC page
    story.append(Paragraph("1. Cover Page &amp; Table of Contents", s_h1))
    for s in sections:
        story.append(Paragraph(f"{s['num']}. {esc(s['title'])}", s_body))
    story.append(PageBreak())

    usable_w = LETTER[0] - 1.4 * inch
    usable_h = LETTER[1] - 1.8 * inch

    for s in sections:
        story.append(Paragraph(f"{s['num']}. {esc(s['title'])}", s_h1))
        for blk in s["blocks"]:
            kind = blk[0]
            if kind == "h2":
                story.append(Paragraph(esc(blk[1]), s_h2))
            elif kind == "p":
                story.append(Paragraph(esc(blk[1]), s_body))
            elif kind == "bullets":
                for item in blk[1]:
                    story.append(Paragraph(f"• {esc(item)}", s_bullet))
            elif kind == "code":
                story.append(Preformatted(blk[1], s_code))
                story.append(Spacer(1, 6))
            elif kind == "table":
                headers, rows = blk[1], blk[2]
                ncols = len(headers)
                col_w = [usable_w / ncols] * ncols
                if ncols == 2:
                    col_w = [usable_w * 0.28, usable_w * 0.72]
                elif ncols == 3:
                    col_w = [usable_w * 0.25, usable_w * 0.45, usable_w * 0.30]
                elif ncols == 4:
                    col_w = [usable_w * 0.20, usable_w * 0.32, usable_w * 0.24, usable_w * 0.24]
                elif ncols == 5:
                    col_w = [usable_w * 0.22, usable_w * 0.08, usable_w * 0.22, usable_w * 0.30, usable_w * 0.18]
                elif ncols == 6:
                    col_w = [usable_w * 0.09, usable_w * 0.14, usable_w * 0.19, usable_w * 0.24, usable_w * 0.14, usable_w * 0.20]
                elif ncols == 7:
                    col_w = [usable_w * 0.18, usable_w * 0.25, usable_w * 0.09, usable_w * 0.09, usable_w * 0.15, usable_w * 0.12, usable_w * 0.12]
                tdata = [[Paragraph(esc(h), s_cell_hdr) for h in headers]]
                for row in rows:
                    tdata.append([Paragraph(esc(c), s_cell) for c in row])
                t = Table(tdata, colWidths=col_w, repeatRows=1)
                t.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E293B")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("TOPPADDING", (0, 0), (-1, -1), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ]))
                story.append(t)
                story.append(Spacer(1, 8))
            elif kind == "img":
                img_path, caption, max_w_in = Path(blk[1]), blk[2], blk[3]
                if img_path.exists():
                    with PILImage.open(img_path) as im:
                        w_px, h_px = im.size
                    aspect = h_px / max(w_px, 1)
                    w_pt = min(max_w_in * inch, usable_w)
                    h_pt = w_pt * aspect
                    if h_pt > usable_h * 0.72:
                        h_pt = usable_h * 0.72
                        w_pt = h_pt / aspect
                    story.append(Spacer(1, 4))
                    story.append(RLImage(str(img_path), width=w_pt, height=h_pt))
                    story.append(Paragraph(f"<i>{esc(caption)}</i>", s_cap))

    doc.build(story, onFirstPage=_pdf_header_footer, onLaterPages=_pdf_header_footer)
    print(f"[SAVED PDF] {PDF_PATH}")


def main():
    sections = build_sections()
    build_docx(sections)
    build_pdf(sections)


if __name__ == "__main__":
    main()
