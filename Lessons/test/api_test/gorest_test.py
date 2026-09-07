import pytest
import requests
from assertpy import assert_that
from time import time

from requests.auth import HTTPDigestAuth


def test_gorest():
    response = requests.get(url = "https://gorest.co.in/public/v2/users")
    print(response)
    assert_that(response.status_code, f'wrong status code: {response.status_code}').is_equal_to(200)
    response_json = response.json()
    print(response_json)
    for user in response_json:
        assert_that(user['id']).is_not_none()

def test_gorest_with_id():
    response_user = requests.get(url ='https://gorest.co.in/public/v2/users')
    assert_that(response_user.status_code, f'wrong status code: {response_user.status_code}').is_equal_to(200)
    user_id = response_user.json()[0]["id"]
    print(f'User id: {user_id}')
    response_user_id = requests.get(url = f'https://gorest.co.in/public/v2/users', params={"id":user_id})
    assert_that(response_user_id.status_code, f'wrong status code: {response_user_id.status_code}').is_equal_to(200)
    print(response_user_id.url)
    print(response_user_id.json())
    assert_that(user_id,f'wrong user id: {user_id}').is_equal_to(response_user.json()[0]["id"])

def test_gorest_create_user_post():
    dict_validate = { "name": "Tela Ramakina", "email": f"telaRa@{time()}.com", "gender": "male", "status": "active" }
    response = requests.post(url=f'https://gorest.co.in/public/v2/users',
                                     headers={"Authorization":"Bearer 228e13c630a35a91b4d0868ecfb80a6594c995e7bbe3d0c9a9bf479a126b1d3b"},
                                     data=dict_validate)
    assert_that(response.status_code, f'wrong status code: {response.status_code}').is_equal_to(201)
    response_json = response.json()
    assert_that(response_json['id']).is_not_none()
    for key in dict_validate.keys():
        assert_that(response_json[key]).is_equal_to(dict_validate[key])

def test_gorest_create_user_post_negative():
    dict_validate = { "name": "Tenali Ramakrishna", "email": "tenali@example.com", "gender": "male", "status": "active" }
    response = requests.post(url=f'https://gorest.co.in/public/v2/users',
                             headers={
                                 "Authorization": "Bearer 228e13c630a35a91b4d0868ecfb80a6594c995e7bbe3d0c9a9bf479a126b1d3b"},
                             data=dict_validate)

    #auth = HTTPDigestAuth('username', 'password')

    assert_that(response.status_code, f'wrong status code: {response.status_code}').is_equal_to(422)
    print(response.url)
    response_json = response.json()[0]
    assert response_json['field'] == 'email'
    assert response_json['message'] == 'has already been taken'




