from pages.import_api import ImportAPI
import logging

logging.basicConfig(level=logging.INFO)

BASE_URL = "https://api.test.worldsys.ar"
TOKEN = "Bearer xxx"

def test_import_happy_path():
    client = ImportAPI(BASE_URL, TOKEN)
    person_id = 111  # PersonId válido

    response = client.import_person(person_id)

    # Validaciones principales
    assert response is not None
    assert response.status_code == 200

    # ✅ Print y logging para claridad del resultado
    print(f"[✅] Happy path OK - Status: {response.status_code}")
    logging.info(f"Happy path response: {response.status_code}")

    # ✅ Validación del contenido del JSON (si aplica)
    try:
        json_data = response.json()
        assert isinstance(json_data, dict)
        print(f"[📦] Respuesta JSON:", json_data)
        logging.info(f"Response JSON content: {json_data}")

        # si supiera la estructura del JSON 
        # assert "message" in json_data
        # assert json_data["message"] == "Import successful"
    except Exception:
        print("[⚠️] La respuesta no es JSON válido.")
