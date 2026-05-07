import requests
import sys


def verify():
    # Use the external Docker port (8005) and versioned API path (/api/v1/)
    base_url = "http://localhost:8005/api/v1"
    print("Verifying InfraLedgerEliteA2C Deployment...")

    # 1. Health Check (AllowAny endpoint)
    try:
        res = requests.get(f"{base_url}/core/health/", timeout=10)
        if res.status_code == 200:
            data = res.json()
            overall = data.get("overall_status", "unknown")
            print(f"✅ Health Check: OK (overall={overall})")
        else:
            print(f"❌ Health Check: Failed ({res.status_code})")
    except Exception as e:
        print(f"❌ Health Check: Error ({e})")

    # 2. API Access (requires auth — expect 401/403, NOT 404 or 500)
    try:
        res = requests.get(f"{base_url}/ssr/source-files/", timeout=10)
        if res.status_code in [200, 401, 403]:
            print("✅ API Access: OK (endpoint reachable)")
        else:
            print(f"❌ API Access: Failed ({res.status_code})")
    except Exception as e:
        print(f"❌ API Access: Error ({e})")

    # 3. Frontend Access
    try:
        res = requests.get("http://localhost:3005/", timeout=10)
        if res.status_code == 200:
            print("✅ Frontend: OK")
        else:
            print(f"❌ Frontend: Failed ({res.status_code})")
    except Exception as e:
        print(f"❌ Frontend: Error ({e})")


if __name__ == "__main__":
    verify()
