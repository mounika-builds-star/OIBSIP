from flask import Flask, request, render_template_string
import string
import secrets

app = Flask(__name__)


HTML = """
<head>
<!DOCTYPE html>
<html>
    <title>SecurePass - Password Generator</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <style>
        * 
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea, #764ba2);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            background: white;
            width: 100%;
            max-width: 450px;
            padding: 30px;
            border-radius: 18px;
            box-shadow: 0 10px 35px rgba(0,0,0,0.2);
        }

        h1 {
            text-align: center;
            color: #6c45c5;
            margin-bottom: 8px;
        }

        .subtitle {
            text-align: center;
            color: #777;
            margin-bottom: 25px;
        }

        label {
            display: block;
            font-weight: bold;
            margin-top: 18px;
            color: #333;
        }

        input[type="range"] {
            width: 100%;
            margin-top: 12px;
        }

        .length-value {
            text-align: center;
            color: #6c45c5;
            font-weight: bold;
        }

        .options {
            margin-top: 12px;
        }

        .options label {
            font-weight: normal;
            margin-top: 12px;
        }

        input[type="checkbox"] {
            accent-color: #6c45c5;
            margin-right: 8px;
        }

        button {
            width: 100%;
            padding: 13px;
            border: none;
            border-radius: 9px;
            background: #6c45c5;
            color: white;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            margin-top: 20px;
        }

        button:hover {
            background: #5432a3;
        }

        .result {
            margin-top: 22px;
            padding: 15px;
            background: #f2efff;
            border-radius: 10px;
            overflow-wrap: anywhere;
        }

        .password {
            font-weight: bold;
            color: #392078;
            text-align: center;
            margin: 10px 0;
            font-size: 17px;
        }

        .copy-button {
            background: #333;
            margin-top: 8px;
        }

        .strength {
            text-align: center;
            font-weight: bold;
            margin-top: 12px;
        }

        .error {
            color: #c62828;
            text-align: center;
            margin-top: 15px;
        }

        .footer {
            text-align: center;
            color: #888;
            font-size: 12px;
            margin-top: 25px;
        }
    </style>
</head>

<body>
<div class="container">

    <h1>SecurePass</h1>
    <p class="subtitle">Create strong and secure passwords instantly</p>

    <form method="POST">

        <label>Password Length</label>
        <div class="length-value">
            <span id="lengthValue">{{ length }}</span> Characters
        </div>

        <input type="range" name="length"
               min="8" max="64" value="{{ length }}"
               oninput="document.getElementById('lengthValue').innerText=this.value">

        <label>Select Password Characters</label>

        <div class="options">
            <label>
                <input type="checkbox" name="uppercase"
                {% if uppercase %}checked{% endif %}>
                Uppercase Letters (A-Z)
            </label>

            <label>
                <input type="checkbox" name="lowercase"
                {% if lowercase %}checked{% endif %}>
                Lowercase Letters (a-z)
            </label>

            <label>
                <input type="checkbox" name="numbers"
                {% if numbers %}checked{% endif %}>
                Numbers (0-9)
            </label>

            <label>
                <input type="checkbox" name="symbols"
                {% if symbols %}checked{% endif %}>
                Special Symbols (!@#$)
            </label>
        </div>

        <button type="submit">Generate Password</button>
    </form>

    {% if password %}
    <div class="result">
        <p><b>Your Generated Password</b></p>

        <div class="password" id="password">{{ password }}</div>

        <button class="copy-button" type="button"
                onclick="copyPassword()">Copy Password</button>

        <div class="strength">
            Password Strength: {{ strength }}
        </div>
    </div>
    {% endif %}

    {% if error %}
        <p class="error">{{ error }}</p>
    {% endif %}

    <div class="footer">
        Python Internship Project | Developed by Mounika
    </div>

</div>

<script>
function copyPassword() {
    const password = document.getElementById("password").innerText;

    if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(password)
            .then(() => alert("Password copied successfully!"))
            .catch(() => alert("Please copy the password manually."));
    } else {
        const area = document.createElement("textarea");
        area.value = password;
        document.body.appendChild(area);
        area.select();

        try {
            document.execCommand("copy");
            alert("Password copied successfully!");
        } catch (error) {
            alert("Please copy the password manually.");
        }

        area.remove();
    }
}
</script>

</body>
</html>
"""


def generate_password(length, use_upper, use_lower,
                      use_numbers, use_symbols):

    groups = []

    if use_upper:
        groups.append(string.ascii_uppercase)

    if use_lower:
        groups.append(string.ascii_lowercase)

    if use_numbers:
        groups.append(string.digits)

    if use_symbols:
        groups.append("!@#$%^&*()-_=+[]{}?")

    if not groups:
        return None

    if length < len(groups):
        return None

    password_chars = [
        secrets.choice(group) for group in groups
    ]

    all_characters = "".join(groups)

    while len(password_chars) < length:
        password_chars.append(
            secrets.choice(all_characters)
        )

    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)


def check_strength(password):
    score = 0

    if len(password) >= 12:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in "!@#$%^&*()-_=+[]{}?" for c in password):
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    return "Strong"


@app.route("/", methods=["GET", "POST"])
def home():

    password = None
    strength = None
    error = None

    length = 12
    uppercase = True
    lowercase = True
    numbers = True
    symbols = True

    if request.method == "POST":

        try:
            length = int(request.form.get("length", 12))
            if not 8 <= length <= 64:
                raise ValueError
        except (ValueError, TypeError):
            length = 12
            error = "Please choose a length between 8 and 64."

        uppercase = "uppercase" in request.form
        lowercase = "lowercase" in request.form
        numbers = "numbers" in request.form
        symbols = "symbols" in request.form

        if not error:
            password = generate_password(
                length, uppercase, lowercase,
                numbers, symbols
            )

            if password is None:
                error = "Select at least one character type."

            else:
                strength = check_strength(password)

    return render_template_string(
        HTML,
        password=password,
        strength=strength,
        length=length,
        uppercase=uppercase,
        lowercase=lowercase,
        numbers=numbers,
        symbols=symbols,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
