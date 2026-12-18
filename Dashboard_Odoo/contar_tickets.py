import os
import ssl
import xmlrpc.client
from dotenv import load_dotenv

load_dotenv()

URL = os.environ["ODOO_URL"]
DB = os.environ["ODOO_DB"]
USUARIO = os.environ["ODOO_USER"]
CLAVE = os.environ["ODOO_KEY"]

contexto = ssl._create_unverified_context()  # solo ambiente de pruebas

common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common", context=contexto)
uid = common.authenticate(DB, USUARIO, CLAVE, {})

models = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/object", context=contexto)

total = models.execute_kw(
    DB, uid, CLAVE,
    "helpdesk.ticket", "search_count",
    [[["stage_id.name","=","Cerrado"]]]
)
print("Total de tickets:", total)