import streamlit as st

RULES = [
    {
        "name": "Top merit candidate",
        "priority": 100,
        "conditions": [
            ["cgpa", ">=", 3.7],
            ["co_curricular_score", ">=", 80],
            ["family_income", "<=", 8000],
            ["disciplinary_actions", "==", 0]
        ],
        "action": {
            "decision": "AWARD_FULL",
            "reason": "Excellent academic & co-curricular performance, with acceptable need"
        }
    },
    {
        "name": "Good candidate - partial scholarship",
        "priority": 80,
        "conditions": [
            ["cgpa", ">=", 3.3],
            ["co_curricular_score", ">=", 60],
            ["family_income", "<=", 12000],
            ["disciplinary_actions", "<=", 1]
        ],
        "action": {
            "decision": "AWARD_PARTIAL",
            "reason": "Good academic & involvement record with moderate need"
        }
    },
    {
        "name": "Need-based review",
        "priority": 70,
        "conditions": [
            ["cgpa", ">=", 2.5],
            ["family_income", "<=", 4000]
        ],
        "action": {
            "decision": "REVIEW",
            "reason": "High need but borderline academic score"
        }
    },
    {
        "name": "Low CGPA – not eligible",
        "priority": 95,
        "conditions": [
            ["cgpa", "<", 2.5]
        ],
        "action": {
            "decision": "REJECT",
            "reason": "CGPA below minimum scholarship requirement"
        }
    },
    {
        "name": "Serious disciplinary record",
        "priority": 90,
        "conditions": [
            ["disciplinary_actions", ">=", 2]
        ],
        "action": {
            "decision": "REJECT",
            "reason": "Too many disciplinary records"
        }
    }
]

def check_condition(value, operator, threshold):
    if operator == ">=":
        return value >= threshold
    if operator == "<=":
        return value <= threshold
    if operator == ">":
        return value > threshold
    if operator == "<":
        return value < threshold
    if operator == "==":
        return value == threshold
    return False


def evaluate_applicant(applicant, rules=RULES):
    valid_rules = []

    for rule in rules:
        passed = True
        for field, op, threshold in rule["conditions"]:
            if not check_condition(applicant[field], op, threshold):
                passed = False
                break
        if passed:
            valid_rules.append(rule)

    if not valid_rules:
        return {"decision": "NO_MATCH", "reason": "No rules satisfied"}

    # choose rule with highest priority
    selected = sorted(valid_rules, key=lambda r: r["priority"], reverse=True)[0]
    return selected["action"]


st.title("🎓 Scholarship Rule-Based Decision Support System")

st.write("Fill in the applicant details below:")

cgpa = st.number_input("Cumulative GPA (CGPA)", min_value=0.0, max_value=4.0, step=0.01)
income = st.number_input("Monthly Family Income (RM)", min_value=0)
co_score = st.number_input("Co-curricular Score (0–100)", min_value=0, max_value=100)
community = st.number_input("Community Service Hours", min_value=0)
semester = st.number_input("Current Semester", min_value=1, max_value=12)
disciplinary = st.number_input("Number of Disciplinary Actions", min_value=0)

applicant = {
    "cgpa": cgpa,
    "family_income": income,
    "co_curricular_score": co_score,
    "community_service": community,
    "semester": semester,
    "disciplinary_actions": disciplinary
}

if st.button("Evaluate Scholarship Eligibility"):
    result = evaluate_applicant(applicant)
    st.subheader("📌 Decision Result")
    st.write("**Decision:**", result["decision"])
    st.write("**Reason:**", result["reason"])

