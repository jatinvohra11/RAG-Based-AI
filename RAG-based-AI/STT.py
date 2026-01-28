import whisper
import json
import os

model = whisper.load_model("large-v2")

result = model.transcribe(audio = "audios/g11_c01_ApplyLipstick.mp3",
                          language="hi",
                          task="translate")
print(result["text"])

# Chunk-wise 
chunks = []
for segment in result["segments"]:
    chunk = {
        "start": segment["start"],
        "end": segment["end"],
        "text": segment["text"].strip()
    }
    chunks.append(chunk)

print("\n-----CHUNKS-----\n")
for c in chunks:
    print(c)

#  3. Save chunks to JSON
os.makedirs("transcripts", exist_ok=True)

output_file = "OutPut.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

print(f"\n✅ Chunks saved to {output_file}")