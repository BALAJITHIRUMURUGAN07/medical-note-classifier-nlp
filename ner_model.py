import re
from collections import Counter

class MedicalNoteClassifier:
    symptom_terms = [
        'fever', 'cough', 'dyspnea', 'shortness of breath', 'fatigue',
        'headache', 'nausea', 'vomiting', 'dizziness', 'chills', 'malaise'
    ]

    condition_terms = [
        'pneumonia', 'asthma', 'heart failure', 'myocardial infarction',
        'diabetes', 'hypertension', 'chronic obstructive pulmonary disease',
        'renal failure', 'stroke', 'coronary artery disease'
    ]

    phenotype_map = {
        'respiratory': [
            'cough', 'dyspnea', 'shortness of breath', 'pneumonia',
            'asthma', 'chronic obstructive pulmonary disease'
        ],
        'cardiovascular': [
            'chest pain', 'myocardial infarction', 'heart failure',
            'hypertension', 'coronary artery disease', 'stroke'
        ],
        'endocrine': [
            'diabetes', 'hyperglycemia', 'hypoglycemia'
        ],
        'general': symptom_terms + condition_terms
    }

    def __init__(self):
        self.entity_patterns = []
        self.entity_type_priority = {'Condition': 0, 'Symptom': 1}

        for label, terms in [
            ('Condition', self.condition_terms),
            ('Symptom', self.symptom_terms)
        ]:
            sorted_terms = sorted(terms, key=len, reverse=True)
            for term in sorted_terms:
                self.entity_patterns.append((label, term, self._build_pattern(term)))

        self.phenotype_patterns = {
            phenotype: [self._build_pattern(term) for term in terms]
            for phenotype, terms in self.phenotype_map.items()
        }

    def _build_pattern(self, term):
        return re.compile(r'\b' + re.escape(term) + r'\b', re.IGNORECASE)

    def extract_entities(self, text):
        matches = []
        for label, term, pattern in self.entity_patterns:
            for match in pattern.finditer(text):
                matches.append({
                    'text': match.group(0),
                    'type': label,
                    'start': match.start(),
                    'end': match.end(),
                    'priority': self.entity_type_priority[label]
                })

        # sort by position, length, and label priority
        matches.sort(key=lambda x: (x['start'], -(x['end'] - x['start']), x['priority']))
        unique = []
        seen_entities = set()
        for entity in matches:
            key = (entity['text'].lower(), entity['type'])
            if key not in seen_entities:
                seen_entities.add(key)
                unique.append({
                    'text': entity['text'],
                    'type': entity['type'],
                    'start': entity['start'],
                    'end': entity['end']
                })

        return unique

    def predict_phenotype(self, text, entities):
        score = Counter()
        lower_text = text.lower()
        for phenotype, patterns in self.phenotype_patterns.items():
            for pattern in patterns:
                if pattern.search(lower_text):
                    score[phenotype] += 1

        if not score:
            return 'Unclassified - no strong phenotype pattern found.'

        # Prefer specific phenotype matches over the general catch-all.
        specific_scores = {k: v for k, v in score.items() if k != 'general'}
        if specific_scores:
            phenotype = Counter(specific_scores).most_common(1)[0][0]
            return phenotype.replace('_', ' ').title()

        phenotype, count = score.most_common(1)[0]
        if phenotype == 'general' and count == 1:
            return 'General clinical concept'
        return phenotype.replace('_', ' ').title()

    def analyze(self, text):
        entities = self.extract_entities(text)
        if not entities:
            entities = []
        phenotype = self.predict_phenotype(text, entities)
        return entities, phenotype
