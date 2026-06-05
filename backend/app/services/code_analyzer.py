from pathlib import Path


LANGUAGES = {
    ".js": "JavaScript",
    ".jsx": "React",
    ".ts": "TypeScript",
    ".tsx": "React TypeScript",
    ".py": "Python",
    ".java": "Java",
    ".php": "PHP",
    ".dart": "Dart",
    ".go": "Go",
}


def analyze_tree(root: Path) -> dict:
    files = [p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts and p.stat().st_size < 500_000]
    package_files = [str(p.relative_to(root)) for p in files if p.name in {"package.json", "pyproject.toml", "requirements.txt", "Dockerfile", "docker-compose.yml"}]
    languages = sorted({LANGUAGES.get(p.suffix.lower()) for p in files if p.suffix.lower() in LANGUAGES})
    env_vars = []
    risks = []
    for path in files:
        if path.suffix.lower() not in LANGUAGES and path.name not in {".env.example", "Dockerfile"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if "process.env." in text or "os.environ" in text:
            env_vars.append(str(path.relative_to(root)))
        if ".env" in path.name and "example" not in path.name:
            risks.append({"file": str(path.relative_to(root)), "risk": "Possible secret-bearing env file committed"})
        if "eval(" in text or "innerHTML" in text:
            risks.append({"file": str(path.relative_to(root)), "risk": "Potential code injection/XSS sink"})
    return {
        "file_count": len(files),
        "languages": [language for language in languages if language],
        "framework_hints": package_files,
        "env_var_files": sorted(set(env_vars)),
        "security_risks": risks,
        "next_steps": ["Run dependency audit", "Generate code chunks", "Ask repo-specific bug or architecture question"],
    }

