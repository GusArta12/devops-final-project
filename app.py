from pathlib import Path


def main():
    file_path = Path("data.txt")

    if not file_path.exists():
        print("Error: data.txt tidak ditemukan.")
        return

    content = file_path.read_text(encoding="utf-8")
    words = content.split()

    print(f"Jumlah kata: {len(words)}")


if __name__ == "__main__":
    main()
