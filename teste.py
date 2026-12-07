import requests

headers= {
    "Authorization" : "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwiZXhwIjoxNzk1NTM1MjkxfQ.WcU-UVrBKhZ7XZPO_cPG7tPeWsbXSOc0IK4sG0jF0EI"
}

requisicao = requests.get("http://127.0.0.1:8000/auth/refresh", headers = headers)
print(requisicao)
print(requisicao.json())