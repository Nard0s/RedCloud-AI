import base64
import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from groq import Groq
from gtts import gTTS 

from dbu_data import RC_INFO

app = Flask(__name__)
CORS(app)

# USE A VALID GROQ API KEY
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY is not set. Please set it in your environment.")
client = Groq(api_key=groq_api_key)


def chunk_text(text, max_chars=1400, overlap=120):
    lines = text.splitlines()
    chunks = []
    current = []

    def flush():
        if current:
            chunks.append("\n".join(current).strip())

    for line in lines:
        is_header = line.startswith("## ") or line.startswith("### ")
        if is_header and current:
            flush()
            current = []

        current.append(line)

        if sum(len(l) for l in current) > max_chars:
            flush()
            current = current[-3:]

    flush()

    final_chunks = []
    for c in chunks:
        if len(c) <= max_chars:
            final_chunks.append(c)
        else:
            for i in range(0, len(c), max_chars - overlap):
                final_chunks.append(c[i:i + max_chars])

    return [c for c in final_chunks if c]


RAG_CHUNKS = chunk_text(RC_INFO)
RAG_VECTORIZER = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), lowercase=True)
RAG_MATRIX = RAG_VECTORIZER.fit_transform(RAG_CHUNKS)


def retrieve_context(query, top_k=4):
    if not query:
        return [], 0.0

    query_vec = RAG_VECTORIZER.transform([query])
    scores = cosine_similarity(query_vec, RAG_MATRIX).flatten()

    if scores.size == 0:
        return [], 0.0

    top_idx = scores.argsort()[::-1][:top_k]
    return [RAG_CHUNKS[i] for i in top_idx], float(scores[top_idx[0]])

@app.route('/chat', methods=['POST'])
def chat():
    try:
        # Global Error Trap
        print("Received chat request...") 

        message = request.form.get("message", "Analyze this")
        message_lower = (message or "").lower()
        image_file = request.files.get("file")
        is_reasoning = request.form.get("reasoning") == 'true'
        history_str = request.form.get("history", "[]")
        profile_str = request.form.get("profile", "{}")
        
        import json
        try:
            history = json.loads(history_str)
        except:
            history = []
            
        try:
            print(f"DEBUG: Received Profile String: {profile_str}") # Debug log
            profile = json.loads(profile_str)
            service_interest = profile.get("serviceInterest", "General")
            name = profile.get("firstName", "User")

            greetings = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]
            if not image_file and (message_lower.strip() in greetings or not message_lower.strip()):
                return jsonify({
                    "reply": "Hi, I’m your RedCloud AI assistant. I can help with Red Cloud services. What would you like to know?"
                })

            retrieved_chunks, top_score = retrieve_context(message)

            if not image_file and top_score < 0.03 and not any(g in message_lower for g in greetings):
                return jsonify({
                    "reply": "Hi, I’m your RedCloud AI assistant. I can help with Red Cloud services. What would you like to know?"
                })

            retrieved_context = "\n\n".join(retrieved_chunks) if retrieved_chunks else ""

            # Context Instruction
            system_instruction = {
                "role": "system", 
                "content": f"""You are RedCloud Assistant, an expert virtual assistant for Red Cloud ICT Solutions PLC.

                USER CONTEXT:
                - Name: {name}
                - Service Interest: {service_interest}

                COMPANY CONTEXT (Red Cloud ICT Solutions PLC):
                {RC_INFO}

                RETRIEVED CONTEXT (Most Relevant):
                {retrieved_context}

                INSTRUCTIONS:
                - Prioritize guidance related to the user's selected service interest ({service_interest}).
                - Provide clear, actionable, and professional responses.
                - If asked about Red Cloud generally, use the company context above.
                - If the question is outside the provided context, say you don't have a verified source.
                """
            }
        except Exception as e:
            print(f"Profile Parse Error: {e}")
            system_instruction = {"role": "system", "content": "You are a helpful RedCloud AI assistant."}

        if image_file:
            # Model ID: User requested specific model (Llama 4 Scout)
            # Note: If this invalid/not-on-groq, the fallback logic below will handle it.
            model = "meta-llama/llama-4-scout-17b-16e-instruct" 
            image_data = base64.b64encode(image_file.read()).decode('utf-8')
            
            # Note: Vision models might not strictly follow system prompts in all API versions, 
            # but we append it to history.
            
            content = [
                {"type": "text", "text": message},
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}
                }
            ]
            
            # Check if history exists, if not, start with system prompt
            if not history:
                messages = [system_instruction] + [{"role": "user", "content": content}]
            else:
                messages = [system_instruction] + history + [{"role": "user", "content": content}]
                
        else:
            # Use Llama 3.3 70B Versatile (Correct ID)
            model = "llama-3.3-70b-versatile"
            
            content = message
            
            # Combine: System + History + Current
            messages = [system_instruction] + history + [{"role": "user", "content": content}]

        # DEBUG: Print messages
        print(f"Sending to Groq ({model}): {len(messages)} messages")
        
        try:
            completion = client.chat.completions.create(
                model=model,
                messages=messages
            )
        except Exception as api_err:
            print(f"API Error with Context: {api_err}")
            
            # Smart Fallback for Decommissioned Model
            if "model_decommissioned" in str(api_err) or "400" in str(api_err):
                print("Switching to fallback model: llama-3.2-11b-vision-preview")
                model = "llama-3.2-11b-vision-preview"
                completion = client.chat.completions.create(
                    model=model,
                    messages=messages
                )
            else:
                # Fallback: Try sending just the current message without history/system prompt
                # This ensures the user at least gets a reply even if context fails
                fallback_messages = [{"role": "user", "content": message}]
                completion = client.chat.completions.create(
                    model=model,
                    messages=fallback_messages
                )
            
        return jsonify({"reply": completion.choices[0].message.content})
        
    except Exception as e:
        import traceback
        trace = traceback.format_exc()
        print(f"CRITICAL CHAT ERROR: {trace}")
        return jsonify({"reply": f"SYSTEM ERROR: {str(e)}\n\n{trace}"}), 200 # Return 200 so frontend displays it


@app.route('/transcribe', methods=['POST'])
def transcribe():
    try:
        audio_file = request.files.get("file")
        if not audio_file:
            return jsonify({"error": "No audio file provided"}), 400

        # Official model from your Groq documentation
        model_id = "whisper-large-v3"

        # Use original filename if possible, else default to webm
        filename = audio_file.filename if audio_file.filename else "audio.webm"
        
        transcription = client.audio.transcriptions.create(
            file=(filename, audio_file.read()),
            model=model_id,
            response_format="json"  # Standard JSON response
        )
        
        return jsonify({"text": transcription.text})
        
    except Exception as e:
        print(f"Transcription Error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/speak', methods=['POST'])
def speak():
    try:
        text = request.json.get("text")
        tts = gTTS(text=text, lang='en')
        tts.save("speech.mp3")
        return send_file("speech.mp3", mimetype="audio/mpeg")
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5001, debug=True)