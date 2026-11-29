
import random
from pathlib import Path
from datetime import datetime, timedelta

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

USERS = [
    "john@example.com",
    "sarah@company.com",
    "mike@test.com",
    "admin@internal.local",
    "customer.payments@example.org",
]

IPS = [
    "10.10.12.5",
    "172.16.4.22",
    "192.168.1.90",
    "10.0.0.45",
    "172.20.9.18",
]

TOKENS = [
    "sk_live_abc123",
    "ghp_123456789secret",
    "api-token-prod-xyz",
]

DATABASE_INCIDENTS = [
    ("ERROR", "auth-api", "Database connection timeout while connecting to postgres-prod.internal.local"),
    ("ERROR", "payment-api", "Connection pool exhausted for service payment-api"),
    ("CRITICAL", "checkout-service", "CRITICAL: PostgreSQL max connections reached"),
]

APPLICATION_INCIDENTS = [
    ("ERROR", "auth-api", "Failed login attempt"),
    ("ERROR", "payment-api", "Payment service returned 500 Internal Server Error"),
    ("ERROR", "nginx-gateway", "Nginx upstream timed out"),
    ("WARNING", "user-service", "User session expired"),
    ("WARNING", "user-service", "Cache miss for customer profile"),
    ("ERROR", "payment-api", "Background worker failed to process payment event"),
]

DEVOPS_INCIDENTS = [
    ("ERROR", "kubernetes", "Pod payment-api-7d8f9c restarted: CrashLoopBackOff"),
    ("CRITICAL", "kubernetes", "Container auth-api terminated with reason OOMKilled"),
    ("ERROR", "kubernetes", "Pod checkout-service failed: ImagePullBackOff"),
    ("ERROR", "kubelet", "Readiness probe failed for payment-api container"),
    ("ERROR", "kubelet", "Liveness probe failed: connection refused on port 8080"),
    ("WARNING", "worker-node", "Node memory pressure detected"),
    ("WARNING", "worker-node", "Node CPU utilization exceeded 90 percent"),
    ("ERROR", "docker-runtime", "Container failed to start: port is already allocated"),
    ("ERROR", "jenkins", "Jenkins pipeline failed during Docker image build"),
    ("ERROR", "jenkins", "Jenkins deployment stage failed: Kubernetes rollout timed out"),
]

NORMAL_SERVICES = [
    "auth-api",
    "payment-api",
    "checkout-service",
    "user-service",
    "nginx-gateway",
]

start_time = datetime.now() - timedelta(hours=2)


def main():
    raw_log_path = LOG_DIR / "raw_app.log"

    with raw_log_path.open("w", encoding="utf-8") as f:
        for i in range(50000):
            timestamp = start_time + timedelta(seconds=i)

            # Choose a scenario explicitly.
            scenario = random.choices(
                ["database", "application", "devops", "normal"],
                weights=[30, 25, 25, 20],
                k=1,
            )[0]

            if scenario == "database":
                level, service, message = random.choice(DATABASE_INCIDENTS)

            elif scenario == "application":
                level, service, message = random.choice(APPLICATION_INCIDENTS)

            elif scenario == "devops":
                level, service, message = random.choice(DEVOPS_INCIDENTS)

            else:
                service = random.choice(NORMAL_SERVICES)
                level = random.choices(
                    ["INFO", "WARNING"],
                    weights=[85, 15],
                    k=1,
                )[0]
                message = random.choice([
                    "Request processed successfully",
                    "Health check passed",
                    "User session validated",
                    "Background job completed",
                ])

            user = random.choice(USERS)
            ip = random.choice(IPS)
            token = random.choice(TOKENS)

            line = (
                f"{timestamp} {level} "
                f"service={service} "
                f"user={user} "
                f"ip={ip} "
                f"token={token} "
                f"request_id=req-{random.randint(10000, 99999)} "
                f"message='{message}'\n"
            )

            f.write(line)

    print(f"Generated {raw_log_path} with 50,000 log lines")


if __name__ == "__main__":
    main()
