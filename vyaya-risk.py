import os
import sys
import time
from datetime import datetime

# ==========================================
# VYAYA-RISK: BALANCED INVESTMENT 20-COLOR
# ==========================================
C1, C2, C3, C4, C5   = '\033[38;5;220m', '\033[38;5;196m', '\033[38;5;46m', '\033[38;5;214m', '\033[38;5;208m'
C6, C7, C8, C9, C10  = '\033[38;5;244m', '\033[38;5;33m', '\033[38;5;93m', '\033[38;5;51m', '\033[38;5;232m'
C11, C12, C13, C14, C15 = '\033[38;5;118m', '\033[38;5;158m', '\033[38;5;18m', '\033[38;5;202m', '\033[38;5;242m'
C16, C17, C18, C19, C20 = '\033[38;5;234m', '\033[38;5;124m', '\033[38;5;28m', '\033[38;5;214m', '\033[38;5;233m'
RST, BLD = '\033[0m', '\033[1m'

# ==========================================
# LOGO: THE SCALES OF RISK (VYAYA)
# ==========================================
def vyaya_banner_anim():
    os.system('cls' if os.name == 'nt' else 'clear')
    logo = f"""
    {C1}             /\\
    {C1}            /  \\           {C1}V Y A Y A
    {C6}        [ {C2}R {C6}]--{C1}o{C6}--[ {C3}S {C6}]       {C5}R I S K
    {C1}          |______|         {C15}v9.0 [QUANT_ASSESSMENT]
    {C13}         /________\\
    """
    print(logo)
    print(f"{C1}{BLD}   VYAYA-RISK: SEMANTIC THREAT IMPACT & LIKELIHOOD CALCULATOR{RST}\n")
    
    # Calculation sequence animation
    steps = ["Identifying_Assets", "Mapping_Threats", "Calculating_ALE", "Prioritizing_Mitigation"]
    for s in steps:
        sys.stdout.write(f"\r{C15}[{C1}CALC{C15}] {C7}Analyzing Risk Vectors: {C9}{s:<20}{RST}")
        sys.stdout.flush()
        time.sleep(0.3)
    print(f"\n{C11}[+] Risk engine operational. Determining exposure for CUI environment.{RST}\n")

# ==========================================
# ARCHITECTURE: RISK CALCULATION ENGINE
# ==========================================
class VyayaEngine:
    """Calculates risk score based on Impact (1-5) and Likelihood (1-5)."""
    def __init__(self):
        self.threat_registry = [
            {"name": "Unauthorized_CUI_Access", "impact": 5, "likelihood": 2},
            {"name": "Phishing_Employee", "impact": 3, "likelihood": 5},
            {"name": "Power_Failure", "impact": 2, "likelihood": 1},
            {"name": "SQL_Injection", "impact": 5, "likelihood": 3}
        ]

    def assess_risks(self):
        ts = datetime.now().strftime("%H:%M:%S")
        print(f"{C13}[{ts}] {C4}RUNNING QUANTITATIVE ANALYSIS...{RST}\n")
        
        print(f"{C6}{'THREAT VECTOR':<25} | {'I':<2} | {'L':<2} | {'SCORE':<6} | {'PRIORITY'}{RST}")
        print(f"{C6}{'-'*65}{RST}")

        for t in self.threat_registry:
            time.sleep(0.6)
            # Risk Formula: $Risk = Impact \times Likelihood$
            score = t['impact'] * t['likelihood']
            
            if score >= 15:
                priority = f"{C2}{BLD}CRITICAL{RST}"
                p_color = C2
            elif score >= 10:
                priority = f"{C5}HIGH{RST}"
                p_color = C5
            else:
                priority = f"{C3}LOW/MODERATE{RST}"
                p_color = C3
                
            print(f"{C7}{t['name']:<25}{RST} | {t['impact']:<2} | {t['likelihood']:<2} | {p_color}{score:<6}{RST} | {priority}")

        self._render_mitigation_strategy()

    def _render_mitigation_strategy(self):
        print(f"\n{C16}┌─────────────────────────────────────────────────────┐")
        print(f"{C16}│ {C1}VYAYA RISK MITIGATION STRATEGY{' '*21} {C16}│")
        print(f"{C16}├─────────────────────────────────────────────────────┤")
        print(f"{C16}│ {C2}AVOID   : Eliminate threats with score > 20{' '*9} {C16}│")
        print(f"{C16}│ {C5}MITIGATE: Reduce likelihood via controls{' '*13} {C16}│")
        print(f"{C16}│ {C3}ACCEPT  : Monitor risks with score < 5{' '*14} {C16}│")
        print(f"{C16}└─────────────────────────────────────────────────────┘{RST}\n")

# ==========================================
# SIMULATION: RISK AUDIT
# ==========================================
if __name__ == "__main__":
    try:
        vyaya_banner_anim()
        risk_tool = VyayaEngine()
        risk_tool.assess_risks()
        print(f"{C11}[✔] Assessment complete. Prioritize 'Critical' threats in the next budget cycle.{RST}")
    except KeyboardInterrupt:
        print(f"\n{C2}[!] Calculation halted.{RST}")
