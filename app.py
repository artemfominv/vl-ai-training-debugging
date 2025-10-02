from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
app.config['SECRET_KEY'] = 'my-super-secret-password-do-not-use-in-prod'  # BAD PRACTICE

# In-memory bug list (dummy data)
bugs = [
    {'id': 1, 'title': 'Login page crashes', 'severity': 'High'},
    {'id': 2, 'title': 'CSS not loading', 'severity': 'Low'},
]

@app.route("/")
def index():
    return render_template("index.html", bugs=bugs)

@app.route("/calculate_severity", methods=["GET", "POST"])
def calculate_severity():
    if request.method == "POST":
        impact = int(request.form["impact"])         # convert to int
        urgency = request.form["urgency"]            # string, e.g. "high"
        urgency_map = {"low": 1, "medium": 2, "high": 3}  # use integers
        urgency_multiplier = urgency_map.get(urgency, 1)   # integer, e.g. 3
        score = impact * urgency_multiplier          # now both are integers
        return render_template("severity_result.html", score=score)
    return render_template("calculate_severity.html")

def format_username(email):
    """Takes jane.doe@example.com -> Doe, Jane
    
    Args:
        email: Email address in firstname.lastname@domain.com format
        
    Returns:
        str: Formatted name as "Lastname, Firstname"
        
    Raises:
        ValueError: If email is None, empty, or doesn't contain proper format
    """
    # Check for None input
    if email is None:
        raise ValueError("Email cannot be None")
    
    # Check for empty string
    if not email or email.strip() == "":
        raise ValueError("Email cannot be empty")
    
    # Check if email contains @ symbol
    if "@" not in email:
        raise ValueError("Email must contain @ symbol")
    
    # Split on @ and get name part
    parts = email.split("@")
    if len(parts) != 2 or not parts[0]:
        raise ValueError("Invalid email format")
    
    name_part = parts[0]
    
    # Check if name part contains a period
    if "." not in name_part:
        raise ValueError("Email name part must contain a period (firstname.lastname)")
    
    # Split name part on period
    name_components = name_part.split(".")
    if len(name_components) != 2:
        raise ValueError("Email name part must have exactly one period (firstname.lastname)")
    
    first, last = name_components
    
    # Check that both parts are not empty
    if not first or not last:
        raise ValueError("Both first and last name parts must be non-empty")
    
    return f"{last.capitalize()}, {first.capitalize()}"

def calculate_bug_priority(severity, assigned_team_size):
    """Calculate bug priority based on severity and team size.
    Higher severity and smaller team = higher priority"""
    priority_matrix = {
        "low": 1,
        "medium": 2, 
        "high": 3,
        "critical": 4
    }
    base_priority = priority_matrix.get(severity.lower(), 1)
    # Division by zero potential here!
    adjusted_priority = base_priority * (10 / assigned_team_size)
    return round(adjusted_priority, 2)

if __name__ == "__main__":
    app.run(debug=True)
