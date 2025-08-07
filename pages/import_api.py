import requests

class ImportAPI:
    def __init__(self, base_url, token):
        self.base_url = base_url
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"{token}"
        }

    def import_person(self, person_id):
        payload = [{"personId": person_id}]
        try:
            response = requests.post(f"{self.base_url}/import", json=payload, headers=self.headers)
            return response
        except requests.exceptions.RequestException as e:
            print(f"Error en la request: {e}")
            return None
