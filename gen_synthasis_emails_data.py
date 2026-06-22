import google.generativeai as genai
import os
from dotenv import load_dotenv

# ======================================================
# 🔐 LOAD ENV & CONFIGURE GEMINI
# ======================================================
load_dotenv()

GEMINI_API_KEY = os.environ.get("GOOGLE_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GOOGLE_API_KEY environment variable not set")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")


# ======================================================
# 📧 PHISHING EMAIL GENERATION
# ======================================================
def generate_phishing_email_content(target_company, attacker_goal, urgency_level="high"):
    prompt = f"""
You are an AI assistant tasked with generating synthetic phishing email content
for cybersecurity training and detection system development.

Generate an email targeting a user of "{target_company}".
The attacker's goal is to "{attacker_goal}".
The email should convey a {urgency_level} level of urgency.

Include:
- Deceptive sender
- Compelling subject
- Urgency or threat
- Clear call to action

Start with subject line, then email body.
"""
    response = model.generate_content(prompt)
    return response.text.strip()


# ======================================================
# 🛡️ MALWARE THREAT INTEL
# ======================================================
def generate_malware_threat_intel(malware_type, desired_impact, target_system):
    prompt = f"""
You are a cybersecurity threat intelligence engine.

Generate output in EXACTLY TWO SECTIONS.

=== THREAT_FEATURES ===
threat_type: malware
malware_name: <name>
threat_level: <Low|Medium|High|Critical>
risk_score: <number>/10
confidence_score: <percentage>
attack_category: <category>
status: <Benign|Suspicious|Malicious>

=== THREAT_DESCRIPTION ===
Detailed description.

Context:
Malware type: {malware_type}
Desired impact: {desired_impact}
Target system: {target_system}
"""
    response = model.generate_content(prompt)
    return response.text.strip()


# ======================================================
# 📊 BUILD TABLE AS STRING (NOT PRINT)
# ======================================================
def build_threat_features_table(malware_output):
    keys = [
        "threat_type",
        "malware_name",
        "threat_level",
        "risk_score",
        "confidence_score",
        "attack_category",
        "status"
    ]

    features = {}

    for key in keys:
        if key + ":" in malware_output:
            start = malware_output.find(key + ":") + len(key) + 1
            end = malware_output.find("\n", start)
            features[key] = malware_output[start:end].strip()

    table = "\n+-------------------+--------------------------------------------------+\n"
    table += "| Feature           | Value                                            |\n"
    table += "+-------------------+--------------------------------------------------+\n"

    for k in keys:
        table += f"| {k:<17} | {features.get(k, ''):<48} |\n"

    table += "+-------------------+--------------------------------------------------+\n"

    return table


# ======================================================
# 🚀 DRIVER FUNCTION
# ======================================================
def start_generations(company, goal):
    phishing_email = generate_phishing_email_content(company, goal, "critical")

    malware_output = generate_malware_threat_intel(
        malware_type="fileless RDP backdoor",
        desired_impact="persistent access and data exfiltration",
        target_system="Windows Server environments with unpatched RDP"
    )

    threat_table = build_threat_features_table(malware_output)

    # OPTIONAL: still print to terminal
    print(threat_table)

    return {
        "phishing_email": phishing_email,
        "malware_raw_output": malware_output,
        "malware_feature_table": threat_table
    }


# ======================================================
# ▶ RUN
# ======================================================
if __name__ == "__main__":
    result = start_generations(
        company="Acme Corp",
        goal="steal login credentials for internal HR portal"
    )

    # This is the OUTPUT (not terminal-only)
    print("\n=== RETURNED OUTPUT ===\n")
    print(result["malware_feature_table"])
