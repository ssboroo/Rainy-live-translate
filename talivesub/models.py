"""Các lựa chọn cố định: chế độ dịch, ngôn ngữ, nhà cung cấp (giống bản Mac)."""
from dataclasses import dataclass, field
import time

APP_NAME = "RAINY LIVE TRANSLATE"
VERSION = "0.1.0"

MODES = {"ocr": "Дэлгэцийн бичвэр", "audio": "Дууны орчуулга"}

# mã: (tên hiển thị, tên trong prompt, mã whisper)
LANGUAGES = {
    "en": ("Англи", "English", "en"),
    "ja": ("Япон", "Japanese", "ja"),
    "zh-Hans": ("Хятад (хялбаршуулсан)", "Simplified Chinese", "zh"),
    "zh-Hant": ("Хятад (уламжлалт)", "Traditional Chinese", "zh"),
    "ko": ("Солонгос", "Korean", "ko"),
}

SAMPLE_LINES = {
    "en": "Hello! Are you ready for the next mission?",
    "ja": "こんにちは！次の任務の準備はできた？",
    "zh-Hans": "你好！准备好下一个任务了吗？",
    "zh-Hant": "你好！準備好下一個任務了嗎？",
    "ko": "안녕! 다음 임무 준비됐어?",
}

BACKENDS = {"local": "Дотоод загвар", "api": "API"}

# Xử lý phụ đề quét được: (tên, giải thích)
SUBTITLE_ACTIONS = {
    "translate": ("Монгол орчуулга", "Гадаад хэлний хадмалыг Монгол хэл рүү орчуулна."),
    "read": ("Хадмал унших", "Эх бичвэрийг орчуулалгүй унших горим. Монгол OCR болон хоолой шаардлагатай."),
    "auto": ("Автомат", "Хэлийг автоматаар ялгах горим; Монгол хэлний танилт хараахан бэлэн биш."),
}

# Bộ dịch local: (tên, địa chỉ mặc định, model mặc định, gợi ý)
LOCAL_PROVIDERS = {
    "builtin": ("Суурилуулсан загвар", "http://127.0.0.1:8089/v1", "local", []),
    "lmstudio": ("LM Studio", "http://localhost:1234/v1", "", ["gemma-3-4b-it-qat", "google/gemma-4-12b-qat"]),
    "ollama": ("Ollama", "http://localhost:11434/v1", "gemma3:4b", ["gemma3:4b", "qwen2.5:7b", "gemma3:12b"]),
}

API_PROVIDERS = {
    "anthropic": ("Anthropic (Claude)", "https://api.anthropic.com", "claude-opus-5-5",
                  ["claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5"]),
    "openai": ("OpenAI", "https://api.openai.com/v1", "gpt-5-mini", ["gpt-5-mini", "gpt-5-nano"]),
    "gemini": ("Google Gemini", "https://generativelanguage.googleapis.com/v1beta/openai", "gemini-2.5-flash",
               ["gemini-2.5-flash", "gemini-2.5-flash-lite"]),
    "deepseek": ("DeepSeek", "https://api.deepseek.com/v1", "deepseek-chat", ["deepseek-chat"]),
    "groq": ("Groq", "https://api.groq.com/openai/v1", "llama-3.3-70b-versatile", ["llama-3.3-70b-versatile"]),
    "custom": ("Тусгай тохиргоо (OpenAI-compatible)", "", "", []),
}

SPEECH_ENGINES = {"windows": "Windows", "piper": "Хурдан хиймэл хоолой", "vieneu": "Өндөр чанартай хиймэл хоолой"}

BACKLOG_POLICIES = {
    "speedUp": "Đọc hết câu, tự nhanh dần để theo kịp",
    "queue": "Đọc hết câu, giữ tốc độ (có thể trễ)",
    "interrupt": "Ngắt câu cũ, đọc câu mới ngay",
}


@dataclass
class SubtitleLine:
    original: str
    translated: str
    latency_ms: int
    date: float = field(default_factory=time.time)
