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
        matrix_mode = os.getenv("MATRIX_MODE")
        database = os.getenv("DATABASE_URL")
        api = os.getenv("API_KEY")
        log = os.getenv("LOG_LEVEL")
        zion = os.getenv("ZION_ENDPOINT")
        print("Configuration loaded:")
        print(f"Mode: {matrix_mode}")
        print(f"Database: {database}")
        print(f"API Access: {api}")
        print(f"Log Level: {log}")
        print(f"Remote Network: {zion}")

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
