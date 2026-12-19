# INTE41043_008 – Student Result Predictor

**Live app:** (https://inte41043008-du7vfcpryqh69z5jdbybss.streamlit.app/)

## Model
scikit-learn pipeline: ColumnTransformer (median imputation + scaling for
numeric; most-frequent imputation + one-hot for categorical) followed by
Logistic Regression. Split: 80/20, stratified, random_state=42.

## Test set metrics
| Metric | Value |
|---|---|
| Accuracy | ... |
| F1-score | ... |
| ROC-AUC | ... |

Confusion matrix: [[38, 34], [15, 153]]

## AI use disclosure
Used an AI assistant (Claude): Yes

**Prompt 1:** "<your actual prompt>"
**What I changed/checked:** <what you really did>

**Prompt 2:** "<your actual prompt>"
**What I changed/checked:** <what you really did>
