import ssl
import xmlrpc.client

URL = "https://dev-vise.avancyserp.com"  # reemplace por la URL de su ambiente de pruebas


contexto = ssl._create_unverified_context()
common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common", context=contexto)
print(common.version())

$env:ODOO_URL = "https://dev-vise.avancyserp.com"
$env:ODOO_DB = "dev-vise"
$env:ODOO_USER = "analistadatos2@vise.com.co"
$env:ODOO_KEY = ""