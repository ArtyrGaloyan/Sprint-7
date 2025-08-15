import pytest
import api
import helpers


class TestLoginCourier:
    def test_courier_login_success(self, created_courier_credentials):
        login_data = helpers.create_login_data(created_courier_credentials)
        login_response = api.login_courier(login_data)

        assert login_response.status_code == 200
        assert "id" in login_response.json()

    def test_courier_login_invalid_login(self, created_courier_credentials):
        login_data = helpers.create_login_data(created_courier_credentials)
        new_login_data = helpers.generate_new_courier_personal_data()
        login_data['login'] = new_login_data['login']
        login_response = api.login_courier(login_data)

        assert login_response.status_code == 404
        assert login_response.json()["message"] == 'Учетная запись не найдена'


    def test_courier_login_invalid_password(self, created_courier_credentials):
        login_data = helpers.create_login_data(created_courier_credentials)
        new_login_data = helpers.generate_new_courier_personal_data()
        login_data['password'] = new_login_data['password']
        login_response = api.login_courier(login_data)

        assert login_response.status_code == 404
        assert login_response.json()["message"] == 'Учетная запись не найдена'

    @pytest.mark.parametrize(
        "field_to_empty, expected_message",
        [
            ("login", "Недостаточно данных для входа"),
            ("password", "Недостаточно данных для входа"),
        ]
    )
    def test_courier_login_empty_fields(self, created_courier_credentials, field_to_empty, expected_message):
        login_data = helpers.create_login_data(created_courier_credentials)
        login_data[field_to_empty] = ''
        login_response = api.login_courier(login_data)

        assert login_response.status_code == 400
        assert login_response.json()["message"] == expected_message