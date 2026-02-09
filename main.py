import os
from dotenv import load_dotenv
from utils import avito


def get_account_info():
    load_dotenv()

    client_id = os.getenv("AVITO_CLIENT_ID", "").strip()
    client_secret = os.getenv("AVITO_CLIENT_SECRET", "").strip()
    x_source = os.getenv("AVITO_X_SOURCE", "").strip()

    if not client_id or not client_secret:
        raise RuntimeError("Missing AVITO_CLIENT_ID or AVITO_CLIENT_SECRET in environment")

    access_token = avito.get_avito_access_token(client_id, client_secret)
    account_id = avito.get_avito_account_info(access_token)["id"]

    print(avito.get_wallet(account_id, access_token, x_source))


if __name__ == "__main__":
    get_account_info()
