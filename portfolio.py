# Portfolio Website Generator - generates HTML file
def generate_portfolio():
    name = input("Enter your name: ")
    about = input("Write something about yourself: ")
    skills = input("List your skills (comma-separated): ")
    email = input("Enter your email: ")

    html_content = f"""
    <html>
        <head>
            <title>{name}'s Portfolio</title>
            <style>
                body {{ font-family: Arial; padding: 20px; background-color: #f4f4f4; }}
                .card {{ background: white; padding: 20px; border-radius: 10px; box-shadow: 2px 2px 10px #aaa; }}
            </style>
        </head>
        <body>
            <div class="card">
                <h1>{name}</h1>
                <p><strong>About:</strong> {about}</p>
                <p><strong>Skills:</strong> {skills}</p>
                <p><strong>Contact:</strong> <a href="mailto:{email}">{email}</a></p>
            </div>
        </body>
    </html>
    """

    with open("portfolio.html", "w") as f:
        f.write(html_content)

    print("Portfolio website generated as 'portfolio.html'!")

generate_portfolio()
