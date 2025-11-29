// ===========================
// Dark Mode Toggle
// ===========================

function initDarkMode() {
    const darkModeToggle = document.getElementById('darkModeToggle');
    const body = document.body;

    // Check for saved preference
    const isDarkMode = localStorage.getItem('darkMode') === 'true';

    if (isDarkMode) {
        body.classList.add('dark-mode');
        if (darkModeToggle) {
            darkModeToggle.classList.add('active');
        }
    }

    // Toggle dark mode
    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', () => {
            body.classList.toggle('dark-mode');
            darkModeToggle.classList.toggle('active');

            // Save preference
            const isNowDark = body.classList.contains('dark-mode');
            localStorage.setItem('darkMode', isNowDark);
        });
    }
}

// ===========================
// Language Switching
// ===========================

function changeLanguage(lang) {
    fetch(`/set-language/${lang}`)
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                location.reload();
            }
        })
        .catch(error => console.error('Error changing language:', error));
}

// ===========================
// Form Validation & Tooltips
// ===========================

function addNormalRangeTooltips() {
    const normalRanges = {
        hemoglobin: 'Normal: 12-17.5 g/dL (varies by gender)',
        ferritin: 'Normal: 11-336 ng/mL (varies by gender)',
        RBC: 'Normal: 4.2-6.1 M/uL (varies by gender)',
        WBC: 'Normal: 4,000-11,000 /uL',
        MCV: 'Normal: 80-100 fL',
        TSH: 'Normal: 0.4-4.0 mIU/L',
        T3: 'Normal: 0.8-2.0 ng/mL',
        T4: 'Normal: 5.0-12.0 ug/dL',
        vitamin_B12: 'Normal: 200-900 pg/mL',
        sleep_hours: 'Recommended: 7-9 hours',
        diet_score: 'Healthy: 7-10'
    };

    Object.keys(normalRanges).forEach(fieldName => {
        const input = document.getElementById(fieldName);
        if (input) {
            const label = input.previousElementSibling || input.parentElement.querySelector('label');
            if (label) {
                label.title = normalRanges[fieldName];
                label.style.cursor = 'help';
                label.innerHTML += ' <span style="color: #667eea; font-size: 0.9em;">ⓘ</span>';
            }
        }
    });
}

// ===========================
// Chart Initialization
// ===========================

function initTrendsChart(canvasId, data, labels, title) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: title,
                data: data,
                borderColor: '#667eea',
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                tension: 0.4,
                fill: true,
                pointRadius: 5,
                pointHoverRadius: 7,
                pointBackgroundColor: '#667eea',
                pointBorderColor: '#fff',
                pointBorderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                },
                tooltip: {
                    mode: 'index',
                    intersect: false,
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    padding: 12,
                    titleFont: {
                        size: 14
                    },
                    bodyFont: {
                        size: 13
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: false,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            },
            interaction: {
                mode: 'nearest',
                axis: 'x',
                intersect: false
            }
        }
    });
}

function initPieChart(canvasId, data, labels) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const colors = [
        '#10b981', // green
        '#ef4444', // red
        '#f59e0b', // orange
        '#3b82f6'  // blue
    ];

    new Chart(ctx, {
        type: 'pie',
        data: {
            labels: labels,
            datasets: [{
                data: data,
                backgroundColor: colors,
                borderWidth: 2,
                borderColor: '#fff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 15,
                        font: {
                            size: 12
                        }
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    padding: 12
                }
            }
        }
    });
}

// ===========================
// Export Functionality
// ===========================

function exportData(patientId, format) {
    window.location.href = `/export/${patientId}?format=${format}`;
}

// ===========================
// Email Report
// ===========================

function sendEmailReport(prediction, probability, email) {
    const formData = new FormData();
    formData.append('prediction', prediction);
    formData.append('probability', probability);
    formData.append('email', email);

    fetch('/send-email-report', {
        method: 'POST',
        body: formData
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('Report sent successfully to ' + email);
            } else {
                alert('Error sending report: ' + data.message);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Error sending report. Please try again.');
        });
}

// ===========================
// Symptom Checker Logic
// ===========================

function analyzeSymptoms() {
    const symptoms = [];
    const checkboxes = document.querySelectorAll('input[type="checkbox"]:checked');

    checkboxes.forEach(cb => {
        symptoms.push(cb.value);
    });

    if (symptoms.length === 0) {
        alert('Please select at least one symptom.');
        return;
    }

    // Simple symptom analysis
    const conditionScores = {
        'Iron Deficiency': 0,
        'Vitamin B12 Deficiency': 0,
        'Thyroid Disorder': 0
    };

    const symptomMap = {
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
    };

    symptoms.forEach(symptom => {
        if (symptomMap[symptom]) {
            symptomMap[symptom].forEach(condition => {
                conditionScores[condition]++;
            });
        }
    });

    // Display results
    const resultsDiv = document.getElementById('symptomResults');
    if (resultsDiv) {
        let html = '<h5 class="mt-4">Preliminary Assessment:</h5><ul class="list-group">';

        const sorted = Object.entries(conditionScores)
            .sort((a, b) => b[1] - a[1])
            .filter(([_, score]) => score > 0);

        if (sorted.length === 0) {
            html += '<li class="list-group-item">No specific conditions indicated. Consider a general health checkup.</li>';
        } else {
            sorted.forEach(([condition, score]) => {
                const percentage = Math.round((score / symptoms.length) * 100);
                html += `<li class="list-group-item">
                    <strong>${condition}</strong>: ${percentage}% match (${score} symptoms)
                </li>`;
            });
        }

        html += '</ul>';
        html += '<div class="alert alert-info mt-3">This is a preliminary assessment only. Please complete a full prediction for accurate results.</div>';
        html += '<a href="/predict" class="btn btn-primary mt-2">Proceed to Full Prediction</a>';

        resultsDiv.innerHTML = html;
    }
}

// ===========================
// Comparison Visualization
// ===========================

function visualizeComparison(biomarker, value, normalMin, normalMax, gender) {
    const container = document.getElementById(`comparison-${biomarker}`);
    if (!container) return;

    let status = 'normal';
    let percentage = 50;

    if (value < normalMin) {
        status = 'abnormal';
        percentage = (value / normalMin) * 40; // Scale to 0-40%
    } else if (value > normalMax) {
        status = 'abnormal';
        percentage = 60 + Math.min((value - normalMax) / normalMax * 40, 40); // Scale to 60-100%
    } else {
        status = 'normal';
        percentage = 40 + ((value - normalMin) / (normalMax - normalMin)) * 20; // Scale to 40-60%
    }

    const html = `
        <div class="comparison-bar">
            <div class="comparison-fill ${status}" style="width: ${percentage}%">
                ${value}
            </div>
        </div>
        <div class="d-flex justify-content-between text-sm text-muted">
            <span>Min: ${normalMin}</span>
            <span>Normal Range</span>
            <span>Max: ${normalMax}</span>
        </div>
    `;

    container.innerHTML = html;
}

// ===========================
// Initialize on Page Load
// ===========================

document.addEventListener('DOMContentLoaded', function () {
    // Initialize dark mode
    initDarkMode();

    // Add tooltips if on prediction page
    if (document.getElementById('age')) {
        addNormalRangeTooltips();
    }

    // Fade in animations
    document.querySelectorAll('.fade-in').forEach((el, index) => {
        el.style.animationDelay = `${index * 0.1}s`;
    });

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
});

// ===========================
// Utility Functions
// ===========================

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}
