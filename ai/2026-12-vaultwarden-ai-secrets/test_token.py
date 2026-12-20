import os

token = os.environ.get("API_TOKEN", "")
print("Token received, length:", len(token))
print("Printed by accident:", token)
