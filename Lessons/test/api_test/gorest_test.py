import os

import pytest
import requests
from assertpy import assert_that
from time import time
from dotenv import load_dotenv

from contract.gorest_user.user_api import GorestUser

gorest_user = GorestUser()
load_dotenv()
BASE_URL = os.getenv('URL')



def test_gorest():
    response_json = gorest_user.user_get()
    assert_that(len(response_json)).is_not_none()
    print(response_json)
    for user in response_json:
        assert_that(user['id']).is_not_none()

def test_gorest_with_id():
    response_user = gorest_user.user_get()
    user_id = response_user[0]["id"]
    print(f'User id: {user_id}')
    response_user_id = gorest_user.user_get(param={"id" : user_id})
    print(response_user_id)
    assert_that(user_id,f'wrong user id: {user_id}').is_equal_to(response_user[0]["id"])

def test_gorest_create_user_post():
    dict_validate = { "name": "Tela Ramakina",
                      "email": f"telaRa@{time()}.com",
                      "gender": "male",
                      "status": "active" }
    response = gorest_user.user_post(dict_validate = dict_validate)

    assert_that(response['id']).is_not_none()
    for key in dict_validate.keys():
        assert_that(response[key]).is_equal_to(dict_validate[key])

# для негативних тестів POST PUT де підставляємо id юзера
# ' ` ~ - тільда перевірка на ін'єкцію
#  123548797946541321

def test_gorest_create_user_post_negative():
    dict_validate = { "name": "Tenali Ramakrishna",
                      "email": "tenali@example.com",
                      "gender": "male",
                      "status": "active" }
    response_json = gorest_user.user_post(dict_validate = dict_validate, exp_status_code = 422)[0]

    #auth = HTTPDigestAuth('username', 'password')

    assert response_json['field'] == 'email'
    assert response_json['message'] == 'has already been taken'

def test_gorest_delete_user():
    dict_validate = {"name": "Tela Ramakina",
                     "email": f"telaRa@{time()}.com",
                     "gender": "male",
                     "status": "active"}
    response = gorest_user.user_post(dict_validate=dict_validate)
    assert_that(response['id']).is_not_none()
    user_id = response["id"]
    print(user_id)
    response_delete = gorest_user.user_delete(user_id, exp_status_code=204)





