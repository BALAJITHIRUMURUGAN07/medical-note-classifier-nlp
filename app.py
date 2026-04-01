from flask import Flask, render_template, request
from ner_model import MedicalNoteClassifier

app = Flask(__name__)
classifier = MedicalNoteClassifier()

@app.route('/')
def index():
    return render_template('index.html', note='', entities=[], phenotype='No prediction yet')

@app.route('/analyze', methods=['POST'])
def analyze():
    note = request.form.get('note', '').strip()
    if not note:
        return render_template('index.html', note=note, entities=[], phenotype='Enter a clinical note to classify')

    entities, phenotype = classifier.analyze(note)
    return render_template('index.html', note=note, entities=entities, phenotype=phenotype)

if __name__ == '__main__':
    app.run(debug=True)
