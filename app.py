from flask import Flask, render_template, request, jsonify

from backend.parser import extract_text
from backend.chunker import chunk_text
from backend.embeddings import create_vector_store
from backend.retriever import retrieve_chunks
from backend.llm import generate_answer

app = Flask(__name__)

document_chunks = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']

    text = extract_text(file)

    global document_chunks
    document_chunks = chunk_text(text)

    create_vector_store(document_chunks)

    return jsonify({
        "message": "Document uploaded successfully"
    })

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()

    question = data['question']

    retrieved_chunks = retrieve_chunks(question)

    answer = generate_answer(question, retrieved_chunks)

    return jsonify({
        "answer": answer,
        "sources": retrieved_chunks
    })

if __name__ == '__main__':
    app.run(debug=True)
