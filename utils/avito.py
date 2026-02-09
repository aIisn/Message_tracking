import requests


def get_avito_access_token(client_id: str, client_secret: str) -> str:
    r = requests.post(
        "https://api.avito.ru/token/",
        data={
            "grant_type": "client_credentials",
            "client_id": client_id,
            "client_secret": client_secret,
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["access_token"]


def get_avito_account_info(access_token: str) -> dict:
    r = requests.get(
        "https://api.avito.ru/core/v1/accounts/self",
        headers={"Authorization": f"Bearer {access_token}", "Accept": "application/json"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def get_wallet(account_id: int | str, access_token: str, x_source: str = "") -> dict:
    wallet = requests.get(
        f"https://api.avito.ru/core/v1/accounts/{account_id}/balance/",
        headers={"Authorization": f"Bearer {access_token}", "Accept": "application/json"},
        timeout=30,
    )
    wallet.raise_for_status()

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json",
        "Content-Type": "application/json",
    }
    if x_source:
        headers["X-Source"] = x_source

    balance = requests.post(
        "https://api.avito.ru/cpa/v3/balanceInfo",
        headers=headers,
        json={},
        timeout=30,
    )
    balance.raise_for_status()

    wallet_json = wallet.json()
    balance_json = balance.json()

    return {
        "wallet": {
            "balance": balance_json.get("balance", 0) / 100,
            "wallet": wallet_json.get("real", 0),
            "bonus": wallet_json.get("bonus", 0),
        }
    }
