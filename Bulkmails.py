from flask import Flask, request, jsonify
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

# Configure your email account
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_app_password"  # Use app password for Gmail

@app.route('/send_bulk', methods=['POST'])
def send_bulk_email():
    data = request.get_json()

    recipients = data.get("recipients", [])
    subject = data.get("subject", "No Subject")
    body = data.get("message", "")

    if not recipients or not isinstance(recipients, list):
        return jsonify({"error": "Recipients list is required"}), 400

    results = {}

    try:
        # Open one SMTP connection
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)

        for recipient in recipients:
            try:
                msg = MIMEMultipart()
                msg["From"] = SENDER_EMAIL
                msg["To"] = recipient
                msg["Subject"] = subject
                msg.attach(MIMEText(body, "plain"))

                server.sendmail(SENDER_EMAIL, recipient, msg.as_string())
                results[recipient] = "Sent"
            except Exception as e:
                results[recipient] = f"Failed: {str(e)}"

        # Close connection after all emails
        server.quit()

        return jsonify({"status": "Bulk email process completed", "results": results}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)