#!/usr/bin/env python3
import requests, json

def slack_notify(webhook_url, message):
    if not webhook_url: return
    payload = {"text": message}
    requests.post(webhook_url, data=json.dumps(payload),
                  headers={'Content-Type': 'application/json'})

def discord_notify(webhook_url, message):
    if not webhook_url: return
    payload = {"content": message}
    requests.post(webhook_url, data=json.dumps(payload),
                  headers={'Content-Type': 'application/json'})
