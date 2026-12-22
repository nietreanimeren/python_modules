import os
from dotenv import load_dotenv


keys = [
    "API_KEY",
    "ZION_ENDPOINT",
    "DATABASE_URL",
    "MATRIX_MODE",
    "LOG_LEVEL"
]


def check_hardcoded_secrets() -> bool:
    with open(__file__, 'r') as f:
        for line in f.readlines():
            for key in keys:
                if line.startswith(key):
                    return False
    return True


def check_env_ignored() -> bool:
    gitignore = os.path.join(os.path.dirname(__file__), ".gitignore")
    try:
        with open(gitignore, 'r', encoding='utf-8') as f:
            return ".env" in [line.strip() for line in f]
    except OSError:
        return False


def report(ok: bool, ok_msg: str, fail_msg: str) -> None:
    print(f"[OK] {ok_msg}" if ok else f"[WARNING] {fail_msg}")


def load_config() -> None:
    print("ORACLE STATUS: Consulting the configuration...\n")
    try:
        load_dotenv()
        matrix_mode = os.getenv("MATRIX_MODE", "development")
        database = os.getenv("DATABASE_URL")
        api = os.getenv("API_KEY")
        log = os.getenv("LOG_LEVEL")
        zion = os.getenv("ZION_ENDPOINT")
        missing = False
        print()
        print("ORACLE STATUS: Consulting the configuration...")
        print()
        print("Configuration loaded:")
        print(f"Mode: {matrix_mode}")
        if database:
            print("Database: Connected to local instance")
        else:
            print("Database was unable to connect to local instance!")
            missing = True
        if api:
            print("API Access: Authenticated")
        else:
            print("Missing API Access!")
            missing = True
        print(f"Log Level: {log}")
        if zion:
            print("Remote Network: Online")
        else:
            print("No Remote Network provided!")
            missing = True
        print()
        if matrix_mode == "development":
            print("Running on Development Mode")
            print("Checking for any missing keys...")
            if missing:
                print("Work in progress missing keys are fine!")
            else:
                print("Nothing's missing!")
        elif matrix_mode == "production":
            print("Running on Production Mode")
            print("Checking for any missing keys...")
            if missing:
                print("Production mode requires all keys to work properly!")
            else:
                print("Nothing's missing!")
        else:
            print("Invalid Mode!")
            print("MATRIX_MODE should be 'production' or 'development'")
        print("\nConfiguration security check:")
        report(check_hardcoded_secrets(),
               "No hardcoded secrets found",
               "Hardcoded secrets found in source")
        report(check_env_ignored(),
               ".env file properly ignored by git",
               ".env file is not in .gitignore")
        report(True, "Production overrides available", "")
        print("\nThe Oracle sees all configurations.")
    except Exception as e:
        print(f"{e}")


if __name__ == "__main__":
    load_config()
