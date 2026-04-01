# Medical Note Classifier

A simple Flask web app prototype for extracting symptoms and conditions from clinical notes and predicting a phenotype from EHR-style text.

## Features
- Rule-based named entity recognition for symptoms and conditions
- Phenotype prediction from keyword patterns
- Web interface to paste notes and inspect results

## Requirements
- Python 3.9+
- Flask

## Setup
1. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## Output Screenshots

Input
![Input Interface(2)](input_interface(2).jpeg)

Prediction
![Prediction_Output](prediction_output.jpeg)

## How to extend
- Replace keyword rules with a spaCy or scispaCy model for real clinical NER
- Add an EHR dataset loader for training and evaluation
- Add persistent storage for note classification history
