import streamlit as st
import json
import os
from pipeline.intent import extract_intent
from pipeline.design import generate_design
from pipeline.schema_gen import generate_schema
from pipeline.api_gen import generate_api
from pipeline.auth_gen import generate_auth
from pipeline.ui_gen import generate_ui
from validator.consistency_checker import check_consistency
from validator.checker import validate_schema
from repair.fixer import repair_schema
from runtime.simulate import simulate_runtime
from generator.schema_writer import write_schema
from generator.backend_writer import write_backend
from generator.frontend_writer import write_frontend
import streamlit.components.v1 as components

# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------

st.set_page_config(
    page_title="AI App Compiler",
    page_icon="⚡",
    layout="wide"
)


# ------------------------------------------------
# CSS
# ------------------------------------------------

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.stApp{
    background:linear-gradient(
        135deg,
        #f8fafc 0%,
        #eef2ff 100%
    );
}

.block-container{
    padding-top:1rem;
    max-width:1400px;
}

/* SIDEBAR */

section[data-testid="stSidebar"]{
    background:#ffffff;
    border-right:1px solid #e8edf6;
    padding-top:1rem;
}

section[data-testid="stSidebar"] *{
    color:#0f172a !important;
}

/* LOGO */

.logo{
    font-size:22px;
    font-weight:700;
    color:#111827;
    margin-bottom:10px;
}

/* TITLE */

.title{
    text-align:center;
    font-size:72px;
    font-weight:800;

    background:linear-gradient(
        90deg,
        #2563eb,
        #7c3aed
    );

    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;

    margin-bottom:6px;
}

/* SUBTITLE */

.subtitle{
    text-align:center;
    color:#6b7280;
    font-size:20px;
    margin-bottom:48px;
}

/* PROMPT CARDS */

.prompt-card{
    background:white;
    border:1px solid #edf2f7;
    border-radius:22px;
    padding:18px;
    margin-bottom:14px;
    box-shadow:0 6px 18px rgba(15,23,42,.05);
    transition:.2s;
}

.prompt-card:hover{
    transform:translateY(-2px);
    box-shadow:0 10px 24px rgba(15,23,42,.08);
}

.prompt-row{
    display:flex;
    align-items:center;
    justify-content:space-between;
}

.prompt-left{
    display:flex;
    gap:14px;
    align-items:center;
}

.prompt-icon{
    width:56px;
    height:56px;
    border-radius:16px;
    background:#f3f0ff;
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:26px;
}

.prompt-title{
    font-size:16px;
    font-weight:700;
    color:#111827;
}

.prompt-desc{
    color:#6b7280;
    font-size:14px;
}

/* PIPELINE */

.step{
    display:flex;
    align-items:center;
    gap:12px;
    margin-bottom:16px;
}

.circle{
    width:28px;
    height:28px;
    border-radius:50%;
    border:2px solid #8b5cf6;
    color:#8b5cf6;
    display:flex;
    align-items:center;
    justify-content:center;
    font-weight:700;
    font-size:13px;
}

.step-text{
    font-size:16px;
    font-weight:600;
}

/* INPUT */

.input-card{
    background:rgba(255,255,255,.75);
    border:1px solid rgba(255,255,255,.7);
    border-radius:28px;
    padding:8px;
    box-shadow:0 8px 30px rgba(15,23,42,.05);
}

.stTextArea textarea{
    border-radius:24px !important;
    border:2px solid #d9e1ec !important;
    background:white !important;
    color:#0f172a !important;
    font-size:18px !important;
    padding:18px !important;
}

/* BUTTON */

.stButton button{
    width:100%;
    border:none;
    border-radius:18px;
    padding:15px;
    color:white;
    font-size:18px;
    font-weight:700;

    background:linear-gradient(
        90deg,
        #2563eb,
        #7c3aed
    );

    box-shadow:
        0 8px 24px rgba(59,130,246,.22);

    transition:.25s;
}

.stButton button:hover{
    transform:translateY(-2px);
    box-shadow:
        0 12px 28px rgba(124,58,237,.28);
}

/* SUCCESS */

.stSuccess{
    border-radius:18px;
}

/* METRICS */

[data-testid="metric-container"]{
    background:rgba(255,255,255,.72);
    border:1px solid #e5eaf3;
    border-radius:20px;
    padding:18px;
    box-shadow:0 5px 18px rgba(15,23,42,.05);
}

/* TABS */

.stTabs [role="tab"]{
    border-radius:14px;
    padding:10px 18px;
    font-weight:600;
    color:#475569;
}

.stTabs [aria-selected="true"]{
    background:
        linear-gradient(
            90deg,
            #2563eb,
            #7c3aed
        ) !important;
    color:white !important;
}

/* JSON */

.stJson{
    border-radius:18px;
    border:1px solid #e5e7eb;
}

</style>
""", unsafe_allow_html=True)


# ------------------------------------------------
# PIPELINE
# ------------------------------------------------

# ------------------------------------------------
# PIPELINE
# ------------------------------------------------

def run_pipeline(prompt):

    # STEP 1 — Intent
    intent = extract_intent(prompt)

    if "error" in intent:
        return intent

    # STEP 2 — Design
    design = generate_design(intent)

    # STEP 3 — UI
    ui = generate_ui(design)

    # STEP 4 — API
    api = generate_api(design)

    # STEP 5 — Auth
    auth = generate_auth(design)

    # STEP 6 — Schema
    schema = generate_schema(design)

    # STEP 7 — Validation
    validation = validate_schema(
        schema,
        design
    )

    # STEP 8 — Consistency
    consistency = check_consistency(
        design,
        ui,
        api,
        auth,
        schema
    )

    # STEP 9 — Repair
    if (
        not validation["valid"]
        or
        not consistency["valid"]
    ):

        repaired = repair_schema(
            schema,
            design,
            api,
            auth,
            ui
        )

        # Update repaired outputs
        schema = repaired["schema"]
        api = repaired["api"]
        auth = repaired["auth"]
        ui = repaired["ui"]

        # Re-validate after repair
        validation = validate_schema(
            schema,
            design
        )

        # Re-check consistency after repair
        consistency = check_consistency(
            design,
            ui,
            api,
            auth,
            schema
        )

    # STEP 10 — Runtime
    runtime = simulate_runtime(schema)
    # WRITE ARTIFACTS

    schema_file = write_schema(schema)

    backend_file = write_backend(api)

    frontend_file = write_frontend(ui)

    return {
        "intent": intent,
        "design": design,
        "ui": ui,
        "api": api,
        "auth": auth,
        "schema": schema,
        "validation": validation,
        "consistency": consistency,
        "runtime": runtime,
        "schema_file": schema_file,
        "backend_file": backend_file,
        "frontend_file": frontend_file
    }

# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------

with st.sidebar:

    st.markdown(
        '<div class="logo">⚡ AI Compiler</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### ✨ Example Prompts")

    st.markdown("""
    <div class="prompt-card">
        <div class="prompt-row">
            <div class="prompt-left">
                <div class="prompt-icon">👥</div>
                <div>
                    <div class="prompt-title">Build a CRM</div>
                    <div class="prompt-desc">with login and payments</div>
                </div>
            </div>
            ➜
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="prompt-card">
        <div class="prompt-row">
            <div class="prompt-left">
                <div class="prompt-icon">🛒</div>
                <div>
                    <div class="prompt-title">Create an</div>
                    <div class="prompt-desc">e-commerce app<br>with cart and checkout</div>
                </div>
            </div>
            ➜
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="prompt-card">
        <div class="prompt-row">
            <div class="prompt-left">
                <div class="prompt-icon">🏥</div>
                <div>
                    <div class="prompt-title">Build a hospital</div>
                    <div class="prompt-desc">management system</div>
                </div>
            </div>
            ➜
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### ⚙ Pipeline")

    steps = [
        "Intent",
        "Design",
        "Schema",
        "Validation",
        "Repair",
        "Runtime"
    ]

    for i, step in enumerate(steps, 1):
        st.markdown(
            f"""
            <div class="step">
                <div class="circle">{i}</div>
                <div class="step-text">{step}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ------------------------------------------------
# HEADER
# ------------------------------------------------

st.markdown(
    '<div class="title">⚡ AI APP COMPILER</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Natural language → validated app architecture</div>',
    unsafe_allow_html=True
)


# ------------------------------------------------
# INPUT
# ------------------------------------------------

st.markdown('<div class="input-card">', unsafe_allow_html=True)

prompt = st.text_area(
    "Enter app idea",
    placeholder="Describe the application you want to build...",
    height=140
)

generate = st.button(
    "🚀 Generate Architecture",
    use_container_width=True
)

st.markdown('</div>', unsafe_allow_html=True)


# ------------------------------------------------
# RESULTS
# ------------------------------------------------

if generate:

    with st.spinner(
        "Compiling architecture..."
    ):
        result = run_pipeline(prompt)

    if "error" in result:

        st.error(result["error"])

    else:

        st.success(
            "Pipeline executed successfully"
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Validation",
                "✅ Passed"
                if result["validation"]["valid"]
                else "❌ Failed"
            )

        with c2:
            st.metric(
                "Runtime",
                "✅ Success"
                if result["runtime"]["success"]
                else "❌ Failed"
            )

        with c3:
            st.metric(
                "Tables",
                len(
                    result["schema"].get(
                        "tables",
                        []
                    )
                )
            )

        st.markdown("---")

        tabs = st.tabs([
    "🧠 Intent",
    "🏗 Design",
    "🖥 UI",
    "🌐 API",
    "🔐 Auth",
    "🗄 Schema",
    "✅ Validation",
    "🔍 Consistency",
    "⚡ Runtime"
])

        with tabs[0]:
            st.json(result["intent"])

        with tabs[1]:
            st.json(result["design"])

        with tabs[2]:
            st.json(result["ui"])

        with tabs[3]:
            st.json(result["api"])

        with tabs[4]:
            st.json(result["auth"])

        with tabs[5]:
            st.json(result["schema"])

        with tabs[6]:
            st.json(result["validation"])

        with tabs[7]:
            st.json(result["consistency"])
        
# ------------------------------------------------
# GENERATED FILES
# ------------------------------------------------

        st.markdown("---")

        st.subheader("📦 Generated Artifacts")

        c1, c2, c3 = st.columns(3)

        # SQL
        with c1:

            st.markdown("### 🗄 SQL Schema")

            with open(
                result["schema_file"]["file"],
                "r",
                encoding="utf-8"
            ) as f:

                sql_code = f.read()

            st.code(
                sql_code,
                language="sql"
            )

            st.download_button(
                "⬇ Download SQL",
                sql_code,
                file_name="schema.sql",
                mime="text/sql"
            )

        # Backend
        with c2:

            st.markdown("### ⚙ Backend")

            with open(
                result["backend_file"]["file"],
                "r",
                encoding="utf-8"
            ) as f:

                backend_code = f.read()

            st.code(
                backend_code,
                language="python"
            )

            st.download_button(
                "⬇ Download Backend",
                backend_code,
                file_name="main.py",
                mime="text/plain"
            )

        # Frontend
        with c3:
            st.markdown("### 🎨 Frontend")

            if (
                result.get("frontend_file")
                and
                result["frontend_file"].get("file")
            ):

                # Read frontend code
                with open(
                    result["frontend_file"]["file"],
                    "r",
                    encoding="utf-8"
                ) as f:
                    frontend_code = f.read()

                # Show frontend code
                st.code(
                    frontend_code,
                    language="html"
                )

                # Download button
                st.download_button(
                    "⬇ Download Frontend",
                    frontend_code,
                    file_name="index.html",
                    mime="text/html"
                )

# -----------------------------------------
# LIVE FRONTEND PREVIEW
# -----------------------------------------

        st.markdown("---")
        st.markdown("## 👀 Live Frontend Preview")

        if (
            result.get("frontend_file")
            and
            result["frontend_file"].get("file")
        ):

            with open(
                result["frontend_file"]["file"],
                "r",
                encoding="utf-8"
            ) as f:
                html_code = f.read()

            components.html(
                html_code,
                height=700,
                scrolling=True
            )

            st.markdown("---")
            st.header("📊 Evaluation Metrics")

            metrics_file = "metrics/results.json"

            if os.path.exists(metrics_file):

                with open(metrics_file, "r") as f:
                    metrics = json.load(f)

                c1, c2, c3 = st.columns(3)

                with c1:
                    st.metric(
                        "Success Rate",
                        f"{metrics.get('success_rate', 0)}%"
                    )

                with c2:
                    st.metric(
                        "Avg Latency",
                        f"{metrics.get('avg_latency', 0)} sec"
                    )

                with c3:
                    st.metric(
                        "Avg Repairs",
                        metrics.get('avg_repairs', 0)
                    )
                st.subheader("Failure Analysis")

                failures = {}

                for r in metrics["results"]:

                    if not r["success"]:

                        failure = r["failure_type"]

                        failures[failure] = (
                            failures.get(failure, 0) + 1
                        )

                if failures:

                    st.json(failures)

                else:

                    st.success(
                        "No failures detected"
                    )
                st.subheader("Export Evaluation Report")

                with open(
                    "metrics/results.json",
                    "r"
                ) as f:

                    report_data = f.read()

                st.download_button(
                    label="📥 Download Evaluation Report",
                    data=report_data,
                    file_name="evaluation_report.json",
                    mime="application/json"
                )

            else:
                st.info(
                    "Run evaluation first to generate metrics."
                )