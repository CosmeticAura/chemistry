Kokoro voice files for the personal page.
voice.js and kokoro.web.js (patched: env.tf exposes the transformers env) are here.
Not copied (large, can be rebuilt): kk/ort.wasm and ort.mjs from @huggingface/transformers@3.5.1/dist, kk/onnx/m0..m5.txt = base64 of onnx-community/Kokoro-82M-v1.0-ONNX onnx/model_quantized.onnx split every 18,000,000 bytes, kk/voices/af_heart.txt = base64 of voices/af_heart.bin. All are live in artifact e4f189a7.
Now uses the GPU model: kk/gpu/f0..f9.txt = base64 of onnx/model_fp16.onnx split every 18,000,000 bytes (WebGPU only, no CPU fallback: 256 MiB page cap).
Dec 6: fp16 model gave static. Now kk/f32/p0..p9.txt = pack.py output of onnx/model.onnx (fp32 graph, weights stored as fp16, expanded in voice.js). Run: python3 pack.py model.onnx f32
