#Добавляем импорт requests
import requests
#Создаём класс CourierAPIClient
class CourierAPIClient:
#Создаём конструктор __init__
  def __init__(self, base_url: str, auth_token: str):
    self.base_url = base_url
    self.auth_token = auth_token
#Создаём приватный метод _get_auth_header(возвращает заголовок авторизации)
  def _get_auth_header(self):
    if not self.auth_token:
      raise ValueError("AUTH_TOKEN не задан")
    return {"Authorization": f"Bearer {self.auth_token}"}
#Создаём метод get_courier_by_id (получает курьера по ID)
  def get_courier_by_id(self, courier_id: int):
    url = f"{self.base_url}/couriers/{courier_id}"
    headers = self._get_auth_header()
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()
#Создаём метод create_courier (создаёт нового курьера)
  def create_courier(self, data: dict):
    url = f"{self.base_url}/couriers"
    headers = self._get_auth_header()
    headers["Content-Type"] = "application/json"
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()
#Создаём метод delete_courier (удаляет курьера)
  def delete_courier(self, courier_id: int):
    url = f"{self.base_url}/couriers/{courier_id}"
    headers = self._get_auth_header()
    response = requests.delete(url, headers=headers)
    response.raise_for_status()
    return response.json()  