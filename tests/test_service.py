import pytest
import requests

import source.service as service
import unittest.mock as mock


@mock.patch("source.service.get_user_from_db")
def test_get_user_from_db(mock_get_user_from_db):
    mock_get_user_from_db.return_value ="mocked alice"
    user_name=service.get_user_from_db(1)
    assert user_name=="mocked alice"




@mock.patch("requests.get")
def test_get_users(mock_get):
    mock_res=mock.Mock()
    mock_res.status_code= 200
    mock_res.json.return_value={"id":1, "name": "John Doe"}
    mock_get.return_value=mock_res
    data=service.get_users()
    assert data =={"id":1, "name": "John Doe"}


@mock.patch("requests.get")
def test_get_users_error(mock_get):
    mock_res=mock.Mock()
    mock_res.status_code=400
    mock_get.return_value=mock_res
    with pytest.raises(requests.HTTPError):
        service.get_users()
