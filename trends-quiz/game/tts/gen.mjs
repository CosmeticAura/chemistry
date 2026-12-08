// Records every line in clips.json with Kokoro (af_heart) into outDir/<id>.mp3. Skips ones already made.
import { KokoroTTS } from "kokoro-js";
import fs from "node:fs";
import { execFileSync } from "node:child_process";
const [clipsPath, outDir] = process.argv.slice(2);
const clips = JSON.parse(fs.readFileSync(clipsPath, "utf8"));
fs.mkdirSync(outDir, { recursive: true });
const tts = await KokoroTTS.from_pretrained("onnx-community/Kokoro-82M-v1.0-ONNX", { dtype: "fp32", device: "cpu" });
let n = 0;
for (const [id, text] of Object.entries(clips)) {
  const mp3 = `${outDir}/${id}.mp3`;
  if (fs.existsSync(mp3)) continue;
  const wav = `${outDir}/${id}.wav`;
  const audio = await tts.generate(text, { voice: "af_heart", speed: 1.05 });
  await audio.save(wav);
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-b:a", "48k", mp3]);
  fs.unlinkSync(wav);
  if (++n % 20 === 0) console.log(n, "done");
}
console.log("finished", n, "new clips");
