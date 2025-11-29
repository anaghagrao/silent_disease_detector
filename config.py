import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Email Configuration
EMAIL_CONFIG = {
    'host': os.getenv('EMAIL_HOST', 'smtp.gmail.com'),
    'port': int(os.getenv('EMAIL_PORT', 587)),
    'user': os.getenv('EMAIL_USER', ''),
    'password': os.getenv('EMAIL_PASSWORD', ''),
    'use_tls': True
}

# Secret Key for Sessions
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Normal Health Ranges
NORMAL_RANGES = {
    'hemoglobin': {
        'Male': {'min': 13.5, 'max': 17.5, 'unit': 'g/dL'},
        'Female': {'min': 12.0, 'max': 15.5, 'unit': 'g/dL'}
    },
    'ferritin': {
        'Male': {'min': 24, 'max': 336, 'unit': 'ng/mL'},
        'Female': {'min': 11, 'max': 307, 'unit': 'ng/mL'}
    },
    'RBC': {
        'Male': {'min': 4.7, 'max': 6.1, 'unit': 'M/uL'},
        'Female': {'min': 4.2, 'max': 5.4, 'unit': 'M/uL'}
    },
    'WBC': {
        'Male': {'min': 4000, 'max': 11000, 'unit': '/uL'},
        'Female': {'min': 4000, 'max': 11000, 'unit': '/uL'}
    },
    'MCV': {
        'Male': {'min': 80, 'max': 100, 'unit': 'fL'},
        'Female': {'min': 80, 'max': 100, 'unit': 'fL'}
    },
    'TSH': {
        'Male': {'min': 0.4, 'max': 4.0, 'unit': 'mIU/L'},
        'Female': {'min': 0.4, 'max': 4.0, 'unit': 'mIU/L'}
    },
    'T3': {
        'Male': {'min': 0.8, 'max': 2.0, 'unit': 'ng/mL'},
        'Female': {'min': 0.8, 'max': 2.0, 'unit': 'ng/mL'}
    },
    'T4': {
        'Male': {'min': 5.0, 'max': 12.0, 'unit': 'ug/dL'},
        'Female': {'min': 5.0, 'max': 12.0, 'unit': 'ug/dL'}
    },
    'vitamin_B12': {
        'Male': {'min': 200, 'max': 900, 'unit': 'pg/mL'},
        'Female': {'min': 200, 'max': 900, 'unit': 'pg/mL'}
    },
    'sleep_hours': {
        'Male': {'min': 7, 'max': 9, 'unit': 'hours'},
        'Female': {'min': 7, 'max': 9, 'unit': 'hours'}
    },
    'diet_score': {
        'Male': {'min': 7, 'max': 10, 'unit': 'score'},
        'Female': {'min': 7, 'max': 10, 'unit': 'score'}
    }
}

# Multi-language Translations
TRANSLATIONS = {
    'en': {
        'app_name': 'Silent Disease Detector',
        'tagline': 'Detect Silent Health Risks Early',
        'description': 'AI-powered analysis for Iron Deficiency, Vitamin B12 Deficiency, and Thyroid Disorders.',
        'start_prediction': 'Start Prediction',
        'dashboard': 'Dashboard',
        'symptom_checker': 'Symptom Checker',
        'history': 'History',
        'dark_mode': 'Dark Mode',
        'language': 'Language',
        'prediction_result': 'Prediction Result',
        'confidence': 'Confidence',
        'recommendations': 'Recommendations',
        'download_report': 'Download PDF Report',
        'email_report': 'Email Report',
        'new_prediction': 'New Prediction',
        'view_dashboard': 'View Dashboard',
        'enter_vitals': 'Enter Health Vitals',
        'personal_info': 'Personal Information',
        'blood_tests': 'Blood Test Results',
        'lifestyle': 'Lifestyle & Symptoms',
        'analyze': 'Analyze Health Risk',
        'name': 'Full Name',
        'email': 'Email Address',
        'age': 'Age',
        'gender': 'Gender',
        'male': 'Male',
        'female': 'Female',
        'symptoms': 'Symptoms',
        'fatigue': 'Fatigue',
        'dizziness': 'Dizziness',
        'hair_loss': 'Hair Loss',
        'weight_change': 'Unexplained Weight Change',
        'normal': 'Normal',
        'iron_deficiency': 'Iron Deficiency',
        'b12_deficiency': 'Vitamin B12 Deficiency',
        'thyroid_disorder': 'Thyroid Disorder'
    },
    'hi': {
        'app_name': 'मूक रोग डिटेक्टर',
        'tagline': 'स्वास्थ्य जोखिमों का शीघ्र पता लगाएं',
        'description': 'आयरन की कमी, विटामिन बी12 की कमी और थायराइड विकारों के लिए AI-संचालित विश्लेषण।',
        'start_prediction': 'भविष्यवाणी शुरू करें',
        'dashboard': 'डैशबोर्ड',
        'symptom_checker': 'लक्षण जांचकर्ता',
        'history': 'इतिहास',
        'dark_mode': 'डार्क मोड',
        'language': 'भाषा',
        'prediction_result': 'भविष्यवाणी परिणाम',
        'confidence': 'विश्वास',
        'recommendations': 'सिफारिशें',
        'download_report': 'पीडीएफ रिपोर्ट डाउनलोड करें',
        'email_report': 'ईमेल रिपोर्ट',
        'new_prediction': 'नई भविष्यवाणी',
        'view_dashboard': 'डैशबोर्ड देखें',
        'enter_vitals': 'स्वास्थ्य विवरण दर्ज करें',
        'personal_info': 'व्यक्तिगत जानकारी',
        'blood_tests': 'रक्त परीक्षण परिणाम',
        'lifestyle': 'जीवनशैली और लक्षण',
        'analyze': 'स्वास्थ्य जोखिम का विश्लेषण करें',
        'name': 'पूरा नाम',
        'email': 'ईमेल पता',
        'age': 'आयु',
        'gender': 'लिंग',
        'male': 'पुरुष',
        'female': 'महिला',
        'symptoms': 'लक्षण',
        'fatigue': 'थकान',
        'dizziness': 'चक्कर आना',
        'hair_loss': 'बाल झड़ना',
        'weight_change': 'अस्पष्ट वजन परिवर्तन',
        'normal': 'सामान्य',
        'iron_deficiency': 'आयरन की कमी',
        'b12_deficiency': 'विटामिन बी12 की कमी',
        'thyroid_disorder': 'थायराइड विकार'
    },
    'es': {
        'app_name': 'Detector de Enfermedades Silenciosas',
        'tagline': 'Detecte Riesgos de Salud Temprano',
        'description': 'Análisis impulsado por IA para Deficiencia de Hierro, Deficiencia de Vitamina B12 y Trastornos de Tiroides.',
        'start_prediction': 'Iniciar Predicción',
        'dashboard': 'Panel de Control',
        'symptom_checker': 'Verificador de Síntomas',
        'history': 'Historial',
        'dark_mode': 'Modo Oscuro',
        'language': 'Idioma',
        'prediction_result': 'Resultado de Predicción',
        'confidence': 'Confianza',
        'recommendations': 'Recomendaciones',
        'download_report': 'Descargar Informe PDF',
        'email_report': 'Enviar Informe por Email',
        'new_prediction': 'Nueva Predicción',
        'view_dashboard': 'Ver Panel de Control',
        'enter_vitals': 'Ingrese Datos de Salud',
        'personal_info': 'Información Personal',
        'blood_tests': 'Resultados de Análisis de Sangre',
        'lifestyle': 'Estilo de Vida y Síntomas',
        'analyze': 'Analizar Riesgo de Salud',
        'name': 'Nombre Completo',
        'email': 'Correo Electrónico',
        'age': 'Edad',
        'gender': 'Género',
        'male': 'Masculino',
        'female': 'Femenino',
        'symptoms': 'Síntomas',
        'fatigue': 'Fatiga',
        'dizziness': 'Mareos',
        'hair_loss': 'Pérdida de Cabello',
        'weight_change': 'Cambio de Peso Inexplicable',
        'normal': 'Normal',
        'iron_deficiency': 'Deficiencia de Hierro',
        'b12_deficiency': 'Deficiencia de Vitamina B12',
        'thyroid_disorder': 'Trastorno de Tiroides'
    }
}

# Enhanced Lifestyle Recommendations
ENHANCED_RECOMMENDATIONS = {
    'Iron Deficiency': {
        'diet': [
            'Eat iron-rich foods: red meat, liver, spinach, lentils, chickpeas',
            'Include vitamin C sources: citrus fruits, tomatoes, bell peppers',
            'Avoid tea/coffee with meals (reduces iron absorption)',
            'Cook in cast iron cookware to increase iron content'
        ],
        'supplements': [
            'Iron supplements (ferrous sulfate 325mg) - consult doctor for dosage',
            'Vitamin C supplements to enhance absorption',
            'Avoid calcium supplements at the same time as iron'
        ],
        'exercise': [
            'Light to moderate exercise (avoid intense workouts until levels improve)',
            'Walking 20-30 minutes daily',
            'Yoga and breathing exercises'
        ],
        'lifestyle': [
            'Get 7-8 hours of sleep',
            'Manage stress through meditation',
            'Regular blood tests to monitor progress',
            'Consult a hematologist if symptoms persist'
        ]
    },
    'Vitamin B12 Deficiency': {
        'diet': [
            'Consume B12-rich foods: eggs, dairy, fish, poultry',
            'Fortified cereals and plant-based milk (for vegetarians)',
            'Nutritional yeast for vegan options',
            'Shellfish and organ meats (highest B12 content)'
        ],
        'supplements': [
            'B12 supplements (1000mcg daily) or as prescribed',
            'B-complex vitamins for overall support',
            'Consider B12 injections if absorption issues exist'
        ],
        'exercise': [
            'Regular aerobic exercise: walking, swimming, cycling',
            'Strength training 2-3 times per week',
            'Balance exercises to prevent falls (if neurological symptoms)'
        ],
        'lifestyle': [
            'Limit alcohol consumption',
            'Avoid smoking',
            'Regular check-ups with healthcare provider',
            'Monitor for neurological symptoms (tingling, numbness)'
        ]
    },
    'Thyroid Disorder': {
        'diet': [
            'Ensure adequate iodine: iodized salt, seafood, dairy',
            'Selenium-rich foods: Brazil nuts, fish, eggs',
            'Avoid excessive soy products (may interfere with thyroid)',
            'Limit goitrogenic foods if hypothyroid: raw cruciferous vegetables'
        ],
        'supplements': [
            'Thyroid medication as prescribed by endocrinologist',
            'Selenium supplements (200mcg) if deficient',
            'Vitamin D if levels are low',
            'Take thyroid medication on empty stomach'
        ],
        'exercise': [
            'Regular moderate exercise: 30 minutes daily',
            'Combination of cardio and strength training',
            'Yoga for stress management',
            'Avoid overexertion if hyperthyroid'
        ],
        'lifestyle': [
            'Consistent sleep schedule',
            'Stress management techniques',
            'Regular thyroid function tests (TSH, T3, T4)',
            'Monitor weight and energy levels',
            'Consult endocrinologist regularly'
        ]
    },
    'Normal': {
        'diet': [
            'Maintain balanced diet with variety of nutrients',
            'Include fruits, vegetables, whole grains, lean proteins',
            'Stay hydrated (8 glasses of water daily)',
            'Limit processed foods and added sugars'
        ],
        'supplements': [
            'Multivitamin if diet is lacking',
            'Vitamin D (especially if limited sun exposure)',
            'Omega-3 fatty acids for heart health'
        ],
        'exercise': [
            'At least 150 minutes moderate exercise weekly',
            'Combination of cardio, strength, and flexibility training',
            'Stay active throughout the day',
            'Find activities you enjoy for consistency'
        ],
        'lifestyle': [
            'Maintain healthy sleep habits (7-9 hours)',
            'Regular health screenings',
            'Stress management practices',
            'Avoid smoking and limit alcohol',
            'Stay socially connected'
        ]
    }
}

# Symptom Checker Data
SYMPTOM_CONDITIONS = {
    'fatigue': ['Iron Deficiency', 'Vitamin B12 Deficiency', 'Thyroid Disorder'],
    'dizziness': ['Iron Deficiency', 'Vitamin B12 Deficiency'],
    'hair_loss': ['Iron Deficiency', 'Thyroid Disorder'],
    'weight_change': ['Thyroid Disorder'],
    'pale_skin': ['Iron Deficiency'],
    'shortness_of_breath': ['Iron Deficiency', 'Vitamin B12 Deficiency'],
    'cold_intolerance': ['Thyroid Disorder'],
    'constipation': ['Thyroid Disorder'],
    'memory_problems': ['Vitamin B12 Deficiency', 'Thyroid Disorder'],
    'numbness_tingling': ['Vitamin B12 Deficiency'],
    'rapid_heartbeat': ['Thyroid Disorder', 'Iron Deficiency'],
    'mood_changes': ['Thyroid Disorder', 'Vitamin B12 Deficiency'],
    'muscle_weakness': ['Vitamin B12 Deficiency', 'Thyroid Disorder'],
    'brittle_nails': ['Iron Deficiency'],
    'difficulty_concentrating': ['Iron Deficiency', 'Vitamin B12 Deficiency', 'Thyroid Disorder']
}
