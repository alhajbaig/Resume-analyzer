import streamlit as st
from utils.parser import extract_text_from_pdf
from utils.preprocess import preprocess_text
from utils.analyzer import calculate_similarity


# PAGE CONFIG
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# CUSTOM CSS
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"]  {
    font-family: 'Poppins', sans-serif;
    background-color: #0F172A;
    color: white;
}

/* MAIN CONTAINER */
.main {
    background: linear-gradient(to bottom right, #0F172A, #111827);
}

/* HEADER */
.main-title {
    text-align: center;
    font-size: 52px;
    font-weight: 700;
    color: white;
    margin-top: 10px;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: #CBD5E1;
    margin-bottom: 40px;
}

/* GLASS CARD */
.card {
    background: rgba(255,255,255,0.05);
    padding: 30px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0px 8px 30px rgba(0,0,0,0.3);
    margin-bottom: 25px;
}

/* SCORE CARD */
.score-card {
    background: linear-gradient(135deg, #2563EB, #06B6D4);
    padding: 40px;
    border-radius: 25px;
    text-align: center;
    box-shadow: 0px 10px 35px rgba(37,99,235,0.4);
}

.score-text {
    font-size: 20px;
    color: white;
    font-weight: 500;
}

.score-number {
    font-size: 70px;
    font-weight: 700;
    color: white;
}

/* SECTION TITLES */
.section-title {
    font-size: 24px;
    font-weight: 600;
    margin-bottom: 20px;
    color: white;
}

/* SKILLS */
.skill-pill {
    display: inline-block;
    padding: 10px 18px;
    margin: 8px 6px;
    border-radius: 30px;
    font-size: 14px;
    font-weight: 500;
}

.match {
    background-color: rgba(34,197,94,0.2);
    border: 1px solid #22C55E;
    color: #86EFAC;
}

.missing {
    background-color: rgba(239,68,68,0.2);
    border: 1px solid #EF4444;
    color: #FCA5A5;
}

/* BUTTON */
.stButton>button {
    width: 100%;
    background: linear-gradient(135deg, #2563EB, #06B6D4);
    color: white;
    border: none;
    padding: 14px;
    font-size: 18px;
    font-weight: 600;
    border-radius: 12px;
    transition: 0.3s ease;
}

.stButton>button:hover {
    transform: scale(1.02);
    background: linear-gradient(135deg, #1D4ED8, #0891B2);
}

/* FILE UPLOADER */
[data-testid="stFileUploader"] {
    background-color: rgba(255,255,255,0.03);
    padding: 15px;
    border-radius: 15px;
}

/* TEXT AREA */
textarea {
    border-radius: 15px !important;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    "<div class='main-title'>📄 AI Resume Analyzer</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Smart ATS Resume Matching Using AI & NLP</div>",
    unsafe_allow_html=True
)


# SIDEBAR
st.sidebar.title("⚡ AI Resume Analyzer")

st.sidebar.markdown("""
### Features
- AI Resume Matching
- ATS Score Calculation
- Skill Gap Detection
- Semantic Similarity
- NLP Text Processing

---

### Tech Stack
- Streamlit
- Python
- NLP
- Sentence Transformers
- Machine Learning
""")

st.sidebar.success("Professional AI-Powered ATS System")


# MAIN LAYOUT
left, right = st.columns([1,1])


# LEFT SIDE
with left:

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.markdown(
        "<div class='section-title'>📤 Upload Resume</div>",
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Upload your Resume (PDF)",
        type=["pdf"]
    )

    st.markdown("</div>", unsafe_allow_html=True)


# RIGHT SIDE
with right:

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.markdown(
        "<div class='section-title'>📝 Job Description</div>",
        unsafe_allow_html=True
    )

    job_description = st.text_area(
        "Paste Job Description Here",
        height=260
    )

    st.markdown("</div>", unsafe_allow_html=True)


# BUTTON
analyze = st.button("🚀 Analyze Resume")


# ANALYSIS
if analyze:

    if uploaded_file is not None and job_description.strip() != "":

        # EXTRACT TEXT
        resume_text = extract_text_from_pdf(uploaded_file)

        # PREPROCESS TEXT
        clean_resume = preprocess_text(resume_text)
        clean_jd = preprocess_text(job_description)

        # CALCULATE SCORE
        score = calculate_similarity(
            clean_resume,
            clean_jd
        )


        # SCORE DISPLAY
        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class='score-card'>
                <div class='score-text'>ATS MATCH SCORE</div>
                <div class='score-number'>{score}%</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.progress(int(score))


        # FEEDBACK
        if score >= 80:
            st.success("✅ Excellent Match! Your resume strongly matches the job description.")

        elif score >= 60:
            st.warning("⚠️ Good Match! Some improvements can increase your ATS score.")

        else:
            st.error("❌ Low Match Score! Add more relevant skills and experience.")


        # SKILLS DATABASE
        skills = [
            "python",
            "machine learning",
            "deep learning",
            "sql",
            "tensorflow",
            "keras",
            "nlp",
            "streamlit",
            "fastapi",
            "aws",
            "azure",
            "data science",
            "communication",
            "leadership",
            "teamwork",
            "problem solving",
            "langchain",
            "rag",
            "llm",
            "mlops"
        ]


        matched_skills = []
        missing_skills = []

        for skill in skills:

            if skill in clean_resume and skill in clean_jd:
                matched_skills.append(skill)

            elif skill in clean_jd and skill not in clean_resume:
                missing_skills.append(skill)


        st.markdown("<br>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)


        # MATCHED SKILLS
        with col1:

            st.markdown(
                "<div class='section-title'>✅ Matching Skills</div>",
                unsafe_allow_html=True
            )

            st.markdown("<div class='card'>", unsafe_allow_html=True)

            if matched_skills:

                for skill in matched_skills:

                    st.markdown(
                        f"<span class='skill-pill match'>{skill.title()}</span>",
                        unsafe_allow_html=True
                    )

            else:
                st.write("No matching skills found")

            st.markdown("</div>", unsafe_allow_html=True)


        # MISSING SKILLS
        with col2:

            st.markdown(
                "<div class='section-title'>❌ Missing Skills</div>",
                unsafe_allow_html=True
            )

            st.markdown("<div class='card'>", unsafe_allow_html=True)

            if missing_skills:

                for skill in missing_skills:

                    st.markdown(
                        f"<span class='skill-pill missing'>{skill.title()}</span>",
                        unsafe_allow_html=True
                    )

            else:
                st.write("No missing skills")

            st.markdown("</div>", unsafe_allow_html=True)


        # EXPANDERS
        with st.expander("📄 Extracted Resume Text"):
            st.write(resume_text)

        with st.expander("🧹 Cleaned Resume Text"):
            st.write(clean_resume)


    else:
        st.warning("Please upload a resume and enter a job description.")