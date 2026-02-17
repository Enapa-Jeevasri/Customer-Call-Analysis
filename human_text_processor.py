import os
import re

INPUT_FOLDER = "../human_text"
OUTPUT_FOLDER = "outputs"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def format_time(seconds):
    minutes = int(seconds // 60)
    seconds = int(seconds % 60)
    return f"{minutes:02d}:{seconds:02d}"


def process_text(file_path, output_path):
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    time_counter = 0
    time_step = 4  # assume each sentence = 4 seconds

    with open(output_path, "w", encoding="utf-8") as out:
        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Detect speaker
            match = re.match(r"(Agent|Customer)\s*:\s*(.*)", line, re.IGNORECASE)

            if match:
                speaker = match.group(1).capitalize()
                text = match.group(2)

                start = format_time(time_counter)
                end = format_time(time_counter + time_step)

                out.write(f"{speaker} [{start} - {end}]: {text}\n")

                time_counter += time_step


def process_all_files():
    for file in os.listdir(INPUT_FOLDER):
        if file.endswith(".txt"):
            input_path = os.path.join(INPUT_FOLDER, file)
            output_path = os.path.join(OUTPUT_FOLDER, file)

            print(f"Processing {file}...")
            process_text(input_path, output_path)
            print(f"Saved -> {output_path}")


if __name__ == "__main__":
    process_all_files()
