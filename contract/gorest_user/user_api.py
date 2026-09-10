import os
from dotenv import load_dotenv
import requests
from assertpy import assert_that


load_dotenv()

class GorestUser():

    BASE_URL = os.getenv('URL')
    PATH = f'public/v2/users'

    def user_get(self, param = None, exp_status_code = 200):
        '''
                We get users all by the pass public/v2/users
                in the gorest site
                :param param: query parameter for reequsers
                :param exp_status_code: defult value 2000
                :return: response json
                '''
        response = requests.get(url=f'{self.BASE_URL}/{self.PATH}', params=param)
        print(response)
        assert_that(response.status_code, f'wrong status code: {response.status_code}').is_equal_to(exp_status_code)
        return response.json()

    def user_post(self,dict_validate,exp_status_code = 201):
        response = requests.post(url=f'{self.BASE_URL}/{self.PATH}',
                                 headers={
                                     "Authorization": "Bearer 228e13c630a35a91b4d0868ecfb80a6594c995e7bbe3d0c9a9bf479a126b1d3b"},
                                 data=dict_validate)
        assert_that(response.status_code, f'wrong status code: {response.status_code}').is_equal_to(exp_status_code)
        return response.json()

    def user_delete(self, user_id, exp_status_code=204):
        response = requests.delete(url=f'{self.BASE_URL}/{self.PATH}/{user_id}',
                                   headers={
                                     "Authorization": "Bearer 228e13c630a35a91b4d0868ecfb80a6594c995e7bbe3d0c9a9bf479a126b1d3b"})
        assert_that(response.status_code, f'wrong status code: {response.status_code}').is_equal_to(exp_status_code)
        return response.status_code
