from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
API_APP = ROOT / "apps" / "api" / "app"


def test_business_code_does_not_depend_on_openai_client() -> None:
    forbidden = ["OpenAIClient", "openai_client", "from openai import OpenAI"]
    allowed_parts = {
        str(API_APP / "tests" / "test_no_openai_client_dependency.py"),
    }
    offenders: list[str] = []
    for path in API_APP.rglob("*.py"):
        if "__pycache__" in path.parts or str(path) in allowed_parts:
            continue
        text = path.read_text(encoding="utf-8")
        for token in forbidden:
            if token in text:
                offenders.append(f"{path}: {token}")
    assert offenders == []


if __name__ == "__main__":
    test_business_code_does_not_depend_on_openai_client()
    print("No legacy OpenAIClient dependency found.")
