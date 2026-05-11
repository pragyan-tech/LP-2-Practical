class MedicalExpertSystem:
    def __init__(self):
        # 1. Knowledge Base: List of rules
        # Each rule: (List of symptoms required, Diagnosis, Severity, Explanation)
        self.knowledge_base = [
            (['fever', 'cough', 'fatigue'], 'Infectious Disease (likely Flu)', 'Medium', 
             'Symptoms match common viral patterns.'),
            (['fever', 'shortness_of_breath', 'chest_pain'], 'Emergency Cardiology/Pulmonology', 'High', 
             'Combination of respiratory distress and fever requires urgent screening.'),
            (['chest_pain', 'sweating', 'nausea'], 'Potential Myocardial Infarction', 'Critical', 
             'Classic signs of cardiac distress detected.'),
            (['blurred_vision', 'headache', 'dizziness'], 'Neurological Assessment Needed', 'Medium', 
             'Neurological symptoms can indicate hypertension or other underlying issues.'),
            (['fever', 'sore_throat', 'swollen_glands'], 'Streptococcal Pharyngitis', 'Low', 
             'Pattern suggests a bacterial throat infection.'),
            (['skin_rash', 'itching', 'swelling'], 'Allergic Reaction', 'Low/Medium', 
             'Dermatological patterns suggest a histamine response.')
        ]
        self.facts = set()

    def get_user_input(self):
        print("--- Advanced Hospital Triage System ---")
        print("Please enter symptoms one by one (type 'done' to finish).")
        print("Common terms: fever, cough, chest_pain, headache, blurred_vision, etc.")
        
        while True:
            symptom = input("> ").strip().lower().replace(" ", "_")
            if symptom == 'done': break
            self.facts.add(symptom)

    def infer(self):
        print("\n" + "="*30)
        print("INFERENCE REPORT:")
        print("="*30)
        
        possible_diagnoses = []
        
        for symptoms_required, diagnosis, severity, explanation in self.knowledge_base:
            # Logic: Check how many symptoms match
            match_count = len(set(symptoms_required) & self.facts)
            
            # If all symptoms for a rule are present
            if match_count == len(symptoms_required):
                possible_diagnoses.append({
                    'name': diagnosis,
                    'severity': severity,
                    'explanation': explanation
                })
        
        if not possible_diagnoses:
            print("No specific match found. Please consult a human triage nurse immediately.")
        else:
            # Sort by severity (Critical first)
            for d in sorted(possible_diagnoses, key=lambda x: x['severity'] == 'Critical', reverse=True):
                print(f"DIAGNOSIS: {d['name']}")
                print(f"SEVERITY:  {d['severity']}")
                print(f"REASONING: {d['explanation']}")
                print("-" * 30)

# Execution
if __name__ == "__main__":
    expert = MedicalExpertSystem()
    expert.get_user_input()
    expert.infer()