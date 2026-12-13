# xaloAC
"""Internationalization (i18n) loader - Güncellenmiş"""
from __future__ import annotations
from pathlib import Path
from typing import Dict, Optional
import json, locale

class I18n:
    """Çoklu dil desteği"""
    
    _instance: Optional[I18n] = None
    _translations: Dict[str, Dict[str, str]] = {}
    _current_lang: str = "tr"
    _fallback_lang: str = "en"
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._load_all()
        return cls._instance
    
    def _load_all(self):
        """Tüm dil dosyalarını yükle"""
        i18n_dir = Path(__file__).parent
        
        for lang_dir in i18n_dir.iterdir():
            if not lang_dir.is_dir() or lang_dir.name.startswith("_"):
                continue
            
            messages_file = lang_dir / "messages.json"
            if messages_file.exists():
                try:
                    with open(messages_file, 'r', encoding='utf-8') as f:
                        self._translations[lang_dir.name] = json.load(f)
                except Exception:
                    pass
        
        # Sistem dilini otomatik algıla
        try:
            sys_lang = locale.getdefaultlocale()[0][:2] if locale.getdefaultlocale()[0] else "tr"
            if sys_lang in self._translations:
                self._current_lang = sys_lang
        except:
            self._current_lang = "tr"
    
    def set_language(self, lang: str):
        """Dil değiştir"""
        if lang in self._translations:
            self._current_lang = lang
    
    def t(self, key: str, **kwargs) -> str:
        """Çeviri yap"""
        text = self._translations.get(self._current_lang, {}).get(key)
        if text is None:
            text = self._translations.get(self._fallback_lang, {}).get(key, key)
        if kwargs:
            try:
                text = text.format(**kwargs)
            except:
                pass
        return text
    
    def get_available_languages(self) -> list:
        """Kullanılabilir diller"""
        return list(self._translations.keys())
    
    def get_current_language(self) -> str:
        """Şu anki dil"""
        return self._current_lang

# Global instance
i18n = I18n()
t = i18n.t

# Kısayol fonksiyonu
def translate(key: str, **kwargs) -> str:
    return t(key, **kwargs)