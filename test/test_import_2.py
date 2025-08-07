from pages.import_api import ImportAPI
import logging

logging.basicConfig(level=logging.INFO)

BASE_URL = "https://api.test.worldsys.ar"
TOKEN = "Bearer xxx"

def test_import_sad_path():
    client = ImportAPI(BASE_URL, TOKEN)
    person_id = "invalid_id"

    response = client.import_person(person_id)

    # Validaciones principales
    assert response is not None
    assert response.status_code in [400, 404, 422]

    # Print + log 
    print(f"[⚠️] Sad path OK - Status: {response.status_code} - Body: {response.text}")
    logging.warning(f"Sad path response: {response.status_code} - {response.text}")

    # Validación del contenido 
    try:
        json_body = response.json()
        assert isinstance(json_body, dict)
        print(f"[ℹ️] JSON devuelto:", json_body)
    except Exception:
        print("[ℹ️] La respuesta no es JSON válido.")
