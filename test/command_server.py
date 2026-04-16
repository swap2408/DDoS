from flask import Flask

app = Flask(__name__)

command = "IDLE"

@app.route("/command")
def get_command():
    return command

@app.route("/PING")
def set_ping():
    global command
    command = "PING"
    return "Command set to PING"

@app.route("/getdata")
def get_data():
    return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Simple Page</title>
    <style>
        body {
            font-family: sans-serif;
            line-height: 1.6;
            max-width: 600px;
            margin: 40px auto;
            padding: 0 20px;
            color: #333;
        }
        header {
            border-bottom: 2px solid #eee;
            margin-bottom: 20px;
        }
        h1 {
            color: #2c3e50;
        }
        .container {
            background: #f9f9f9;
            padding: 20px;
            border-radius: 8px;
        }
        button {
            background-color: #a322d9;
            color: white;
            border: none;
            padding: 10px 15px;
            border-radius: 4px;
            cursor: pointer;
        }
        button:hover {
            background-color: #2980b9;
        }
    </style>
</head>
<body>

    <header>
        <h1>Welcome to My Website</h1>
    </header>

    <div class="container">
        <p>This is a simple HTML page created for demonstration purposes.</p>
        
        <h3>Things I like:</h3>
        <ul>
            <li>Coding simple projects</li>
            <li>Learning new things</li>
            <li>Clean design</li>
        </ul>

        <button onclick="alert('Hello! Thanks for clicking.')">Click Me!</button>
    </div>

    <footer>
        <p style="font-size: 0.8em; margin-top: 20px;">&copy; 2026 My Simple Page</p>
    </footer>

</body>
</html>"""

app.run(port=5000)