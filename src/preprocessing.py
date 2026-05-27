import pandas as pd
from sklearn.preprocessing import LabelEncoder

SURVEY_SCORE_COLUMNS = [
    'Inflight wifi service',
    'Departure/Arrival time convenient',
    'Ease of Online booking',
    'Gate location',
    'Food and drink',
    'Online boarding',
    'Seat comfort',
    'Inflight entertainment',
    'On-board service',
    'Leg room service',
    'Baggage handling',
    'Checkin service',
    'Inflight service',
    'Cleanliness',
]

CUSTOMER_CATEGORY_COLUMNS = [
    'Gender',
    'Customer Type',
    'Type of Travel',
    'Class',
]

TARGET_COLUMN = 'Satisfaction'
DROP_COLUMNS = ['Unnamed: 0', 'ID']


def build_model_input(data, scaler):
    """Prepare airline satisfaction survey data for model inference/training."""
    data = data.copy()

    for column in SURVEY_SCORE_COLUMNS:
        data[column] = pd.Categorical(data[column], categories=[0, 1, 2, 3, 4, 5])

    numeric_columns = data.select_dtypes(include=['number']).columns
    categorical_columns = data.select_dtypes(include=['object', 'category']).columns

    data[numeric_columns] = data[numeric_columns].fillna(data[numeric_columns].median())
    data[categorical_columns] = data[categorical_columns].fillna(data[categorical_columns].mode().iloc[0])

    data = data.drop(columns=[column for column in DROP_COLUMNS if column in data.columns])
    data[TARGET_COLUMN] = data[TARGET_COLUMN].map({
        'Satisfied': 1,
        'Neutral or Dissatisfied': 0,
    })

    for column in CUSTOMER_CATEGORY_COLUMNS:
        if column in data.columns:
            data[column] = LabelEncoder().fit_transform(data[column])

    data = pd.get_dummies(data, columns=SURVEY_SCORE_COLUMNS, drop_first=False, dtype=int)
    existing_category_columns = [column for column in CUSTOMER_CATEGORY_COLUMNS if column in data.columns]
    data = pd.get_dummies(data, columns=existing_category_columns, drop_first=True)

    x = data.drop(TARGET_COLUMN, axis=1)
    y = data[TARGET_COLUMN]

    return scaler.transform(x), y
