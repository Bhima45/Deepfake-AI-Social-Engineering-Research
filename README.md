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

## Human Risk Analysis

AI-generated social engineering creates significant human security risks because attackers can exploit trust, urgency, fear, and authority to influence users' decisions. Deepfake audio and video can increase this risk by imitating familiar voices and appearances, while AI-generated phishing messages may use professional and convincing language.

Employees should not assume that a familiar voice, realistic video, or well-written message proves a person's identity. Suspicious requests involving passwords, financial transactions, confidential information, or account access should be independently verified before any action is taken.

Human judgment remains an important part of cybersecurity. Organizations should therefore combine technical detection systems with security awareness training and clear verification procedures.
