from flask import Flask, request, jsonify, send_file
import edge_tts
import asyncio
import os

app = Flask(__name__)

# 📌 Fonction asynchrone qui génère la voix
async def synthesize_text(text, lang="fr-FR", voice="fr-FR-DeniseNeural", filename="output.mp3"):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(filename)
    return filename

@app.route("/text_to_speech", methods=["POST"])
def text_to_speech():
    try:
        data = request.get_json()
        text = data.get("text")
        lang = data.get("lang", "fr-FR")
        voice = data.get("voice", "fr-FR-DeniseNeural")

        if not text:
            return jsonify({"error": "Texte requis"}), 400

        filename = "output.mp3"
        asyncio.run(synthesize_text(text, lang, voice, filename))

        return send_file(filename, mimetype="audio/mpeg")

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
