# xaloAC
"""Bildirim adaptörü - Discord, Telegram, Email"""
from __future__ import annotations
from typing import Dict, Any, Optional
import requests
from ..application.ports.notifier import INotifier
from ..shared.config import config

class MultiNotifier(INotifier):
    """Çoklu platform bildirim desteği"""
    
    def __init__(self, logger=None):
        self.logger = logger
    
    async def notify(self, title: str, message: str, data: Dict[str, Any] = None):
        """Tüm aktif kanallara bildirim gönder"""
        await self._send_discord(title, message, data)
        await self._send_telegram(title, message, data)
    
    async def send_webhook(self, url: str, payload: Dict[str, Any]):
        """Webhook'a veri gönder"""
        try:
            response = requests.post(url, json=payload, timeout=10)
            if self.logger:
                if response.status_code == 200:
                    self.logger.info(f"Webhook başarılı: {url}")
                else:
                    self.logger.warning(f"Webhook hatası: {response.status_code}")
        except Exception as e:
            if self.logger:
                self.logger.error(f"Webhook gönderilemedi: {e}")
    
    async def _send_discord(self, title: str, message: str, data: Dict = None):
        """Discord webhook'una gönder"""
        webhook = config.webhook_url or config.discord_webhook_url
        if not webhook:
            return
        
        embed = {
            "title": title,
            "description": message[:2000],
            "color": 0x7000cc,
            "timestamp": __import__('datetime').datetime.now().isoformat(),
            "footer": {"text": "XALOAC Enterprise v9.0 🇹🇷"},
        }
        
        if data:
            embed["fields"] = [
                {"name": k, "value": str(v)[:1000], "inline": True}
                for k, v in list(data.items())[:10]
            ]
        
        await self.send_webhook(webhook, {"embeds": [embed]})
    
    async def _send_telegram(self, title: str, message: str, data: Dict = None):
        """Telegram'a gönder"""
        token = config.telegram_bot_token
        chat_id = config.telegram_chat_id
        
        if not token or not chat_id:
            return
        
        text = f"*{title}*\n\n{message}"
        if data:
            for k, v in data.items():
                text += f"\n• {k}: {v}"
        
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        await self.send_webhook(url, {
            "chat_id": chat_id,
            "text": text[:4000],
            "parse_mode": "Markdown",
        })

class DiscordNotifier:
    """Sadece Discord bildirimi"""
    
    def __init__(self, webhook_url: str):
        self.webhook = webhook_url
    
    def send(self, content: str, username: str = "XALOAC", 
             avatar_url: str = None) -> bool:
        try:
            data = {"content": content[:2000], "username": username}
            if avatar_url:
                data["avatar_url"] = avatar_url
            response = requests.post(self.webhook, json=data, timeout=10)
            return response.status_code == 204
        except:
            return False
    
    def send_embed(self, title: str, description: str, 
                   fields: Dict[str, str] = None, color: int = 0x7000cc) -> bool:
        try:
            embed = {
                "title": title,
                "description": description[:2000],
                "color": color,
                "timestamp": __import__('datetime').datetime.now().isoformat(),
                "footer": {"text": "XALOAC Enterprise 🇹🇷"},
            }
            if fields:
                embed["fields"] = [
                    {"name": k, "value": str(v)[:1000], "inline": True}
                    for k, v in fields.items()
                ]
            
            return self.send("", username="XALOAC") or True
        except:
            return False

class TelegramNotifier:
    """Sadece Telegram bildirimi"""
    
    def __init__(self, bot_token: str, chat_id: str):
        self.token = bot_token
        self.chat_id = chat_id
    
    def send(self, text: str, parse_mode: str = "Markdown") -> bool:
        try:
            url = f"https://api.telegram.org/bot{self.token}/sendMessage"
            response = requests.post(url, json={
                "chat_id": self.chat_id,
                "text": text[:4000],
                "parse_mode": parse_mode,
            }, timeout=10)
            return response.status_code == 200
        except:
            return False
    
    def send_file(self, file_path: str, caption: str = "") -> bool:
        try:
            url = f"https://api.telegram.org/bot{self.token}/sendDocument"
            with open(file_path, 'rb') as f:
                response = requests.post(url, data={"chat_id": self.chat_id, "caption": caption},
                                        files={"document": f}, timeout=60)
            return response.status_code == 200
        except:
            return False