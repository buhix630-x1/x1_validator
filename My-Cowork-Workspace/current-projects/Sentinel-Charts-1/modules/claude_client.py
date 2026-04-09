import os
import json
import base64
import anthropic
from modules.prompts import SYSTEM_PROMPT

# Initialize the Claude API client using your API key from the .env file
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

MODEL = "claude-sonnet-4-6"


def analyze_charts(chart1, chart2, instrument, capital, leverage,
                   funding_rate, fear_greed, btc_dominance):
    """
    Sends chart screenshots and trade info to Claude and returns the analysis.

    Parameters:
    - chart1: uploaded image file (required) — higher timeframe chart
    - chart2: uploaded image file (optional) — lower timeframe chart
    - instrument: string, e.g. "BTCUSDT"
    - capital: float, account size in USDT
    - leverage: int, e.g. 5 for 1:5
    - funding_rate: string (optional)
    - fear_greed: string (optional)
    - btc_dominance: string (optional)
    """

    content = []

    # --- Add chart images ---
    # Claude API requires images in base64 format (a way to encode binary files as text)
    image1_bytes = chart1.getvalue()
    image1_b64 = base64.standard_b64encode(image1_bytes).decode("utf-8")
    content.append({
        "type": "image",
        "source": {
            "type": "base64",
            "media_type": _get_media_type(chart1.name),
            "data": image1_b64,
        },
    })

    if chart2 is not None:
        image2_bytes = chart2.getvalue()
        image2_b64 = base64.standard_b64encode(image2_bytes).decode("utf-8")
        content.append({
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": _get_media_type(chart2.name),
                "data": image2_b64,
            },
        })

    # --- Build the text prompt with all user-provided data ---
    text_parts = [
        f"Instrument: {instrument}",
        f"Account capital: {capital} USDT",
        f"Leverage: 1:{leverage}",
    ]

    if funding_rate:
        text_parts.append(f"Funding Rate: {funding_rate}")
    if fear_greed:
        text_parts.append(f"Fear & Greed Index: {fear_greed}")
    if btc_dominance:
        text_parts.append(f"BTC Dominance: {btc_dominance}%")

    text_parts.append(
        "\nPlease run the full Trading Sentinel PRO analysis on the chart(s) above."
    )

    content.append({"type": "text", "text": "\n".join(text_parts)})

    # --- Send to Claude and return the response ---
    response = client.messages.create(
        model=MODEL,
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": content}],
    )

    return response.content[0].text


def weekly_review(entries):
    """
    Sends recent journal entries to Claude for a weekly performance review.

    Parameters:
    - entries: list of journal entry dicts (up to last 7)
    """

    entries_text = json.dumps(entries, indent=2, ensure_ascii=False)

    prompt = f"""Here are my recent trading journal entries:

{entries_text}

Please provide a weekly review following the WEEKLY REVIEW section of your instructions."""

    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )

    return response.content[0].text


def _get_media_type(filename: str) -> str:
    """Returns the correct MIME type based on file extension."""
    filename = filename.lower()
    if filename.endswith(".png"):
        return "image/png"
    elif filename.endswith(".jpg") or filename.endswith(".jpeg"):
        return "image/jpeg"
    elif filename.endswith(".gif"):
        return "image/gif"
    elif filename.endswith(".webp"):
        return "image/webp"
    else:
        return "image/png"  # safe default
