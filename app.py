from flask import Flask, request, render_template_string, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "super-secret-key-change-this"

VALID_USERNAME = "admin"
VALID_PASSWORD = "1234"

LOGIN_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Modern Lamp Login</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }

        body {
            min-height: 100vh;
            background: linear-gradient(135deg, #0f172a, #111827, #1e293b);
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            overflow: hidden;
        }

        .container {
            width: 95%;
            max-width: 1100px;
            height: 650px;
            display: grid;
            grid-template-columns: 1fr 1fr;
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 28px;
            backdrop-filter: blur(10px);
            overflow: hidden;
            box-shadow: 0 20px 60px rgba(0,0,0,0.45);
        }

        .lamp-section {
            position: relative;
            background: radial-gradient(circle at center, rgba(255,255,255,0.03), transparent 60%);
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .lamp-wrapper {
            position: relative;
            width: 100%;
            height: 100%;
        }

        .glow {
            position: absolute;
            top: 140px;
            left: 50%;
            transform: translateX(-50%);
            width: 280px;
            height: 280px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(245, 158, 11, 0.35), rgba(245, 158, 11, 0.08), transparent 70%);
            opacity: 0;
            transition: opacity 0.3s ease, transform 0.3s ease;
            filter: blur(8px);
        }

        .light-beam {
            position: absolute;
            top: 150px;
            left: 50%;
            transform: translateX(-50%);
            width: 240px;
            height: 320px;
            background: linear-gradient(to bottom, rgba(245, 158, 11, 0.35), rgba(245, 158, 11, 0.02));
            clip-path: polygon(45% 0%, 55% 0%, 100% 100%, 0% 100%);
            opacity: 0;
            transition: opacity 0.3s ease;
            filter: blur(2px);
        }

        .lamp-wire {
            position: absolute;
            top: 0;
            left: 50%;
            width: 3px;
            height: 90px;
            background: #64748b;
            transform: translateX(-50%);
        }

        .lamp-shade {
            position: absolute;
            top: 85px;
            left: 50%;
            transform: translateX(-50%);
            width: 120px;
            height: 70px;
            background: linear-gradient(to bottom, #475569, #334155);
            clip-path: polygon(10% 0%, 90% 0%, 75% 100%, 25% 100%);
            border-radius: 6px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.35);
        }

        .bulb {
            position: absolute;
            top: 142px;
            left: 50%;
            transform: translateX(-50%);
            width: 26px;
            height: 26px;
            border-radius: 50%;
            background: #64748b;
            transition: background 0.3s ease, box-shadow 0.3s ease;
        }

        .lamp-cord {
            position: absolute;
            top: 95px;
            left: calc(50% + 85px);
            width: 2px;
            height: 150px;
            background: #e5e7eb;
            transform-origin: top center;
        }

        .cord-knob {
            position: absolute;
            bottom: -12px;
            left: 50%;
            transform: translateX(-50%);
            width: 22px;
            height: 22px;
            border-radius: 50%;
            background: #f59e0b;
            box-shadow: 0 0 20px rgba(245, 158, 11, 0.35);
            cursor: grab;
        }

        .hint {
            position: absolute;
            bottom: 90px;
            width: 100%;
            text-align: center;
            color: #94a3b8;
        }

        .hint h2 {
            font-size: 28px;
            margin-bottom: 8px;
            color: #f8fafc;
        }

        .hint p {
            font-size: 15px;
            color: #94a3b8;
        }

        .login-section {
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 40px;
        }

        .login-card {
            width: 100%;
            max-width: 380px;
            background: rgba(17, 24, 39, 0.95);
            border: 1px solid rgba(255,255,255,0.06);
            border-radius: 24px;
            padding: 40px 32px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.35);
        }

        .login-card h1 {
            font-size: 32px;
            margin-bottom: 8px;
            color: #f8fafc;
        }

        .login-card .subtext {
            color: #94a3b8;
            margin-bottom: 28px;
            line-height: 1.5;
            font-size: 14px;
        }

        .field {
            margin-bottom: 18px;
        }

        .field label {
            display: block;
            margin-bottom: 8px;
            font-size: 14px;
            font-weight: bold;
            color: #e5e7eb;
        }

        .field input {
            width: 100%;
            padding: 14px 16px;
            border: none;
            outline: none;
            border-radius: 14px;
            background: #1e293b;
            color: white;
            font-size: 15px;
        }

        .field input:focus {
            box-shadow: 0 0 0 2px rgba(245, 158, 11, 0.35);
        }

        .tip {
            margin-top: 8px;
            color: #f59e0b;
            font-size: 14px;
            text-align: center;
        }

        .status {
            min-height: 26px;
            margin-top: 16px;
            text-align: center;
            font-size: 14px;
            font-weight: bold;
        }

        .error {
            color: #ef4444;
        }

        .success {
            color: #22c55e;
        }

        .form-submit-hidden {
            display: none;
        }

        .lamp-on .glow,
        .lamp-on .light-beam {
            opacity: 1;
        }

        .lamp-on .glow {
            transform: translateX(-50%) scale(1.08);
        }

        .lamp-on .bulb {
            background: #f59e0b;
            box-shadow: 0 0 25px rgba(245, 158, 11, 0.65);
        }

        @media (max-width: 900px) {
            .container {
                grid-template-columns: 1fr;
                height: auto;
                min-height: 100vh;
                border-radius: 0;
                width: 100%;
            }

            .lamp-section {
                min-height: 320px;
            }

            .login-section {
                padding: 20px;
            }

            .hint {
                bottom: 30px;
            }
        }
    </style>
</head>
<body>
    <div class="container" id="mainContainer">
        <div class="lamp-section" id="lampSection">
            <div class="lamp-wrapper">
                <div class="glow"></div>
                <div class="light-beam"></div>
                <div class="lamp-wire"></div>
                <div class="lamp-shade"></div>
                <div class="bulb"></div>

                <div class="lamp-cord" id="lampCord">
                    <div class="cord-knob" id="cordKnob"></div>
                </div>

                <div class="hint">
                    <h2>Pull the lamp cord</h2>
                    <p>A unique way to log in</p>
                </div>
            </div>
        </div>

        <div class="login-section">
            <div class="login-card">
                <h1>Welcome Back</h1>
                <p class="subtext">
                    Enter your username and password, then pull the lamp cord to sign in.
                </p>

                <form id="loginForm" method="POST" action="/login">
                    <div class="field">
                        <label for="username">Username</label>
                        <input
                            type="text"
                            id="username"
                            name="username"
                            placeholder="Enter username"
                            required
                        >
                    </div>

                    <div class="field">
                        <label for="password">Password</label>
                        <input
                            type="password"
                            id="password"
                            name="password"
                            placeholder="Enter password"
                            required
                        >
                    </div>

                    <button type="submit" class="form-submit-hidden">Login</button>
                </form>

                <div class="tip">Tip: Pull the cord instead of clicking a button</div>
                <div class="status {{ status_class }}">{{ message }}</div>
            </div>
        </div>
    </div>

    <script>
        const cord = document.getElementById("lampCord");
        const knob = document.getElementById("cordKnob");
        const container = document.getElementById("mainContainer");
        const form = document.getElementById("loginForm");

        let isDragging = false;
        let startY = 0;
        let currentPull = 0;
        const maxPull = 120;
        const loginThreshold = 80;

        knob.addEventListener("mousedown", (e) => {
            isDragging = true;
            startY = e.clientY;
            knob.style.cursor = "grabbing";
            document.body.style.userSelect = "none";
        });

        document.addEventListener("mousemove", (e) => {
            if (!isDragging) return;

            let deltaY = e.clientY - startY;
            if (deltaY < 0) deltaY = 0;
            if (deltaY > maxPull) deltaY = maxPull;

            currentPull = deltaY;
            cord.style.transform = `translateY(${deltaY}px)`;
            container.classList.add("lamp-on");
        });

        document.addEventListener("mouseup", () => {
            if (!isDragging) return;

            isDragging = false;
            knob.style.cursor = "grab";
            document.body.style.userSelect = "auto";

            if (currentPull >= loginThreshold) {
                form.submit();
            } else {
                cord.style.transition = "transform 0.3s ease";
                cord.style.transform = "translateY(0px)";
                currentPull = 0;
                container.classList.remove("lamp-on");

                setTimeout(() => {
                    cord.style.transition = "";
                }, 300);
            }
        });

        // Touch support
        knob.addEventListener("touchstart", (e) => {
            isDragging = true;
            startY = e.touches[0].clientY;
        });

        document.addEventListener("touchmove", (e) => {
            if (!isDragging) return;

            let deltaY = e.touches[0].clientY - startY;
            if (deltaY < 0) deltaY = 0;
            if (deltaY > maxPull) deltaY = maxPull;

            currentPull = deltaY;
            cord.style.transform = `translateY(${deltaY}px)`;
            container.classList.add("lamp-on");
        });

        document.addEventListener("touchend", () => {
            if (!isDragging) return;

            isDragging = false;

            if (currentPull >= loginThreshold) {
                form.submit();
            } else {
                cord.style.transition = "transform 0.3s ease";
                cord.style.transform = "translateY(0px)";
                currentPull = 0;
                container.classList.remove("lamp-on");

                setTimeout(() => {
                    cord.style.transition = "";
                }, 300);
            }
        });
    </script>
</body>
</html>
"""

DASHBOARD_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard</title>
    <style>
        body {
            margin: 0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, #0f172a, #111827, #1e293b);
            font-family: Arial, sans-serif;
            color: white;
        }

        .card {
            background: rgba(17, 24, 39, 0.95);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 24px;
            padding: 50px;
            text-align: center;
            width: 90%;
            max-width: 500px;
            box-shadow: 0 20px 50px rgba(0,0,0,0.4);
        }

        h1 {
            font-size: 36px;
            margin-bottom: 12px;
        }

        p {
            color: #94a3b8;
            margin-bottom: 30px;
            font-size: 16px;
        }

        .lamp {
            font-size: 52px;
            margin-bottom: 20px;
        }

        a {
            display: inline-block;
            padding: 12px 22px;
            border-radius: 12px;
            text-decoration: none;
            font-weight: bold;
            background: #f59e0b;
            color: black;
        }
    </style>
</head>
<body>
    <div class="card">
        <div class="lamp">💡</div>
        <h1>Logged In Successfully</h1>
        <p>The lamp let you in. This is your dashboard screen.</p>
        <a href="/logout">Logout</a>
    </div>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():
    message = request.args.get("message", "")
    status_class = request.args.get("status", "")
    return render_template_string(LOGIN_PAGE, message=message, status_class=status_class)


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()

    if username == VALID_USERNAME and password == VALID_PASSWORD:
        session["user"] = username
        return redirect(url_for("dashboard"))

    return redirect(url_for("home", message="Invalid username or password", status="error"))


@app.route("/dashboard", methods=["GET"])
def dashboard():
    if "user" not in session:
        return redirect(url_for("home"))
    return render_template_string(DASHBOARD_PAGE)


@app.route("/logout", methods=["GET"])
def logout():
    session.pop("user", None)
    return redirect(url_for("home", message="Logged out successfully", status="success"))


if __name__ == "__main__":
    app.run(debug=True)