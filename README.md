# Password Security Evaluator

A robust, interactive Python command-line utility designed to evaluate the cryptographic strength of passwords on a dynamic **100-point scale**. Moving away from basic binary verification, this tool applies realistic security metrics, handles strict structural input validation, and delivers actionable improvement feedback based on password entropy.

---

## 🛠️ Security Criteria & Scoring Matrix

The underlying engine calculates password strength by balancing length metrics alongside character variety up to an absolute ceiling of **100 points**:

| Security Component | Maximum Value | Logic & Implementation Details |
| :--- | :---: | :--- |
| **Length Metric** | **40 Points** | Awards a baseline of 20 points at 8 characters, scaling linearly at `+2 points` per additional character. |
| **Special Characters** | **25 Points** | Prioritized heavily to account for high-entropy cracking resistance. |
| **Character Cases** | **20 Points** | Allocates up to `10 points` for uppercase letters and `10 points` for lowercase letters. |
| **Dynamic Numbers** | **15 Points** | Uses quantity scaling: `6 points` for the first digit and `+3 points` for each additional digit. |

### Performance Tier Mapping
* **$\le$ 45:** `[ WEAK ]` — Highly vulnerable to brute-force and dictionary attacks.
* **$\le$ 65:** `[ MEDIUM ]` — Fair protection, but lacks optimal complexity.
* **$\le$ 90:** `[ STRONG ]` — Good complexity; near industry recommendations.
* **91 - 100:** `[ EXCELLENT ]` — Industry-grade enterprise cryptographic complexity.

---

## 🔄 Program Workflow

1. **Initialization & Cleanup:** The tool detects the host Operating System (Windows `nt` vs. macOS/Linux `posix`) to seamlessly clear the console screen before every evaluation cycle.
2. **Length Enforcement:** Pre-checks user input to trap the flow in a validation loop until a password of at least **8 characters** is provided.
3. **Structural Analysis (The Loop):** * Scans the string block-by-block. 
   * **Rule Restriction:** If any whitespace character (` `, `\t`, `\n`) is encountered, the tool flags an structural error and explicitly rejects the password.
4. **Suggestions Output:** If the password fails to achieve a perfect 100 score, a dedicated suggestions engine reviews remaining boolean flags to provide specific, actionable tips (e.g., aiming for 12+ characters for modern safety thresholds).
5. **Session Control:** The application prompts the user to verify another credential. Typing `y` loops back seamlessly, while any other key terminates the console session securely.

---

## 🚀 How to Run

Ensure you have Python 3.x installed on your environment. 

1. Clone or download `password_analyzer.py` to a directory.
2. Open your terminal environment (PowerShell, Command Prompt, or Bash) and execute:
   ```bash
   python password_analyzer.py
