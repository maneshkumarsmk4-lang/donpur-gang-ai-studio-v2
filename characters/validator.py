
import json
from pathlib import Path

ROSTER_FILE = Path(__file__).parent / "roster.json"

EXPECTED_CHARACTERS = 13

def validate_roster():
    print("=" * 45)
    print("DONPUR GANG CHARACTER IDENTITY CHECK")
    print("=" * 45)

    if not ROSTER_FILE.exists():
        print("ERROR: roster.json not found!")
        return False

    with open(ROSTER_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    characters = data.get("characters", [])
    errors = []

    if data.get("identity_lock") is not True:
        errors.append("Identity lock is not enabled")

    names = [c.get("name") for c in characters]

    if len(names) != EXPECTED_CHARACTERS:
        errors.append("Expected 13 characters")

    if len(names) != len(set(names)):
        errors.append("Duplicate character names found")

    for character in characters:
        if not character.get("name"):
            errors.append("Character name missing")

        if not character.get("species"):
            errors.append(
                f"Species missing: {character.get('name', 'Unknown')}"
            )

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print("ERROR:", error)
        return False

    print("Characters:", len(characters))
    print("Identity Lock: ENABLED")
    print("Duplicate Check: PASSED")
    print("Required Fields: PASSED")
    print("VALIDATION SUCCESSFUL!")
    return True


if __name__ == "__main__":
    validate_roster()
  
