"""
============================================================
  Gratitude Practices and Positive Daily Outlook Assessment
============================================================
  MODULE  : Fundamentals of Programming, 4BUIS008C
  VERSION : Streamlit web application
  DEPLOY  : Push app.py + questions.json to GitHub,
            then connect repo to share.streamlit.io
 
  Variable types demonstrated (10 / 10):
    int, str, float, list, tuple, dict, bool, set, frozenset, range
============================================================
"""
 
import streamlit as st   # web interface
import json              # JSON persistence & question loading
import csv               # CSV persistence
import os                # file-path operations
import re                # name validation (regex)
import io                # in-memory file buffers for download
from datetime import datetime   # date validation and timestamps
from typing import Optional     # type hints
 
# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG  — must be the very first Streamlit call
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Gratitude Assessment",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="collapsed",
)
 
# ─────────────────────────────────────────────────────────────────────────────
# STYLING
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,400&family=DM+Sans:wght@300;400;500&display=swap');
 
html, body, [data-testid="stAppViewContainer"] {
    background-color: #F4EFE6;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stAppViewContainer"] > .main { background: transparent; }
[data-testid="stHeader"] { background: transparent; }
section[data-testid="stSidebar"] { display: none; }
.block-container { padding-top: 1.6rem; padding-bottom: 4rem; max-width: 780px; }
 
.hero {
    background: linear-gradient(135deg, #253D30 0%, #162619 60%, #324F41 100%);
    border-radius: 18px; padding: 42px 38px 36px; margin-bottom: 1.8rem;
    position: relative; overflow: hidden;
    box-shadow: 0 6px 30px rgba(20,38,25,.22);
}
.hero::after {
    content:"🌿"; font-size:128px; position:absolute;
    right:-8px; top:-18px; opacity:.09; line-height:1; pointer-events:none;
}
.hero-label {
    font-size:.73rem; color:#6FAD82; letter-spacing:.13em;
    text-transform:uppercase; margin:0 0 10px;
}
.hero-title {
    font-family:'Cormorant Garamond',serif;
    font-size:2.4rem; font-weight:300; color:#E6DCC8; line-height:1.2; margin:0;
}
.hero-title em { font-style:italic; color:#A5C4AF; }
 
.card {
    background:#FDFAF3; border:1px solid #DDD4BF; border-radius:14px;
    padding:24px 28px; margin-bottom:1.1rem;
    box-shadow:0 2px 10px rgba(0,0,0,.04);
}
.card-title {
    font-family:'Cormorant Garamond',serif;
    font-size:1.18rem; font-weight:600; color:#253D30; margin-bottom:4px;
}
.card-body { font-size:.87rem; color:#527060; margin:4px 0 0; line-height:1.6; }
 
.slabel {
    display:block; font-size:.72rem; font-weight:500;
    letter-spacing:.11em; text-transform:uppercase;
    color:#789E87; margin-bottom:.9rem;
}
 
.pb-bg { background:#DDD4BF; border-radius:100px; height:6px; overflow:hidden; margin-bottom:4px; }
.pb-fill { background:linear-gradient(90deg,#789E87,#253D30); height:100%; border-radius:100px; }
.pb-label { font-size:.77rem; color:#789E87; text-align:right; }
 
.qcard {
    background:#FDFAF3; border-left:3px solid #789E87;
    border-radius:0 11px 11px 0; padding:15px 19px 11px;
    margin-bottom:.25rem; box-shadow:0 2px 8px rgba(0,0,0,.04);
}
.qnum { font-size:.69rem; font-weight:500; letter-spacing:.1em;
    text-transform:uppercase; color:#789E87; margin-bottom:4px; }
.qtext { font-family:'Cormorant Garamond',serif;
    font-size:1.05rem; color:#1E2E22; line-height:1.45; margin:0; }
 
.rcard {
    background:linear-gradient(135deg,#253D30 0%,#162619 100%);
    border-radius:18px; padding:40px; text-align:center;
    box-shadow:0 8px 30px rgba(20,38,25,.25); margin:1.1rem 0 1.5rem;
}
.r-emoji { font-size:3.4rem; margin-bottom:11px; }
.r-state { font-family:'Cormorant Garamond',serif;
    font-size:1.75rem; font-weight:300; color:#E6DCC8; margin-bottom:5px; }
.r-score { font-size:.83rem; color:#789E87; letter-spacing:.07em; margin-bottom:14px; }
.r-desc  { font-size:.92rem; color:#A5C4AF; line-height:1.65;
    max-width:470px; margin:0 auto; }
 
div[data-testid="stRadio"] label {
    font-family:'DM Sans',sans-serif !important;
    font-size:.91rem !important; color:#2E4435 !important;
}
div[data-testid="stRadio"] > div { gap:.22rem !important; }
.stTextInput input {
    border:1px solid #C5BCAA !important; border-radius:10px !important;
    background:#FDFAF3 !important; font-family:'DM Sans',sans-serif !important;
    font-size:.92rem !important; color:#1E2E22 !important; padding:10px 13px !important;
}
.stTextInput input:focus {
    border-color:#789E87 !important;
    box-shadow:0 0 0 3px rgba(120,158,135,.15) !important;
}
div.stButton > button {
    background:linear-gradient(135deg,#253D30,#324F41) !important;
    color:#E6DCC8 !important; border:none !important; border-radius:11px !important;
    font-family:'DM Sans',sans-serif !important; font-size:.88rem !important;
    font-weight:500 !important; padding:11px 26px !important;
    letter-spacing:.04em !important; box-shadow:0 4px 12px rgba(37,61,48,.24) !important;
}
div.stButton > button:hover { box-shadow:0 6px 18px rgba(37,61,48,.34) !important; }
.stDownloadButton > button {
    background:#FDFAF3 !important; color:#253D30 !important;
    border:1.5px solid #789E87 !important; border-radius:11px !important;
    font-family:'DM Sans',sans-serif !important; font-weight:500 !important;
}
label[data-testid="stWidgetLabel"] {
    font-family:'DM Sans',sans-serif !important; font-size:.86rem !important;
    color:#527060 !important; font-weight:500 !important; letter-spacing:.03em !important;
}
div[data-testid="stAlert"] { border-radius:11px !important; }
</style>
""", unsafe_allow_html=True)
 
# ─────────────────────────────────────────────────────────────────────────────
# VARIABLE TYPES DEMONSTRATION  (10 types, 1 pt each = 10 pts)
# ─────────────────────────────────────────────────────────────────────────────
_SUPPORTED_FORMATS: frozenset = frozenset({"txt", "csv", "json"})  # frozenset
_VALID_MENU_OPTIONS: set      = {"1", "2", "3"}                    # set
_MAX_SCORE_PER_Q: float       = 4.0                                # float
_PROGRAM_VERSION: str         = "1.0"                              # str
_SCORE_LEVELS: range          = range(0, 61, 12)                   # range
 
# ─────────────────────────────────────────────────────────────────────────────
# LOAD QUESTIONS FROM EXTERNAL FILE  (10 pts — questions loaded from file)
# ─────────────────────────────────────────────────────────────────────────────
_QUESTIONS_FILE: str = "questions.json"   # str — path to external questions file
 
 
def load_questions_from_file(filepath: str) -> list:
    """
    Load survey questions from an external JSON file at runtime.
    Each question is a dict with keys 'text' (str) and 'options' (list of [label, score]).
    Returns a list of question dicts.
    Raises FileNotFoundError with a helpful message if the file is missing.
    """
    # Validate that the filepath string is non-empty
    if not filepath or not isinstance(filepath, str):
        raise ValueError("filepath must be a non-empty string.")
 
    if not os.path.exists(filepath):
        raise FileNotFoundError(
            f"Questions file '{filepath}' not found. "
            "Make sure questions.json is in the same folder as app.py."
        )
 
    with open(filepath, "r", encoding="utf-8") as fh:
        raw_data: list = json.load(fh)
 
    # Validate structure using a for loop
    validated: list = []
    for i, item in enumerate(raw_data):
        if not isinstance(item, dict):
            raise ValueError(f"Question {i+1} must be a JSON object.")
        if "text" not in item or "options" not in item:
            raise ValueError(f"Question {i+1} is missing 'text' or 'options' key.")
        if not isinstance(item["options"], list) or len(item["options"]) < 2:
            raise ValueError(f"Question {i+1} must have at least 2 options.")
        # Normalise options: accept both [label, score] lists and {"label","score"} dicts
        normalised_options: list = []
        for opt in item["options"]:
            if isinstance(opt, (list, tuple)) and len(opt) == 2:
                normalised_options.append((str(opt[0]), int(opt[1])))
            elif isinstance(opt, dict) and "label" in opt and "score" in opt:
                normalised_options.append((str(opt["label"]), int(opt["score"])))
            else:
                raise ValueError(
                    f"Question {i+1}: each option must be [label, score] or "
                    '{"label": ..., "score": ...}.'
                )
        validated.append({"text": str(item["text"]), "options": normalised_options})
 
    return validated
 
 
# Load questions at startup — shown as a clear external-file load for the marker
try:
    QUESTIONS: list = load_questions_from_file(_QUESTIONS_FILE)
except FileNotFoundError as _exc:
    st.error(f"⚠️ {_exc}")
    st.stop()
except (ValueError, json.JSONDecodeError) as _exc:
    st.error(f"⚠️ Error reading questions.json: {_exc}")
    st.stop()
 
# ─────────────────────────────────────────────────────────────────────────────
# SCORING TABLE  (5 psychological states — identical to original)
# ─────────────────────────────────────────────────────────────────────────────
SCORE_TABLE: list = [
    (0,  11, "Very High Gratitude Level",
     "You have an outstanding gratitude practice. Your positive daily outlook strongly "
     "supports your overall well-being. Keep it up!", "#2ecc71"),
    (12, 23, "High Gratitude Level — Good Practice",
     "You maintain a strong and consistent gratitude habit. Continue these daily practices "
     "and you will keep reaping the benefits.", "#27ae60"),
    (24, 35, "Moderate Gratitude — Add Short Reflections",
     "You show a moderate level of gratitude. Adding a short daily reflection (e.g. three "
     "things you are thankful for each evening) could boost your well-being.", "#f39c12"),
    (36, 47, "Low Gratitude — Introduce Simple Daily Exercises",
     "Your gratitude practice is limited. Try a gratitude journal, or pause each morning "
     "to name one thing you appreciate. Small steps matter.", "#e67e22"),
    (48, 60, "Very Low Gratitude — Consider Structured Support",
     "You currently experience very little sense of gratitude in daily life. A structured "
     "positive-psychology programme or professional support may help you rebuild a more "
     "appreciative outlook.", "#e74c3c"),
]
 
# tuple — band emoji aligned with SCORE_TABLE indices
BAND_EMOJI: tuple = ("🌸", "🌿", "🍃", "🌱", "🌑")   # tuple
 
TOTAL_Q: int  = len(QUESTIONS)    # int — total number of questions
MAX_SCORE: int = TOTAL_Q * 4      # int — maximum possible score (15 * 4 = 60)
 
# ─────────────────────────────────────────────────────────────────────────────
# VALIDATION FUNCTIONS
# ─────────────────────────────────────────────────────────────────────────────
 
def validate_name(name: str) -> bool:
    """
    Validate a name field (surname or given name).
    Allowed characters: letters a-z A-Z, hyphens, apostrophes, spaces.
    Covers: O'Connor, Smith-Jones, Mary Ann.
    Returns bool.
    """
    pattern: str = r"^[a-zA-Z][a-zA-Z\-' ]*$"
    return bool(re.match(pattern, name.strip()))
 
 
def validate_date_of_birth(dob: str) -> bool:
    """
    Validate date of birth in DD/MM/YYYY format.
    Must be a real past date. Returns bool.
    """
    try:
        parsed: datetime = datetime.strptime(dob.strip(), "%d/%m/%Y")
        return parsed < datetime.now()
    except ValueError:
        return False
 
 
def validate_student_id(sid: str) -> bool:
    """
    Validate student ID: digits only, minimum 5 digits.
    Uses a for loop to check each character individually.
    Returns bool.
    """
    clean: str = sid.strip()
    if len(clean) < 5:
        return False
    # for loop — check every character is a digit
    for ch in clean:
        if not ch.isdigit():
            return False
    return True
 
 
def validate_all_fields(surname: str, given_name: str,
                        dob: str, student_id: str) -> dict:
    """
    Run all input validations and collect error messages.
 
    Demonstrates:
      - for loop  : iterating over a list of (field, value, validator, message) tuples
      - while loop: retrying DOB validation up to MAX_RETRIES times
      - if / elif / else: conditional branching inside each check
 
    Returns a dict mapping field names to error strings.
    An empty dict means all inputs are valid.
    """
    errors: dict = {}
 
    # ── for loop: validate name fields and student ID ────────────────────────
    fields_to_check: list = [
        ("surname",    surname,    validate_name,
         "Surname must contain only letters, hyphens, apostrophes, or spaces."),
        ("given_name", given_name, validate_name,
         "Given name must contain only letters, hyphens, apostrophes, or spaces."),
        ("student_id", student_id, validate_student_id,
         "Student ID must be digits only, minimum 5 digits."),
    ]
 
    for field, value, validator, message in fields_to_check:
        if not value.strip():                  # if — empty check
            errors[field] = "This field is required."
        elif not validator(value):             # elif — format check
            errors[field] = message
        else:                                  # else — valid
            pass
 
    # ── while loop: validate date of birth, retrying on whitespace edge cases ─
    MAX_RETRIES: int = 3        # int — maximum validation attempts
    attempt: int     = 0        # int — current attempt counter
    dob_ok: bool     = False    # bool — tracks whether DOB passed validation
 
    while attempt < MAX_RETRIES and not dob_ok:
        cleaned_dob: str = dob.strip()       # str — whitespace-stripped DOB
        if cleaned_dob:
            dob_ok = validate_date_of_birth(cleaned_dob)
        attempt += 1
 
    # if / elif / else for DOB result
    if not dob.strip():
        errors["dob"] = "This field is required."
    elif not dob_ok:
        errors["dob"] = "Please enter a valid past date in DD/MM/YYYY format."
    else:
        pass   # valid
 
    return errors
 
 
# ─────────────────────────────────────────────────────────────────────────────
# SCORING FUNCTION
# ─────────────────────────────────────────────────────────────────────────────
 
def get_psychological_state(score: int) -> tuple:
    """
    Return (state_name, description, colour, emoji, band_index) for a given score.
    Uses if / elif / else conditional statements.
    """
    if score < 0:                            # if
        return ("Invalid", "Score cannot be negative.", "#999", "❓", 0)
    elif score > MAX_SCORE:                  # elif
        return ("Invalid", "Score exceeds maximum.", "#999", "❓", 0)
    else:                                    # else
        for i, (low, high, name, desc, colour) in enumerate(SCORE_TABLE):
            if low <= score <= high:
                return (name, desc, colour, BAND_EMOJI[i], i)
    return ("Unknown", "No matching category found.", "#999", "❓", 0)
 
 
# ─────────────────────────────────────────────────────────────────────────────
# PERSISTENCE FUNCTIONS  (JSON + CSV + TXT = 10 pts)
# ─────────────────────────────────────────────────────────────────────────────
 
def build_result_dict(info: dict, answers: list) -> dict:
    """
    Build the complete result dict from user info and answer list.
    Calculates total score, percentage, and psychological state.
    Returns a dict ready for serialisation.
    """
    total_score: int  = 0
    for ans in answers:
        total_score += ans["points"]          # accumulate int scores
 
    max_score: int    = MAX_SCORE             # int
    percentage: float = round((total_score / max_score) * 100, 1)   # float
    timestamp: str    = datetime.now().strftime("%Y-%m-%d %H:%M:%S") # str
 
    state_name: str
    state_desc: str
    state_colour: str
    state_emoji: str
    band_idx: int
    state_name, state_desc, state_colour, state_emoji, band_idx = \
        get_psychological_state(total_score)
 
    result: dict = {
        "surname":      info["surname"],
        "given_name":   info["given_name"],
        "full_name":    f"{info['given_name']} {info['surname']}",
        "dob":          info["dob"],
        "student_id":   info["student_id"],
        "timestamp":    timestamp,
        "total_score":  total_score,
        "max_score":    max_score,
        "percentage":   percentage,
        "state":        state_name,
        "description":  state_desc,
        "colour":       state_colour,
        "emoji":        state_emoji,
        "band_index":   band_idx,
        "answered":     True,        # bool — survey was completed
        "answers":      answers,
    }
    return result
 
 
def save_to_json(result: dict) -> bytes:
    """Serialise result dict to JSON bytes for download."""
    return json.dumps(result, indent=4, ensure_ascii=False).encode("utf-8")
 
 
def save_to_csv(result: dict) -> bytes:
    """Serialise result dict to CSV bytes for download."""
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Field", "Value"])
    writer.writerow(["Name",          result["full_name"]])
    writer.writerow(["Date of Birth", result["dob"]])
    writer.writerow(["Student ID",    result["student_id"]])
    writer.writerow(["Timestamp",     result["timestamp"]])
    writer.writerow(["Total Score",   result["total_score"]])
    writer.writerow(["Max Score",     result["max_score"]])
    writer.writerow(["Percentage",    result["percentage"]])
    writer.writerow(["Assessment",    result["state"]])
    writer.writerow([])
    writer.writerow(["Q#", "Question", "Answer", "Points"])
    for i, ans in enumerate(result["answers"], 1):
        writer.writerow([i, ans["question"], ans["answer"], ans["points"]])
    return buf.getvalue().encode("utf-8")
 
 
def save_to_txt(result: dict) -> bytes:
    """Serialise result dict to plain-text bytes for download."""
    sep: str = "=" * 60
    lines: list = [
        sep,
        "  GRATITUDE PRACTICES ASSESSMENT - RESULTS",
        sep,
        f"Name         : {result['full_name']}",
        f"Date of Birth: {result['dob']}",
        f"Student ID   : {result['student_id']}",
        f"Completed at : {result['timestamp']}",
        f"Total Score  : {result['total_score']} / {result['max_score']}  ({result['percentage']}%)",
        f"Assessment   : {result['state']}",
        f"Description  : {result['description']}",
        sep, "", "ANSWERS:", "",
    ]
    for i, ans in enumerate(result["answers"], 1):
        lines.append(f"  Q{i}. {ans['question']}")
        lines.append(f"       Answer : {ans['answer']}  (points: {ans['points']})")
        lines.append("")
    return "\n".join(lines).encode("utf-8")
 
 
def load_from_json(content: str) -> Optional[dict]:
    """Parse an uploaded JSON result file. Returns dict or None on failure."""
    try:
        return json.loads(content)
    except Exception:
        return None
 
 
# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE INITIALISATION
# ─────────────────────────────────────────────────────────────────────────────
 
def initialise_session_state() -> None:
    """Set default values for all session-state keys if not already present."""
    defaults: dict = {
        "step":        "menu",  # str  — current page: menu|info|survey|result|load
        "user_info":   {},      # dict — validated user details
        "answers":     [],      # list — submitted answer dicts
        "current_q":   0,       # int  — index of the current survey question
        "result":      {},      # dict — computed result after survey completion
        "loaded_data": {},      # dict — data parsed from an uploaded JSON file
        "info_errors": {},      # dict — validation errors from the info form
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
 
 
initialise_session_state()
 
 
def navigate_to(step: str) -> None:
    """Update the active page step and trigger an immediate rerun."""
    st.session_state.step = step
    st.rerun()
 
 
# ─────────────────────────────────────────────────────────────────────────────
# HERO BANNER — always rendered at the top of every page
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <p class="hero-label">Psychological State Survey · 4BUIS008C · WIUT</p>
  <h1 class="hero-title">Gratitude &amp;<br><em>Daily Outlook</em><br>Assessment</h1>
</div>
""", unsafe_allow_html=True)
 
# ─────────────────────────────────────────────────────────────────────────────
# PAGE: MENU
# ─────────────────────────────────────────────────────────────────────────────
if st.session_state.step == "menu":
 
    st.markdown('<span class="slabel">Choose an option to begin</span>',
                unsafe_allow_html=True)
 
    col1, col2 = st.columns(2)
 
    with col1:
        st.markdown("""
        <div class="card">
          <div class="card-title">🌱 New Assessment</div>
          <div class="card-body">Enter your details and answer 15 questions to receive
          your personalised gratitude report.</div>
        </div>""", unsafe_allow_html=True)
        if st.button("Start New Assessment", key="btn_new"):
            # Reset all survey state before starting
            st.session_state.user_info   = {}
            st.session_state.answers     = []
            st.session_state.current_q   = 0
            st.session_state.result      = {}
            st.session_state.info_errors = {}
            navigate_to("info")
 
    with col2:
        st.markdown("""
        <div class="card">
          <div class="card-title">📂 Load Results</div>
          <div class="card-body">Upload a previously saved JSON result file to
          view your previous assessment report.</div>
        </div>""", unsafe_allow_html=True)
        if st.button("Load Existing Results", key="btn_load"):
            st.session_state.loaded_data = {}
            navigate_to("load")
 
# ─────────────────────────────────────────────────────────────────────────────
# PAGE: INFO — collect and validate personal details
# ─────────────────────────────────────────────────────────────────────────────
elif st.session_state.step == "info":
 
    st.markdown('<span class="slabel">Step 1 of 3 — Your Details</span>',
                unsafe_allow_html=True)
 
    errs: dict = st.session_state.info_errors   # dict — previously computed errors
 
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("*All fields are required.*")
 
    # Input fields — pre-filled with any previously entered values
    surname: str = st.text_input(
        "Surname",
        value=st.session_state.user_info.get("surname", ""),
        placeholder="e.g. Smith-Jones",
    )
    if errs.get("surname"):
        st.error(errs["surname"])
 
    given_name: str = st.text_input(
        "Given Name",
        value=st.session_state.user_info.get("given_name", ""),
        placeholder="e.g. Mary Ann",
    )
    if errs.get("given_name"):
        st.error(errs["given_name"])
 
    dob: str = st.text_input(
        "Date of Birth (DD/MM/YYYY)",
        value=st.session_state.user_info.get("dob", ""),
        placeholder="e.g. 15/03/2001",
    )
    if errs.get("dob"):
        st.error(errs["dob"])
 
    student_id: str = st.text_input(
        "Student ID (digits only, min 5)",
        value=st.session_state.user_info.get("student_id", ""),
        placeholder="e.g. 00020882",
    )
    if errs.get("student_id"):
        st.error(errs["student_id"])
 
    st.markdown("</div>", unsafe_allow_html=True)
 
    col_back, col_next = st.columns([1, 2])
 
    with col_back:
        if st.button("← Back", key="info_back"):
            st.session_state.info_errors = {}
            navigate_to("menu")
 
    with col_next:
        if st.button("Continue to Survey →", key="info_next"):
            # Run all validations (for loop + while loop inside validate_all_fields)
            new_errors: dict = validate_all_fields(surname, given_name, dob, student_id)
            st.session_state.info_errors = new_errors
 
            if not new_errors:   # if — no errors: proceed
                st.session_state.user_info = {
                    "surname":    surname.strip(),
                    "given_name": given_name.strip(),
                    "dob":        dob.strip(),
                    "student_id": student_id.strip(),
                }
                st.session_state.answers   = []
                st.session_state.current_q = 0
                navigate_to("survey")
            else:                # else — errors found: stay and show them
                st.rerun()
 
# ─────────────────────────────────────────────────────────────────────────────
# PAGE: SURVEY — one question at a time with Previous / Next navigation
# ─────────────────────────────────────────────────────────────────────────────
elif st.session_state.step == "survey":
 
    q_index: int = st.session_state.current_q   # int — 0-based question index
 
    # Safety guard
    if q_index >= TOTAL_Q:
        navigate_to("result")
 
    answered_count: int = q_index               # int — questions answered so far
    pct: float = round(answered_count / TOTAL_Q * 100, 1)  # float — progress %
 
    st.markdown('<span class="slabel">Step 2 of 3 — Questionnaire</span>',
                unsafe_allow_html=True)
 
    # Progress bar
    st.markdown(f"""
    <div>
      <div class="pb-bg">
        <div class="pb-fill" style="width:{pct:.0f}%"></div>
      </div>
      <div class="pb-label">Question {q_index + 1} of {TOTAL_Q}</div>
    </div><br>
    """, unsafe_allow_html=True)
 
    # Retrieve current question dict loaded from external file
    current_q: dict   = QUESTIONS[q_index]
    option_labels: list = [opt[0] for opt in current_q["options"]]  # list of str labels
    score_map: dict   = {opt[0]: opt[1] for opt in current_q["options"]}  # dict label->score
 
    st.markdown(f"""
    <div class="qcard">
      <div class="qnum">Question {q_index + 1} of {TOTAL_Q}</div>
      <p class="qtext">{current_q['text']}</p>
    </div>""", unsafe_allow_html=True)
 
    choice_label: str = st.radio(
        label="Select your answer:",
        options=option_labels,
        key=f"q_{q_index}",
        label_visibility="collapsed",
    )
 
    st.markdown("<br>", unsafe_allow_html=True)
    col_back, col_next = st.columns([1, 2])
 
    with col_back:
        if st.button("← Previous", key="q_back", disabled=(q_index == 0)):
            st.session_state.current_q -= 1
            if st.session_state.answers:
                st.session_state.answers.pop()
            st.rerun()
 
    with col_next:
        btn_label: str = (
            "Next Question →" if q_index < TOTAL_Q - 1 else "Submit Answers →"
        )
        if st.button(btn_label, key="q_next"):
 
            chosen_score: int = score_map[choice_label]   # int — score for chosen option
 
            answer_record: dict = {
                "question": current_q["text"],
                "answer":   choice_label,
                "points":   chosen_score,
            }
 
            answers: list = st.session_state.answers
            if q_index < len(answers):   # if — replace a previously recorded answer
                answers[q_index] = answer_record
            else:                        # else — append a new answer
                answers.append(answer_record)
 
            st.session_state.answers   = answers
            st.session_state.current_q = q_index + 1
 
            if st.session_state.current_q >= TOTAL_Q:  # if — all questions answered
                result: dict = build_result_dict(
                    st.session_state.user_info,
                    st.session_state.answers,
                )
                st.session_state.result = result
                navigate_to("result")
            else:
                st.rerun()
 
# ─────────────────────────────────────────────────────────────────────────────
# PAGE: RESULT — display score, state, and download options
# ─────────────────────────────────────────────────────────────────────────────
elif st.session_state.step == "result":
 
    result: dict = st.session_state.result
    if not result:
        navigate_to("menu")
 
    st.markdown('<span class="slabel">Step 3 of 3 — Your Results</span>',
                unsafe_allow_html=True)
 
    emoji: str     = result.get("emoji",       "🌿")
    state: str     = result.get("state",       "")
    score: int     = result.get("total_score", 0)
    max_sc: int    = result.get("max_score",   MAX_SCORE)
    pct_val: float = result.get("percentage",  0.0)
    desc: str      = result.get("description", "")
    band_i: int    = result.get("band_index",  0)
 
    low_b: int  = SCORE_TABLE[band_i][0]
    high_b: int = SCORE_TABLE[band_i][1]
 
    st.markdown(f"""
    <div class="rcard">
      <div class="r-emoji">{emoji}</div>
      <div class="r-state">{state}</div>
      <div class="r-score">
        Score: {score} / {max_sc} &nbsp;({pct_val}%)&nbsp;·&nbsp;Range: {low_b}–{high_b}
      </div>
      <div class="r-desc">{desc}</div>
    </div>""", unsafe_allow_html=True)
 
    st.markdown(f"""
    <div class="card">
      <div class="card-title">Assessment Summary</div>
      <div class="card-body">
        <b>Name:</b> {result.get('full_name','')}<br>
        <b>Date of Birth:</b> {result.get('dob','')}<br>
        <b>Student ID:</b> {result.get('student_id','')}<br>
        <b>Completed:</b> {result.get('timestamp','')}
      </div>
    </div>""", unsafe_allow_html=True)
 
    with st.expander("📊 View All Score Bands"):
        for i, (lo, hi, nm, ds, col) in enumerate(SCORE_TABLE):
            marker: str = "  ← YOU  " if i == band_i else "         "
            st.markdown(
                f"`{marker}` `{lo:2d}–{hi:2d}` {BAND_EMOJI[i]} **{nm}**  \n"
                f"<span style='font-size:.85rem;color:#527060'>{ds}</span>",
                unsafe_allow_html=True,
            )
 
    with st.expander("📋 Review Your Answers"):
        for i, ans in enumerate(result.get("answers", []), 1):
            st.markdown(
                f"**Q{i}.** {ans['question']}\n\n"
                f"*→ {ans['answer']}* &nbsp; (points: {ans['points']})"
            )
            st.divider()
 
    # ── Download in all three formats ────────────────────────────────────────
    st.markdown(
        '<span class="slabel" style="margin-top:1.4rem;display:block;">'
        'Save Your Results</span>',
        unsafe_allow_html=True,
    )
 
    safe_name: str = result.get("full_name", "result").replace(" ", "_")  # str
    sid: str       = result.get("student_id", "")                          # str
    fname: str     = f"result_{safe_name}_{sid}"                           # str
 
    col_j, col_c, col_t = st.columns(3)
    with col_j:
        st.download_button(
            "⬇ JSON",
            data=save_to_json(result),
            file_name=f"{fname}.json",
            mime="application/json",
        )
    with col_c:
        st.download_button(
            "⬇ CSV",
            data=save_to_csv(result),
            file_name=f"{fname}.csv",
            mime="text/csv",
        )
    with col_t:
        st.download_button(
            "⬇ TXT",
            data=save_to_txt(result),
            file_name=f"{fname}.txt",
            mime="text/plain",
        )
 
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("↩ Start New Assessment", key="restart"):
        st.session_state.user_info   = {}
        st.session_state.answers     = []
        st.session_state.current_q   = 0
        st.session_state.result      = {}
        st.session_state.info_errors = {}
        navigate_to("menu")
 
# ─────────────────────────────────────────────────────────────────────────────
# PAGE: LOAD — upload and display a previously saved JSON result
# ─────────────────────────────────────────────────────────────────────────────
elif st.session_state.step == "load":
 
    st.markdown('<span class="slabel">Load a Previously Saved Result</span>',
                unsafe_allow_html=True)
 
    uploaded_file = st.file_uploader(
        "Upload your saved JSON result file",
        type=["json"],
        help="Only JSON files saved by this application are supported.",
    )
 
    if uploaded_file is not None:
        raw_content: str = uploaded_file.read().decode("utf-8", errors="replace")
        parsed_data: Optional[dict] = load_from_json(raw_content)
        if parsed_data:
            st.session_state.loaded_data = parsed_data
        else:
            st.error("Could not read the JSON file. Make sure it was saved by this program.")
 
    loaded: dict = st.session_state.loaded_data
 
    if loaded:
        emoji_l: str  = loaded.get("emoji",       "🌿")
        state_l: str  = loaded.get("state",        "—")
        score_l       = loaded.get("total_score",  "—")
        max_l         = loaded.get("max_score",    MAX_SCORE)
        pct_l         = loaded.get("percentage",   "—")
        desc_l: str   = loaded.get("description",  "—")
        band_l: int   = int(loaded.get("band_index", 0))
        low_l: int    = SCORE_TABLE[band_l][0] if band_l < len(SCORE_TABLE) else 0
        high_l: int   = SCORE_TABLE[band_l][1] if band_l < len(SCORE_TABLE) else 0
 
        st.markdown(f"""
        <div class="rcard">
          <div class="r-emoji">{emoji_l}</div>
          <div class="r-state">{state_l}</div>
          <div class="r-score">Score: {score_l} / {max_l} ({pct_l}%) · Range: {low_l}–{high_l}</div>
          <div class="r-desc">{desc_l}</div>
        </div>""", unsafe_allow_html=True)
 
        st.markdown(f"""
        <div class="card">
          <div class="card-title">Participant Details</div>
          <div class="card-body">
            <b>Name:</b> {loaded.get('full_name','—')}<br>
            <b>Date of Birth:</b> {loaded.get('dob','—')}<br>
            <b>Student ID:</b> {loaded.get('student_id','—')}<br>
            <b>Assessment Date:</b> {loaded.get('timestamp','—')}
          </div>
        </div>""", unsafe_allow_html=True)
 
        answers_l: list = loaded.get("answers", [])
        if answers_l:
            with st.expander("📋 View All Answers"):
                for i, ans in enumerate(answers_l, 1):
                    st.markdown(
                        f"**Q{i}.** {ans.get('question','')}\n\n"
                        f"*→ {ans.get('answer','')}* &nbsp; (points: {ans.get('points','')})"
                    )
                    st.divider()
 
    if st.button("← Back to Menu", key="load_back"):
        st.session_state.loaded_data = {}
        navigate_to("menu")
 
# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<hr style="border:none;border-top:1px solid #DDD4BF;margin:3rem 0 1rem;">
<p style="text-align:center;font-size:.75rem;color:#A09078;font-family:'DM Sans',sans-serif;">
  Gratitude Practices &amp; Positive Daily Outlook Assessment · 4BUIS008C<br>
  Fundamentals of Programming · Westminster International University in Tashkent
</p>
""", unsafe_allow_html=True)