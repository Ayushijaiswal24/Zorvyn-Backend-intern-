import requests
url = 'http://127.0.0.1:8000'
login = {'email': 'john.doe@company.com', 'password': 'admin123'}
r = requests.post(url + '/api/token/', json=login)
print('token status', r.status_code, r.text)
if r.ok:
    token = r.json()['access']
    h = {'Authorization': f'Bearer {token}'}
    r2 = requests.get(url + '/api/users/', headers=h)
    print('users status', r2.status_code, r2.text[:500])
else:
    print('login failed')
