"""Optional local English-to-Mongolian CTranslate2 backend.
Requires a compatible encoder-decoder model and matching SentencePiece files.
No model is downloaded automatically.
"""
from pathlib import Path
import threading
import os

class MongolianCT2Translator:
    def __init__(self, model_dir):
        import ctranslate2
        import sentencepiece as spm
        root = Path(model_dir)
        for filename in ("model.bin", "config.json", "source.model", "target.model"):
            if not (root / filename).is_file():
                raise FileNotFoundError(f"Загварын файл дутуу: {filename}")
        device = os.environ.get("RAINY_CT2_DEVICE", "cpu")
        if device not in ("cpu", "cuda"):
            raise ValueError("CPU эсвэл CUDA сонгоно уу.")
        precision = os.environ.get("RAINY_CT2_PRECISION", "float16" if device == "cuda" else "int8")
        if precision not in ctranslate2.get_supported_compute_types(device):
            raise ValueError(f"Төхөөрөмж {precision} горим дэмжихгүй.")
        self.source = spm.SentencePieceProcessor(model_file=str(root / "source.model"))
        self.target = spm.SentencePieceProcessor(model_file=str(root / "target.model"))
        self.engine = ctranslate2.Translator(str(root), device=device, compute_type=precision)
        self.lock = threading.Lock()

    def translate(self, text, source, context=(), on_partial=None, names=()):
        if source != "en":
            raise ValueError("Энэ загвар зөвхөн англи хэлнээс орчуулна.")
        if not text.strip():
            return ""
        lines = text.splitlines()
        tokens = [self.source.encode(line, out_type=str) for line in lines]
        with self.lock:
            results = self.engine.translate_batch(tokens, beam_size=2, max_decoding_length=256)
        output = "\n".join(self.target.decode(r.hypotheses[0]) for r in results)
        if on_partial:
            on_partial(output)
        return output
