import sys
from unittest.mock import patch, MagicMock
import numpy as np
from fastapi.testclient import TestClient
def test_predict():
    sys.modules.pop('api', None)
    mock_model = MagicMock()
    mock_model.predict.return_value = np.array([np.log1p(123.45)])
    with patch('joblib.load', return_value=mock_model):
        import api
        client = TestClient(api.app)
        response = client.post('/predict', json={
            'latitude': 55,
            'longitude': 37,
            'accommodates': 2,
            'bathrooms': 1,
            'bedrooms': 1,
            'beds': 2,
            'minimum_nights': 3,
            'neighbourhood_cleansed': 'Center',
            'property_type': 'Apartment',
            'room_type': 'Entire home/ap',
        })
    assert response.status_code == 200