import os
import ssl
import xmlrpc.client
from dotenv import load_dotenv

load_dotenv()  # busca el .env junto al script y carga sus variables

URL = os.environ["ODOO_URL"]
DB = os.environ["ODOO_DB"]
USUARIO = os.environ["ODOO_USER"]
CLAVE = os.environ["ODOO_KEY"]

contexto = ssl._create_unverified_context()  # solo ambiente de pruebas
common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common", context=contexto)

uid = common.authenticate(DB, USUARIO, CLAVE, {})
print("UID:", uid)