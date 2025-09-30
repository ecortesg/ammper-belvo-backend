import requests
from requests.auth import HTTPBasicAuth
from django.conf import settings


BASE_URL = "https://sandbox.belvo.com"
BELVO_ID = settings.BELVO_ID
BELVO_PASSWORD = settings.BELVO_PASSWORD


def get_institutions():
    resp = requests.get(
        f"{BASE_URL}/api/institutions/",
        auth=HTTPBasicAuth(BELVO_ID, BELVO_PASSWORD),
    )
    return resp.json()

def get_institution(institution_id):
    resp = requests.get(
        f"{BASE_URL}/api/institutions/{institution_id}",
        auth=HTTPBasicAuth(BELVO_ID, BELVO_PASSWORD),
    )
    return resp.json()

def get_links():
    resp = requests.get(
        f"{BASE_URL}/api/links/",
        auth=HTTPBasicAuth(BELVO_ID, BELVO_PASSWORD),
    )
    return resp.json()


def get_accounts(institution_name, link_id):
    resp = requests.get(
        f"{BASE_URL}/api/accounts/?institution={institution_name}&link={link_id}",
        auth=HTTPBasicAuth(BELVO_ID, BELVO_PASSWORD),
    )
    print(resp)
    return resp.json()


def get_account(account_id):
    resp = requests.get(
        f"{BASE_URL}/api/accounts/{account_id}",
        auth=HTTPBasicAuth(BELVO_ID, BELVO_PASSWORD),
    )
    return resp.json()


def get_transactions(account_id, link_id):
    resp = requests.get(
        f"{BASE_URL}/api/transactions/?account={account_id}&link={link_id}&page_size=1000",
        auth=HTTPBasicAuth(BELVO_ID, BELVO_PASSWORD),
    )
    return resp.json()