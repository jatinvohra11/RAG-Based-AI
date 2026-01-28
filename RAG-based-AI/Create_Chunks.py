import whisper
import json
import os

# Load model
model = whisper.load_model("large-v2")

audios = os.listdir("audios")

os.makedirs("jsons", exist_ok=True)

for audio in audios:
    if not audio.endswith(".mp3"):
        continue

    print(audio)

    number = audio  # tum jaise rakhna chahte ho

    result = model.transcribe(
        audio=f"audios/{audio}",
        language="hi",
        task="translate"
    )

    # Print full output (tumhara output)
    print(result["text"])

    # Create chunks
    chunks = []
    for segment in result["segments"]:
        chunks.append({
            "number": number,
            "start": segment["start"],
            "end": segment["end"],
            "text": segment["text"].strip()
        })

    # Save JSON
    with open(f"jsons/{audio}.json", "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)

    print(f"Saved jsons/{audio}.json\n")
