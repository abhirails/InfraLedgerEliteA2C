import os


def generate_index(root_dir, output_file):
    with open(output_file, "w") as f:
        f.write("# InfraLedger Elite A2C - Full Code Index\n")
        f.write(f"Generated on: {os.popen('date').read().strip()}\n\n")

        f.write("## Project Structure\n")
        f.write("```\n")

        # EXCLUDE these directories entirely
        exclude_dirs = {
            '.git', '__pycache__', 'venv', '.venv', 'node_modules',
            'dist', 'build', '.staging_uploads', 'media', 'data',
            '.idea', '.vscode', 'factories', 'code_index',
        }
        # EXCLUDE these files entirely
        exclude_files = {
            'db.sqlite3', 'db.sqlite3-journal',
            'FULLCODEINDEX.md', 'FULLCODEINDEX.md.new',
            'package-lock.json', '.DS_Store', 'Thumbs.db',
            'analytics.duckdb', 'result.json', 'AGENT.md',
            'generate_index.py', 'update_index.py',
        }
        # EXCLUDE these extensions
        exclude_extensions = {
            '.pyc', '.pyo', '.so', '.egg', '.duckdb', '.pid',
            '.sqlite3', '.log', '.coverage',
        }

        for root, dirs, files in os.walk(root_dir):
            # Filter out excluded directories IN-PLACE
            dirs[:] = [
                d for d in dirs
                if d not in exclude_dirs and not d.startswith('.')
            ]

            for file in sorted(files):
                if (file in exclude_files
                        or file.startswith('.')
                        or any(file.endswith(ext) for ext in exclude_extensions)):
                    continue

                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, root_dir)

                f.write(f"{rel_path}\n")

        f.write("```\n\n")

        f.write("## Source Code\n")

        for root, dirs, files in os.walk(root_dir):
            dirs[:] = [
                d for d in dirs
                if d not in exclude_dirs and not d.startswith('.')
            ]

            for file in sorted(files):
                if (file in exclude_files
                        or file.startswith('.')
                        or any(file.endswith(ext) for ext in exclude_extensions)):
                    continue

                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, root_dir)

                f.write(f"### File: ./{rel_path}\n")
                f.write("```\n")
                try:
                    with open(file_path, "r", encoding="utf-8", errors="replace") as sf:
                        content = sf.read()
                        # Truncate files over 500 lines to keep index manageable
                        lines = content.split("\n")
                        if len(lines) > 500:
                            f.write("\n".join(lines[:500]))
                            f.write(f"\n... [TRUNCATED: {len(lines)} total lines]\n")
                        else:
                            f.write(content)
                except Exception as e:
                    f.write(f"Error reading file: {e}\n")
                f.write("\n```\n\n")


if __name__ == "__main__":
    generate_index(".", "FULLCODEINDEX.md.new")
