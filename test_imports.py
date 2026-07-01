import sys
print("Testing imports...")
try:
    import fastapi
    print("FastAPI: OK")
except Exception as e:
    print(f"FastAPI: {e}")

try:
    import database.mongodb
    print("MongoDB client configuration: OK")
except Exception as e:
    print(f"MongoDB client configuration: {e}")

try:
    import database.redis
    print("Redis client configuration: OK")
except Exception as e:
    print(f"Redis client configuration: {e}")

try:
    import main
    print("Main app import: OK")
except Exception as e:
    print(f"Main app import: {e}")
