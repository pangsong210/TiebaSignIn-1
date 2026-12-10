"""Aggregate notification channels.

Supported channels:
- ntfy: account-free HTTP notifications for the ntfy app or web.
- WxPusher SPT: free personal notifications without creating an application.
- PushPlus: personal WeChat via an official account.
- ServerChan: personal WeChat via the ServerChan service account.
- WeCom group robot: preserved for existing repository users.
"""

import logging
import os

import requests

import wechat_notify

logger = logging.getLogger(__name__)

PUSHPLUS_URL = "https://www.pushplus.plus/send"
SERVERCHAN_URL = "https://sctapi.ftqq.com/{sendkey}.send"
WXPUSHER_URL = "https://wxpusher.zjiecode.com/api/send/message/simple-push"


def send_ntfy(content: str, title: str = "贴吧签到结果") -> bool:
    """Send an account-free notification to an ntfy topic."""
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if not topic:
        return False

    server = os.environ.get("NTFY_SERVER", "https://ntfy.sh").strip().rstrip("/")
    # HTTP headers cannot safely carry non-ASCII text through requests.
    notification_title = title if title.isascii() else "Tieba Sign-In"
    headers = {
        "Title": notification_title,
        "Tags": "tieba",
        "Content-Type": "text/plain; charset=utf-8",
    }
    access_token = os.environ.get("NTFY_TOKEN", "").strip()
    if access_token:
        headers["Authorization"] = f"Bearer {access_token}"

    try:
        response = requests.post(
            f"{server}/{topic}",
            data=content.encode("utf-8"),
            headers=headers,
            timeout=10,
        )
        response.raise_for_status()
        logger.info("ntfy推送成功")
        return True
    except Exception as exc:
        logger.error("ntfy推送异常: %s", exc)
        return False


def send_wxpusher(content: str, title: str = "贴吧签到结果") -> bool:
    """Send a free personal notification through WxPusher SPT."""
    spt = os.environ.get("WXPUSHER_SPT", "").strip()
    if not spt:
        return False

    payload = {
        "spt": spt,
        "summary": title,
        "content": content,
        "contentType": 3,
    }

    try:
        response = requests.post(WXPUSHER_URL, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("code") != 1000:
            logger.error(
                "WxPusher推送失败: code=%s msg=%s",
                data.get("code"),
                data.get("msg"),
            )
            return False
        logger.info("WxPusher个人通知推送成功")
        return True
    except Exception as exc:
        logger.error("WxPusher推送异常: %s", exc)
        return False


def send_pushplus(content: str, title: str = "贴吧签到结果") -> bool:
    """Send a markdown notification to personal WeChat through PushPlus."""
    token = os.environ.get("PUSHPLUS_TOKEN", "").strip()
    if not token:
        return False

    payload = {
        "token": token,
        "title": title,
        "content": content,
        "template": "markdown",
    }

    try:
        response = requests.post(PUSHPLUS_URL, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("code") != 200:
            logger.error(
                "PushPlus推送失败: code=%s msg=%s",
                data.get("code"),
                data.get("msg"),
            )
            return False
        logger.info("PushPlus个人微信推送成功")
        return True
    except Exception as exc:
        logger.error("PushPlus推送异常: %s", exc)
        return False


def send_serverchan(content: str, title: str = "贴吧签到结果") -> bool:
    """Send a markdown notification to personal WeChat through ServerChan."""
    sendkey = os.environ.get("SERVERCHAN_SENDKEY", "").strip()
    if not sendkey:
        return False

    try:
        response = requests.post(
            SERVERCHAN_URL.format(sendkey=sendkey),
            data={"title": title, "desp": content},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        if data.get("code") != 0:
            logger.error(
                "ServerChan推送失败: code=%s message=%s",
                data.get("code"),
                data.get("message"),
            )
            return False
        logger.info("ServerChan个人微信推送成功")
        return True
    except Exception as exc:
        logger.error("ServerChan推送异常: %s", exc)
        return False


def send_all(content: str, title: str = "贴吧签到结果") -> bool:
    """Send through every configured channel and report whether any succeeded."""
    results: dict[str, bool] = {}

    if os.environ.get("NTFY_TOPIC", "").strip():
        results["ntfy"] = send_ntfy(content, title)

    if os.environ.get("WXPUSHER_SPT", "").strip():
        results["WxPusher SPT"] = send_wxpusher(content, title)

    if os.environ.get("PUSHPLUS_TOKEN", "").strip():
        results["PushPlus"] = send_pushplus(content, title)

    if os.environ.get("SERVERCHAN_SENDKEY", "").strip():
        results["ServerChan"] = send_serverchan(content, title)

    if wechat_notify.get_webhook_key():
        results["企业微信群机器人"] = wechat_notify.send_markdown(content)

    if not results:
        logger.info("未配置个人微信或企业微信通知渠道，跳过推送")
        return False

    logger.info("通知渠道结果: %s", results)
    return any(results.values())
