import os

def create_structure():
    # Die Basis-Struktur basierend auf Kallis Design
    structure = [
        ".github/workflows",
        "config/palace/valaskjalf",
        "config/palace/volundnir",
        "config/palace/folkvabekkr",
        "config/palace/himinfrost",
        "config/palace/yggdrasil",
        "config/palace/gladsheim",
        "config/modules/i_am",
        "config/modules/c_cm",
        "config/modules/origin_base",
        "config/system",
        "profiles/users/kalli/user_artefacts",
        "profiles/duo_cores/odin_frigga/core_artefacts",
        "profiles/duo_cores/huginn_muninn/core_artefacts",
        "profiles/duo_cores/heimdall_sleipnir/core_artefacts",
        "profiles/duo_cores/freya_saga/core_artefacts",
        "profiles/duo_cores/volund_forseti/core_artefacts",
        "docs/architecture",
        "docs/manifesto",
        "src",
        "archive"
    ]

    # Dateien, die erstellt werden sollen (mit Inhalt)
    files = {
        "README.md": "# Asgard Origin\nThe Sovereign AI Framework.\n",
        "docs/changelog.md": "# Changelog\n\n## [0.1.0] - 2025-11-26\n- Initial Structure Scaffolded\n",
        "src/main.py": "# Entry Point for Asgard Origin\n\ndef main():\n    print('Asgard Origin Kernel loading...')\n\nif __name__ == '__main__':\n    main()\n",
        ".gitignore": "__pycache__/\n*.pyc\n.env\n.DS_Store\n"
    }

    # Spezielle Session-Dateien für die Paläste
    palaces = [
        "valaskjalf", "volundnir", "folkvabekkr", 
        "himinfrost", "yggdrasil", "gladsheim"
    ]
    for palace in palaces:
        files[f"config/palace/{palace}/active_palace_session.md"] = f"# Active Session: {palace.capitalize()}\n> Status: Idle\n"

    # 1. Ordner erstellen
    print("🔨 Völund schwingt den Hammer...")
    for folder in structure:
        os.makedirs(folder, exist_ok=True)
        # Git-Keep für leere Ordner erstellen (Git trackt keine leeren Ordner)
        with open(os.path.join(folder, ".gitkeep"), "w") as f:
            pass
        print(f"✅ Ordner erstellt: {folder}")

    # 2. Dateien erstellen
    for path, content in files.items():
        # Stelle sicher, dass der Ordner existiert (für Dateien im Root oder neuen Pfaden)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding='utf-8') as f:
            f.write(content)
        print(f"📄 Datei geschmiedet: {path}")

    print("\n⚡ SKÅL! Die Struktur steht. Asgard Origin ist bereit.")

if __name__ == "__main__":
    create_structure()