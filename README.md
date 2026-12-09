# Deepfake and AI-Generated Social Engineering

## Research Title

Deepfake and AI-Generated Social Engineering:
Detection Techniques, Human Risk Analysis,
and Organizational Defense Strategies

## Authors

- Bhim PunChhantyal
- Pasang Sherpa
- Nikesh Raut

**Institution:** LaGuardia Community College, CUNY  
Long Island City, New York, USA

## Research Overview

This research examines cybersecurity challenges associated
with deepfakes and AI-generated social engineering attacks.
The study explores detection techniques, human security risks,
and organizational defense strategies.

The experimental component evaluates the effectiveness and
limitations of rule-based phishing detection using a
controlled synthetic text dataset.

## Research Objectives

- Examine AI-generated social engineering threats.
- Evaluate rule-based phishing detection techniques.
- Identify limitations of keyword-based detection.
- Explore human risks associated with social engineering.
- Recommend organizational cybersecurity defense strategies.

## Experimental Environment

- Python
- Google Colaboratory
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Regular Expressions

## Experimental Dataset

The dataset consists of 30 text samples divided into
three categories.

| Category | Samples |
|---|---:|
| Legitimate | 10 |
| Traditional-Style Synthetic | 10 |
| Context-Rich Synthetic | 10 |
| Total | 30 |

Both suspicious categories contain AI-generated fictional
descriptions rather than actual phishing emails.

## Detection Methodology

The rule-based detection method evaluates six predefined
security indicators:

1. Urgency
2. Sensitive information
3. Financial requests
4. Account warnings
5. Verification bypass
6. Suspicious link requests

Each matched indicator contributes one point to the risk
score. Samples with a score of two or greater are classified
as suspicious.

## Experimental Results

| Performance Metric | Result |
|---|---:|
| Accuracy | 53.33% |
| Precision | 100.00% |
| Recall | 30.00% |
| F1-Score | 46.15% |

### Confusion Matrix

| Classification | Count |
|---|---:|
| True Negatives | 10 |
| False Positives | 0 |
| False Negatives | 14 |
| True Positives | 6 |

### Category-Based Results

| Category | Accuracy |
|---|---:|
| Legitimate | 100% |
| Traditional-Style Synthetic | 10% |
| Context-Rich Synthetic | 50% |

The results demonstrate the limitations of relying solely
on predefined keywords for phishing detection.

## Repository Contents

| File | Description |
|---|---|
| AI_Phishing_Detection_Experiment.ipynb | Python experimental notebook |
| phishing_dataset.csv | Experimental dataset |
| classification_results.csv | Individual classification results |
| performance_results.csv | Overall performance metrics |
| category_results.csv | Category-based classification results |
| performance_metrics.pdf | Performance metrics visualization |
| confusion_matrix.pdf | Confusion matrix visualization |
| category_comparison.pdf | Category accuracy visualization |

## Research Visualizations

- [Performance Metrics](performance_metrics.pdf)
- [Confusion Matrix](confusion_matrix.pdf)
- [Category Comparison](category_comparison.pdf)

## Reproducing the Experiment

1. Download the experimental notebook.
2. Open the notebook in Google Colaboratory.
3. Run all code cells in sequential order.
4. Review the classification results and performance metrics.
5. Examine the generated CSV and PDF outputs.

## Ethical Considerations

This research was conducted for educational and defensive
cybersecurity purposes. No real individuals, organizations,
personal information, or sensitive credentials were used
in the experimental samples.

## Limitations

The experiment uses a small synthetic dataset and a
keyword-based detection method. It does not directly
evaluate real-world phishing emails, AI authorship,
human susceptibility, or audio and video deepfakes.

## Future Work

Future research may include larger datasets, machine
learning, natural language processing, multimodal
deepfake detection, and human risk evaluation.

## Research Status

- Experimental implementation: Completed
- Data analysis: Completed
- Research manuscript: Draft under review
- Final publication: Pending

## Acknowledgments

LaGuardia Community College, City University of New York
(CUNY).

## Disclaimer

This repository is intended exclusively for academic,
educational, and defensive cybersecurity research.

## Organizational Defense Recommendations

Organizations should use multiple security controls to reduce the risk of AI-generated social engineering attacks. Employee security awareness training should teach users that professional-looking emails, familiar voices, and realistic video are not always proof of identity.

Sensitive requests, such as financial transfers, password changes, or access to confidential information, should be independently verified through a trusted communication channel. Multi-factor authentication can help protect accounts when passwords are compromised. Organizations should also use dual approval for sensitive transactions and establish clear procedures for reporting suspicious messages, calls, or videos.

Technical detection tools are useful, but they should be combined with human verification, employee awareness, and organizational security policies.

## Practical Security Recommendations

Based on the research findings, organizations should consider the following security practices:

- Implement phishing-resistant multi-factor authentication (MFA) to strengthen account security.
- Conduct regular employee training on AI-generated phishing and deepfake threats.
- Verify unusual financial requests through a separate, trusted communication channel.
- Require approval from multiple authorized employees for sensitive financial transactions.
- Combine machine learning detection with traditional rule-based security tools.
- Establish a clear incident reporting system for suspicious emails, phone calls, and video communications.
- Regularly update detection systems using recent and diverse threat datasets.
- Conduct authorized security awareness exercises to evaluate employee preparedness.

These recommendations emphasize the importance of combining technology, human awareness, and organizational policies to reduce cybersecurity risks.

## Human Risk Analysis

AI-generated social engineering creates significant human security risks because attackers can exploit trust, urgency, fear, and authority to influence users' decisions. Deepfake audio and video can increase this risk by imitating familiar voices and appearances, while AI-generated phishing messages may use professional and convincing language.

Employees should not assume that a familiar voice, realistic video, or well-written message proves a person's identity. Suspicious requests involving passwords, financial transactions, confidential information, or account access should be independently verified before any action is taken.

Human judgment remains an important part of cybersecurity. Organizations should therefore combine technical detection systems with security awareness training and clear verification procedures.
## Revised Experimental Evaluation

The original synthetic phishing experiment was extended
using real-world email datasets and a machine learning
baseline.

### Dataset Preparation

- Sources: Nazario and SpamAssassin
- Total selected emails: 2,000
- Legitimate emails: 1,000
- Phishing emails: 1,000
- Training dataset: 1,600 emails (80%)
- Testing dataset: 400 emails (20%)
- Random seed: 42

### Detection Methods

1. Original rule-based detection
2. Improved rule-based detection
3. TF-IDF with Logistic Regression

### Final Testing Results

| Model | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Original Rules | 73.50% | 86.15% | 56.00% | 67.88% |
| Improved Rules | 75.25% | 86.86% | 59.50% | 70.62% |
| TF-IDF + Logistic Regression | 98.75% | 99.49% | 98.00% | 98.74% |

### Performance Comparison

![Model Comparison](revised_experiment/final_model_comparison.png)

### Research Findings

The improved rules demonstrated better detection
performance than the original rules. Logistic regression
achieved the highest performance on the selected
test dataset.

## Comparative Analysis of Detection Methods

The experimental results show that machine learning performed better than traditional rule-based detection on the selected email dataset. The original rule-based method achieved an accuracy of 73.50%, while the improved rule-based method increased accuracy to 75.25%. Although the improved rules provided better results, they still failed to detect a significant number of phishing emails.

The TF-IDF and Logistic Regression model achieved an accuracy of 98.75% and a recall of 98.00%. Compared to the original rule-based method, the machine learning model improved accuracy by 25.25 percentage points and recall by 42 percentage points.

Rule-based detection is useful because it is simple, explainable, and easy to implement. However, it depends on predefined keywords and patterns. Machine learning can identify more complex textual patterns, although its performance depends on the quality and diversity of the training dataset.

These findings suggest that combining rule-based detection, machine learning, employee awareness, and independent verification may provide a stronger defense against social engineering attacks.

However, the high performance achieved in this experiment does not guarantee similar results against modern AI-generated phishing or deepfake attacks. Further testing with independent and more recent datasets is necessary.

### Limitations

The experiment uses historical email datasets and
does not directly evaluate audio or video deepfakes.
Dataset source differences may influence classification
performance. Further independent validation is needed
before applying the model in real-world environments.
## Reproducing the Revised Experiment

### Required Software

- Python 3
- pandas
- numpy
- scikit-learn
- matplotlib

### Dataset Sources

https://github.com/rokibulroni/Phishing-Email-Dataset

The raw email datasets are excluded from this repository.
Download the Nazario and SpamAssassin datasets separately.

The experiment uses a balanced dataset of 2,000 emails
with an 80/20 stratified split and random seed 42.

### Running the Experiment

After downloading the raw datasets into
revised_experiment/data/, execute:

    python revised_experiment/prepare_dataset.py
    python revised_experiment/evaluate_rules.py
    python revised_experiment/evaluate_test.py
    python revised_experiment/ml_baseline.py
    python revised_experiment/final_comparison.py

The scripts generate evaluation metrics, comparison
tables, and performance graphs.

### Ethical Considerations

This research is conducted for academic and defensive
cybersecurity purposes. No phishing messages were sent
to real users during the experiment.
