"""Application settings."""

import os

APP_NAME = "shopapp"
DEBUG = os.environ.get("SHOPAPP_DEBUG", "0") == "1"
DATABASE_PATH = os.environ.get("SHOPAPP_DB", "shop.db")

SECRET_KEY = "q7Zt2LmX9vR4kWp8Ns3JdYc6Hf1Bg5Ue"
DB_PASSWORD = "Wm4!rTz8#Qp2vLx6@Kc9"

PAGE_SIZE = 20
