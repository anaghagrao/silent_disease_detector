# AI-Powered Silent Disease Detector

A comprehensive Flask-based web application to predict and explain risk levels for Iron Deficiency, Vitamin B12 Deficiency, and Thyroid Disorder using Machine Learning with advanced features for health tracking and monitoring.

## 🌟 New Features

### 1. **Patient History Tracking**
- SQLite database for storing patient records and predictions
- Track multiple health assessments over time
- Automatic patient identification via email

### 2. **Health Dashboard**
- Comprehensive patient dashboard with statistics
- View all past predictions and trends
- Condition distribution visualization
- Quick access to export and analysis tools

### 3. **Health Trends Visualization**
- Interactive Chart.js graphs showing biomarker changes over time
- Compare multiple biomarkers (Hemoglobin, Ferritin, TSH, B12, etc.)
- Track health improvements or deterioration

### 4. **Interactive Symptom Checker**
- Preliminary assessment based on symptoms
- Match symptoms to potential conditions
- Educational information about each symptom
- Quick path to full prediction

### 5. **Normal Ranges Comparison**
- Visual comparison of your values vs. healthy ranges
- Gender-specific normal ranges
- Color-coded status indicators (normal/low/high)
- Educational tooltips

### 6. **Enhanced Lifestyle Recommendations**
- Detailed diet plans specific to each condition
- Supplement recommendations
- Exercise suggestions
- Lifestyle modification tips

### 7. **Email Report Delivery**
- Send PDF reports directly to patient email
- SMTP configuration support
- Professional email templates

### 8. **Data Export**
- Export patient history as CSV
- Export as Excel (.xlsx) format
- Complete biomarker data included

### 9. **Dark Mode**
- Toggle between light and dark themes
- Persistent preference storage
- Eye-friendly design

### 10. **Multi-language Support**
- English, Hindi (हिन्दी), and Spanish (Español)
- Easy language switching
- Localized UI elements

## 📋 Setup

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configure environment variables (optional):**
    ```bash
    cp .env.example .env
    # Edit .env and add your email credentials if you want email functionality
    ```

3.  **Train the model:**
    ```bash
    python train_model.py
    ```

4.  **Run the application:**
    ```bash
    python app.py
    ```

5.  **Open your browser and navigate to:**
    ```
    http://localhost:5000
    ```

## 🔧 Configuration

### Email Setup (Optional)

To enable email report delivery:

1. Edit `.env` file
2. Add your SMTP credentials:
   ```
   EMAIL_HOST=smtp.gmail.com
   EMAIL_PORT=587
   EMAIL_USER=your-email@gmail.com
   EMAIL_PASSWORD=your-app-password
   ```

For Gmail:
- Enable 2-Factor Authentication
- Generate an App Password
- Use the App Password in EMAIL_PASSWORD

## 🏗️ Project Structure

```
silent_disease/
├── app.py                      # Main Flask application with all routes
├── database.py                 # SQLite database management
├── config.py                   # Configuration and constants
├── train_model.py              # Model training script
├── model.pkl                   # Trained RandomForest model
├── label_encoder.pkl           # Label encoders
├── scaler.pkl                  # StandardScaler for features
├── health_tracker.db           # SQLite database (auto-created)
├── .env                        # Environment variables (create from .env.example)
├── requirements.txt            # Python dependencies
├── static/
│   ├── css/
│   │   └── styles.css         # Custom styles with dark mode
│   ├── js/
│   │   └── main.js            # JavaScript for interactivity
│   └── *.png                  # Generated charts and images
└── templates/
    ├── index.html             # Homepage with features showcase
    ├── predict.html           # Prediction form with patient info
    ├── result.html            # Results with enhanced recommendations
    ├── dashboard.html         # Patient health dashboard
    ├── trends.html            # Health trends visualization
    ├── symptom_checker.html  # Interactive symptom checker
    └── compare_ranges.html    # Normal ranges comparison tool
```

## 🤖 Model Details

-   **Algorithm**: RandomForestClassifier (tuned with RandomizedSearchCV)
-   **Features**: Age, Gender, Hemoglobin, Ferritin, RBC, WBC, MCV, TSH, T3, T4, Vitamin B12, Sleep Hours, Diet Score, Symptoms
-   **Explainability**: Feature importance visualization and SHAP analysis
-   **Accuracy**: ~95% on test data

## 🎯 Features Overview

### Core Functionality
- ✅ AI-powered disease prediction
- ✅ Confidence scores for predictions
- ✅ Feature importance visualization
- ✅ PDF report generation
- ✅ Personalized recommendations

### Advanced Features
- ✅ Patient history database
- ✅ Health trends tracking
- ✅ Interactive dashboards
- ✅ Symptom checker
- ✅ Normal ranges comparison
- ✅ Email delivery
- ✅ Data export (CSV/Excel)
- ✅ Dark mode
- ✅ Multi-language support
- ✅ Responsive design

## 🚀 Usage

1. **First Time User:**
   - Visit homepage
   - Try Symptom Checker for preliminary assessment
   - Complete full prediction with lab results
   - Provide name and email to save history

2. **Returning User:**
   - Access Dashboard to view history
   - View Trends to track progress
   - Compare new results with previous tests
   - Export data for records

3. **Features to Explore:**
   - Toggle dark mode for comfortable viewing
   - Switch language for better understanding
   - Compare your values with normal ranges
   - Get detailed lifestyle recommendations
   - Email reports to yourself or doctor

## ⚠️ Disclaimer

This is an AI-generated assessment tool and should **NOT** be considered as medical diagnosis. Always consult with a qualified healthcare professional for proper medical advice and treatment.

## 📝 License

This project is for educational and informational purposes only.

## 🤝 Contributing

Feel free to fork this project and add more features or improve existing ones!

## 📧 Support

For issues or questions, please check the documentation or create an issue in the repository.
