from flask import Flask, render_template, request, send_file, session, jsonify, redirect, url_for
import pandas as pd
import numpy as np
import pickle
import os
import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend
import matplotlib.pyplot as plt
import seaborn as sns
import io
import base64
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas as pdf_canvas
from datetime import datetime
from openpyxl import Workbook

# Import custom modules
from database import (
    init_db, save_patient, save_prediction, get_patient_by_email,
    get_patient_by_id, get_patient_predictions, get_all_patients, get_patient_stats
)
from config import (
    EMAIL_CONFIG, SECRET_KEY, NORMAL_RANGES, TRANSLATIONS,
    ENHANCED_RECOMMENDATIONS, SYMPTOM_CONDITIONS
)

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Initialize database
init_db()

# Load Model and Artifacts
try:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('label_encoder.pkl', 'rb') as f:
        encoders = pickle.load(f)
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    print("Model and artifacts loaded successfully.")
except FileNotFoundError:
    print("Error: Model files not found. Please run train_model.py first.")
    model = None
    encoders = None
    scaler = None

# ===========================
# Helper Functions
# ===========================

def get_translation(key, lang='en'):
    """Get translated text for given key and language."""
    return TRANSLATIONS.get(lang, TRANSLATIONS['en']).get(key, key)

def get_current_language():
    """Get current language from session."""
    return session.get('language', 'en')

def get_recommendations(condition):
    """Get basic recommendations for a condition."""
    if condition == 'Iron Deficiency':
        return [
            "Increase intake of iron-rich foods (spinach, red meat, lentils).",
            "Consume Vitamin C to enhance iron absorption.",
            "Consult a doctor for iron supplements."
        ]
    elif condition == 'Vitamin B12 Deficiency':
        return [
            "Include more dairy, eggs, and fortified cereals in your diet.",
            "Consider B12 supplements if you are vegetarian/vegan.",
            "Check for absorption issues with a specialist."
        ]
    elif condition == 'Thyroid Disorder':
        return [
            "Consult an endocrinologist for further testing.",
            "Maintain a balanced diet with adequate iodine.",
            "Monitor weight and energy levels regularly."
        ]
    else:
        return [
            "Maintain a healthy lifestyle with balanced diet and exercise.",
            "Regular health checkups are recommended.",
            "Ensure 7-8 hours of quality sleep."
        ]

def get_enhanced_recommendations(condition):
    """Get detailed recommendations including diet, supplements, exercise, and lifestyle."""
    return ENHANCED_RECOMMENDATIONS.get(condition, ENHANCED_RECOMMENDATIONS['Normal'])

def compare_with_normal_ranges(features, gender):
    """Compare patient values with normal ranges."""
    comparisons = {}
    
    for biomarker, value in features.items():
        if biomarker in NORMAL_RANGES and biomarker != 'gender':
            ranges = NORMAL_RANGES[biomarker].get(gender, NORMAL_RANGES[biomarker]['Male'])
            
            status = 'normal'
            if value < ranges['min']:
                status = 'low'
            elif value > ranges['max']:
                status = 'high'
            
            comparisons[biomarker] = {
                'value': value,
                'min': ranges['min'],
                'max': ranges['max'],
                'unit': ranges['unit'],
                'status': status
            }
    
    return comparisons

def generate_pdf_report(prediction, probability, recommendations, features, patient_name):
    """Generate PDF report."""
    buffer = io.BytesIO()
    p = pdf_canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    
    # Header
    p.setFont("Helvetica-Bold", 24)
    p.drawString(50, height - 50, "Health Risk Assessment Report")
    
    p.setFont("Helvetica", 12)
    p.drawString(50, height - 80, f"Patient: {patient_name}")
    p.drawString(50, height - 100, f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    p.line(50, height - 110, width - 50, height - 110)
    
    # Prediction
    p.setFont("Helvetica-Bold", 18)
    p.drawString(50, height - 150, f"Prediction: {prediction}")
    
    p.setFont("Helvetica", 14)
    p.drawString(50, height - 180, f"Confidence Score: {probability}%")
    
    # Recommendations
    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, height - 220, "Recommendations:")
    
    y = height - 250
    p.setFont("Helvetica", 12)
    
    for rec in recommendations:
        p.drawString(70, y, f"- {rec}")
        y -= 20
        if y < 100:  # Start new page if needed
            p.showPage()
            y = height - 50
    
    # Disclaimer
    p.line(50, y - 20, width - 50, y - 20)
    p.setFont("Helvetica-Oblique", 10)
    p.drawString(50, y - 40, "Disclaimer: This is an AI-generated report and not a medical diagnosis.")
    p.drawString(50, y - 55, "Please consult a healthcare professional for accurate advice.")
    
    p.showPage()
    p.save()
    
    buffer.seek(0)
    return buffer

# ===========================
# Routes
# ===========================

@app.route('/')
def index():
    lang = get_current_language()
    return render_template('index.html', lang=lang, t=TRANSLATIONS[lang])

@app.route('/set-language/<lang>')
def set_language(lang):
    """Set user's preferred language."""
    if lang in TRANSLATIONS:
        session['language'] = lang
        return jsonify({'success': True})
    return jsonify({'success': False})

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    lang = get_current_language()
    
    if request.method == 'POST':
        try:
            # Extract patient information
            patient_name = request.form.get('name', 'Anonymous')
            patient_email = request.form.get('email', '')
            
            # Extract features from form
            features = {
                'age': float(request.form['age']),
                'gender': request.form['gender'],
                'hemoglobin': float(request.form['hemoglobin']),
                'ferritin': float(request.form['ferritin']),
                'RBC': float(request.form['RBC']),
                'WBC': float(request.form['WBC']),
                'MCV': float(request.form['MCV']),
                'TSH': float(request.form['TSH']),
                'T3': float(request.form['T3']),
                'T4': float(request.form['T4']),
                'vitamin_B12': float(request.form['vitamin_B12']),
                'sleep_hours': float(request.form['sleep_hours']),
                'diet_score': float(request.form['diet_score']),
                'symptom_fatigue': int(request.form.get('symptom_fatigue', 0)),
                'symptom_dizziness': int(request.form.get('symptom_dizziness', 0)),
                'symptom_hair_loss': int(request.form.get('symptom_hair_loss', 0)),
                'symptom_weight_change': int(request.form.get('symptom_weight_change', 0)),
            }
            
            # Save patient to database
            patient_id = None
            if patient_email:
                patient_id = save_patient(
                    name=patient_name,
                    email=patient_email,
                    age=int(features['age']),
                    gender=features['gender']
                )
            
            # Preprocess
            input_df = pd.DataFrame([features])
            
            # Encode gender
            if encoders:
                input_df['gender'] = encoders['gender'].transform(input_df['gender'])
            
            # Scale numeric features
            numeric_features = ['age', 'hemoglobin', 'ferritin', 'RBC', 'WBC', 'MCV', 'TSH', 'T3', 'T4', 'vitamin_B12', 'sleep_hours', 'diet_score']
            if scaler:
                input_df[numeric_features] = scaler.transform(input_df[numeric_features])
            
            # Predict
            if model:
                prediction_idx = model.predict(input_df)[0]
                prediction = encoders['condition'].inverse_transform([prediction_idx])[0]
                probabilities = model.predict_proba(input_df)[0]
                probability = probabilities[prediction_idx] * 100
                
                # Feature Importance
                importances = model.feature_importances_
                feature_names = input_df.columns
                indices = np.argsort(importances)[::-1][:5]
                top_features = [(feature_names[i], importances[i]) for i in indices]
                
                # Generate Chart for Top Features
                plt.figure(figsize=(6, 4))
                plt.barh([x[0] for x in top_features], [x[1] for x in top_features], color='skyblue')
                plt.xlabel('Importance')
                plt.title('Top Risk Factors')
                plt.gca().invert_yaxis()
                plt.tight_layout()
                
                img = io.BytesIO()
                plt.savefig(img, format='png')
                img.seek(0)
                plot_url = base64.b64encode(img.getvalue()).decode()
                plt.close()

                # Get recommendations
                recommendations = get_recommendations(prediction)
                enhanced_recs = get_enhanced_recommendations(prediction)
                
                # Compare with normal ranges
                comparisons = compare_with_normal_ranges(features, features['gender'])
                
                # Save prediction to database
                if patient_id:
                    save_prediction(
                        patient_id=patient_id,
                        prediction=prediction,
                        probability=float(probability),
                        features=features,
                        recommendations=recommendations
                    )
                
                return render_template('result.html', 
                                       prediction=prediction, 
                                       probability=f"{probability:.1f}", 
                                       plot_url=plot_url,
                                       recommendations=recommendations,
                                       enhanced_recommendations=enhanced_recs,
                                       features=features,
                                       comparisons=comparisons,
                                       patient_name=patient_name,
                                       patient_email=patient_email,
                                       patient_id=patient_id,
                                       lang=lang,
                                       t=TRANSLATIONS[lang])
            else:
                return "Model not loaded."

        except Exception as e:
            return f"Error: {str(e)}"

    return render_template('predict.html', lang=lang, t=TRANSLATIONS[lang])

@app.route('/dashboard')
@app.route('/dashboard/<int:patient_id>')
def dashboard(patient_id=None):
    """Display patient dashboard with history and trends."""
    lang = get_current_language()
    
    # If no patient_id, show all patients
    if patient_id is None:
        patients = get_all_patients()
        return render_template('dashboard.html', 
                             patients=patients,
                             lang=lang,
                             t=TRANSLATIONS[lang])
    
    # Get patient info and predictions
    patient = get_patient_by_id(patient_id)
    if not patient:
        return "Patient not found", 404
    
    predictions = get_patient_predictions(patient_id)
    stats = get_patient_stats(patient_id)
    
    return render_template('dashboard.html',
                         patient=patient,
                         predictions=predictions,
                         stats=stats,
                         lang=lang,
                         t=TRANSLATIONS[lang])

@app.route('/trends/<int:patient_id>')
def trends(patient_id):
    """Display health trends visualization."""
    lang = get_current_language()
    
    patient = get_patient_by_id(patient_id)
    if not patient:
        return "Patient not found", 404
    
    predictions = get_patient_predictions(patient_id)
    
    # Prepare data for charts
    dates = [p['created_at'] for p in predictions]
    
    # Extract biomarker trends
    biomarkers = ['hemoglobin', 'ferritin', 'TSH', 'vitamin_B12']
    trends_data = {}
    
    for biomarker in biomarkers:
        trends_data[biomarker] = [p['features'].get(biomarker, 0) for p in predictions]
    
    return render_template('trends.html',
                         patient=patient,
                         predictions=predictions,
                         dates=dates,
                         trends_data=trends_data,
                         biomarkers=biomarkers,
                         lang=lang,
                         t=TRANSLATIONS[lang])

@app.route('/symptom-checker', methods=['GET', 'POST'])
def symptom_checker():
    """Interactive symptom checker."""
    lang = get_current_language()
    
    if request.method == 'POST':
        selected_symptoms = request.form.getlist('symptoms')
        
        # Analyze symptoms
        condition_scores = {
            'Iron Deficiency': 0,
            'Vitamin B12 Deficiency': 0,
            'Thyroid Disorder': 0
        }
        
        for symptom in selected_symptoms:
            if symptom in SYMPTOM_CONDITIONS:
                for condition in SYMPTOM_CONDITIONS[symptom]:
                    condition_scores[condition] += 1
        
        # Sort by score
        sorted_conditions = sorted(condition_scores.items(), key=lambda x: x[1], reverse=True)
        
        return render_template('symptom_checker.html',
                             symptoms=SYMPTOM_CONDITIONS.keys(),
                             selected_symptoms=selected_symptoms,
                             results=sorted_conditions,
                             lang=lang,
                             t=TRANSLATIONS[lang])
    
    return render_template('symptom_checker.html',
                         symptoms=SYMPTOM_CONDITIONS.keys(),
                         lang=lang,
                         t=TRANSLATIONS[lang])

@app.route('/compare-ranges', methods=['GET', 'POST'])
def compare_ranges():
    """Compare user values with normal ranges."""
    lang = get_current_language()
    
    if request.method == 'POST':
        gender = request.form.get('gender', 'Male')
        values = {}
        
        for biomarker in NORMAL_RANGES.keys():
            value = request.form.get(biomarker)
            if value:
                values[biomarker] = float(value)
        
        comparisons = compare_with_normal_ranges(values, gender)
        
        return render_template('compare_ranges.html',
                             comparisons=comparisons,
                             gender=gender,
                             lang=lang,
                             t=TRANSLATIONS[lang])
    
    return render_template('compare_ranges.html',
                         normal_ranges=NORMAL_RANGES,
                         lang=lang,
                         t=TRANSLATIONS[lang])

@app.route('/export/<int:patient_id>')
def export_data(patient_id):
    """Export patient data as CSV or Excel."""
    format_type = request.args.get('format', 'csv')
    
    patient = get_patient_by_id(patient_id)
    if not patient:
        return "Patient not found", 404
    
    predictions = get_patient_predictions(patient_id)
    
    # Prepare data
    data = []
    for pred in predictions:
        row = {
            'Date': pred['created_at'],
            'Prediction': pred['prediction'],
            'Probability': pred['probability'],
            **pred['features']
        }
        data.append(row)
    
    df = pd.DataFrame(data)
    
    if format_type == 'excel':
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='Health Data')
        output.seek(0)
        
        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=f'health_data_{patient["name"]}_{datetime.now().strftime("%Y%m%d")}.xlsx'
        )
    else:
        output = io.StringIO()
        df.to_csv(output, index=False)
        output.seek(0)
        
        return send_file(
            io.BytesIO(output.getvalue().encode()),
            mimetype='text/csv',
            as_attachment=True,
            download_name=f'health_data_{patient["name"]}_{datetime.now().strftime("%Y%m%d")}.csv'
        )

@app.route('/report', methods=['POST'])
def report():
    """Generate PDF Report."""
    try:
        prediction = request.form['prediction']
        probability = request.form['probability']
        patient_name = request.form.get('patient_name', 'Patient')
        recommendations = get_recommendations(prediction)
        features = {}
        
        buffer = generate_pdf_report(prediction, probability, recommendations, features, patient_name)
        
        return send_file(buffer, as_attachment=True, download_name='health_report.pdf', mimetype='application/pdf')
        
    except Exception as e:
        return f"Error generating report: {str(e)}"

@app.route('/send-email-report', methods=['POST'])
def send_email_report():
    """Send PDF report via email."""
    try:
        prediction = request.form['prediction']
        probability = request.form['probability']
        email = request.form['email']
        patient_name = request.form.get('patient_name', 'Patient')
        
        # Check if email is configured
        if not EMAIL_CONFIG['user'] or not EMAIL_CONFIG['password']:
            return jsonify({
                'success': False,
                'message': 'Email not configured. Please set up SMTP credentials in .env file.'
            })
        
        recommendations = get_recommendations(prediction)
        features = {}
        
        # Generate PDF
        pdf_buffer = generate_pdf_report(prediction, probability, recommendations, features, patient_name)
        
        # Create email
        msg = MIMEMultipart()
        msg['From'] = EMAIL_CONFIG['user']
        msg['To'] = email
        msg['Subject'] = 'Your Health Risk Assessment Report'
        
        body = f"""
        Dear {patient_name},
        
        Please find attached your health risk assessment report.
        
        Prediction: {prediction}
        Confidence: {probability}%
        
        This is an AI-generated report. Please consult with a healthcare professional for medical advice.
        
        Best regards,
        Silent Disease Detector Team
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Attach PDF
        pdf_attachment = MIMEApplication(pdf_buffer.read(), _subtype='pdf')
        pdf_attachment.add_header('Content-Disposition', 'attachment', filename='health_report.pdf')
        msg.attach(pdf_attachment)
        
        # Send email with improved error handling
        try:
            with smtplib.SMTP(EMAIL_CONFIG['host'], EMAIL_CONFIG['port'], timeout=10) as server:
                server.set_debuglevel(0)  # Set to 1 for debugging
                if EMAIL_CONFIG['use_tls']:
                    server.starttls()
                server.login(EMAIL_CONFIG['user'], EMAIL_CONFIG['password'])
                server.send_message(msg)
            
            return jsonify({'success': True, 'message': 'Report sent successfully'})
            
        except smtplib.SMTPAuthenticationError:
            return jsonify({
                'success': False,
                'message': 'Email authentication failed. Please check your email credentials in .env file.'
            })
        except smtplib.SMTPException as smtp_error:
            return jsonify({
                'success': False,
                'message': f'SMTP error: {str(smtp_error)}'
            })
        except Exception as conn_error:
            return jsonify({
                'success': False,
                'message': f'Connection error: {str(conn_error)}'
            })
        
    except KeyError as ke:
        return jsonify({'success': False, 'message': f'Missing required field: {str(ke)}'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Unexpected error: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True)
