"""Brand-matched HTML email shell for transactional sends.

White background, near-black ink, orange accent (default - change the brand
tokens below to match your own brand). Inter font with web-safe fallbacks.
Table-based layout for Outlook/Gmail/Apple Mail compatibility. Inline styles
where browsers strip <style>. Single 600px column. Mobile responsive via
media query.

Use:
    from email_styles import wrap_email, button, paragraph, eyebrow, hero_title

    html = wrap_email(
        preheader="Your monthly summary is ready.",
        body_blocks=[
            eyebrow("Monthly summary"),
            hero_title("April was your best month yet."),
            paragraph("Hi Alice,"),
            paragraph("Here are the numbers."),
            button("Open dashboard", "https://example.com/dashboard"),
        ],
    )
    text = text_fallback(html)  # plain-text version for the `text` field

Designed for TRANSACTIONAL email only (welcome, magic-link, receipts,
summaries, password reset). Cold outreach should stay plain-text - HTML in
cold sends tanks deliverability.
"""
import html as _html
import re

# ---------------------------------------------------------------------------
# Brand tokens - change these to match your own brand
# ---------------------------------------------------------------------------

INK = "#0A0A09"
INK_2 = "#3F3F3D"
INK_3 = "#6B6B68"
BG = "#FFFFFF"
BG_SOFT = "#FAFAF8"
BG_DARK = "#0A0A09"
ACCENT = "#FF5C00"
ACCENT_HOVER = "#E04F00"
ACCENT_SOFT = "#FFF1E8"
LINE = "rgba(10, 10, 9, 0.08)"
LINE_SOLID = "#E5E5E2"

FONT_STACK = (
    "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, "
    "'Helvetica Neue', Arial, sans-serif"
)


# ---------------------------------------------------------------------------
# Component renderers
# ---------------------------------------------------------------------------

def paragraph(text: str, color: str = INK_2, size: int = 16) -> str:
    """One paragraph block. Pre-escapes HTML."""
    safe = _html.escape(text).replace("\n", "<br>")
    return (
        f'<tr><td style="padding:0 32px 18px 32px;">'
        f'<p style="margin:0;font-family:{FONT_STACK};font-size:{size}px;'
        f'line-height:1.6;color:{color};">{safe}</p></td></tr>'
    )


def small_text(text: str) -> str:
    safe = _html.escape(text).replace("\n", "<br>")
    return (
        f'<tr><td style="padding:0 32px 14px 32px;">'
        f'<p style="margin:0;font-family:{FONT_STACK};font-size:13px;'
        f'line-height:1.5;color:{INK_3};">{safe}</p></td></tr>'
    )


def heading(text: str, level: int = 2) -> str:
    size = {1: 28, 2: 22, 3: 18}.get(level, 22)
    weight = 700
    safe = _html.escape(text)
    return (
        f'<tr><td style="padding:24px 32px 12px 32px;">'
        f'<h{level} style="margin:0;font-family:{FONT_STACK};font-size:{size}px;'
        f'font-weight:{weight};letter-spacing:-0.02em;line-height:1.18;'
        f'color:{INK};">{safe}</h{level}></td></tr>'
    )


def button(label: str, url: str) -> str:
    """Big orange CTA button, table-based for Outlook compat."""
    safe_label = _html.escape(label)
    return (
        f'<tr><td style="padding:8px 32px 24px 32px;">'
        f'<table cellpadding="0" cellspacing="0" border="0" style="margin:0;">'
        f'<tr><td align="center" style="border-radius:12px;background:{ACCENT};"'
        f' bgcolor="{ACCENT}">'
        f'<a href="{url}" target="_blank" style="display:inline-block;'
        f'padding:14px 28px;font-family:{FONT_STACK};font-size:16px;'
        f'font-weight:600;color:#FFFFFF;text-decoration:none;border-radius:12px;'
        f'letter-spacing:-0.005em;mso-padding-alt:14px 28px;">'
        f'{safe_label}</a>'
        f'</td></tr></table>'
        f'</td></tr>'
    )


def secondary_button(label: str, url: str) -> str:
    safe_label = _html.escape(label)
    return (
        f'<tr><td style="padding:0 32px 24px 32px;">'
        f'<a href="{url}" target="_blank" style="display:inline-block;'
        f'padding:12px 24px;font-family:{FONT_STACK};font-size:15px;'
        f'font-weight:600;color:{INK};text-decoration:none;'
        f'border:1.5px solid {LINE_SOLID};border-radius:10px;'
        f'background:{BG};letter-spacing:-0.005em;">'
        f'{safe_label}</a>'
        f'</td></tr>'
    )


def divider() -> str:
    return (
        f'<tr><td style="padding:0 32px;">'
        f'<div style="height:1px;background:{LINE_SOLID};margin:8px 0 24px 0;'
        f'line-height:1px;font-size:1px;">&nbsp;</div></td></tr>'
    )


def data_table(rows: list[tuple[str, str]], accent_last: bool = True) -> str:
    """Dark-background data box, like the math-box on the £10k blog post.
    Each row is (label, value). If accent_last, the last row's value is orange."""
    rows_html = []
    for i, (label, value) in enumerate(rows):
        is_last = i == len(rows) - 1
        value_color = ACCENT if (accent_last and is_last) else "#FFFFFF"
        value_size = 20 if (accent_last and is_last) else 16
        border = "" if is_last else f"border-bottom:1px solid rgba(255,255,255,0.08);"
        rows_html.append(
            f'<tr>'
            f'<td style="padding:12px 0;{border}font-family:{FONT_STACK};'
            f'font-size:14px;color:rgba(255,255,255,0.65);text-align:left;">{_html.escape(label)}</td>'
            f'<td style="padding:12px 0;{border}font-family:{FONT_STACK};'
            f'font-size:{value_size}px;font-weight:700;color:{value_color};'
            f'text-align:right;letter-spacing:-0.015em;">{_html.escape(value)}</td>'
            f'</tr>'
        )
    rows_inner = "".join(rows_html)
    return (
        f'<tr><td style="padding:8px 32px 28px 32px;">'
        f'<table width="100%" cellpadding="0" cellspacing="0" border="0" style="'
        f'background:{BG_DARK};border-radius:14px;padding:0;">'
        f'<tr><td style="padding:8px 24px;">'
        f'<table width="100%" cellpadding="0" cellspacing="0" border="0">{rows_inner}</table>'
        f'</td></tr>'
        f'</table>'
        f'</td></tr>'
    )


def callout(text: str) -> str:
    """Accent-bordered callout box - for the one key trust signal in an email."""
    safe = _html.escape(text).replace("\n", "<br>")
    return (
        f'<tr><td style="padding:8px 32px 24px 32px;">'
        f'<table width="100%" cellpadding="0" cellspacing="0" border="0" style="'
        f'background:{BG_SOFT};border-left:3px solid {ACCENT};border-radius:0 8px 8px 0;">'
        f'<tr><td style="padding:18px 22px;font-family:{FONT_STACK};font-size:14.5px;'
        f'line-height:1.55;color:{INK_2};">{safe}</td></tr>'
        f'</table>'
        f'</td></tr>'
    )


def eyebrow(text: str) -> str:
    """Orange uppercase tag above the hero title."""
    safe = _html.escape(text).upper()
    return (
        f'<tr><td style="padding:36px 32px 0 32px;">'
        f'<p style="margin:0;font-family:{FONT_STACK};font-size:11px;'
        f'font-weight:700;letter-spacing:0.1em;color:{ACCENT};">{safe}</p></td></tr>'
    )


def hero_title(text: str) -> str:
    """Large brand heading at the top of the email body."""
    safe = _html.escape(text)
    return (
        f'<tr><td style="padding:8px 32px 24px 32px;">'
        f'<h1 style="margin:0;font-family:{FONT_STACK};font-size:30px;'
        f'font-weight:700;letter-spacing:-0.028em;line-height:1.1;color:{INK};">'
        f'{safe}</h1></td></tr>'
    )


# ---------------------------------------------------------------------------
# Shell (header / body / footer)
# ---------------------------------------------------------------------------

# Brand identity - replace with your own brand name + URL
BRAND_NAME = "Your Brand"
BRAND_TAGLINE = "What you do, in one short line."
BRAND_URL = "https://example.com"


def _logo_block() -> str:
    return (
        f'<tr><td style="padding:32px 32px 0 32px;">'
        f'<table cellpadding="0" cellspacing="0" border="0">'
        f'<tr><td style="font-family:{FONT_STACK};font-size:18px;font-weight:700;'
        f'letter-spacing:-0.028em;color:{INK};">'
        f'{BRAND_NAME}'
        f'</td></tr></table>'
        f'</td></tr>'
    )


def _footer_block(unsubscribe_url: str | None = None) -> str:
    unsub = ""
    if unsubscribe_url:
        unsub = (
            f' &middot; <a href="{unsubscribe_url}" style="color:{INK_3};'
            f'text-decoration:underline;">Unsubscribe</a>'
        )
    return (
        f'<tr><td style="padding:24px 32px 32px 32px;border-top:1px solid {LINE_SOLID};">'
        f'<p style="margin:0;font-family:{FONT_STACK};font-size:12px;'
        f'line-height:1.55;color:{INK_3};">'
        f'{BRAND_NAME} &middot; {BRAND_TAGLINE} &middot; '
        f'<a href="{BRAND_URL}" style="color:{INK_3};text-decoration:underline;">{BRAND_URL.replace("https://", "").replace("http://", "")}</a>'
        f'{unsub}'
        f'</p>'
        f'</td></tr>'
    )


def wrap_email(
    preheader: str,
    body_blocks: list[str],
    unsubscribe_url: str | None = None,
) -> str:
    """Wrap a list of pre-rendered content blocks in the brand email shell.

    `preheader` is the hidden preview line that shows in the inbox client
    next to / under the subject line. Keep it under 90 chars.
    """
    blocks = "".join(body_blocks)
    safe_preheader = _html.escape(preheader)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="x-apple-disable-message-reformatting">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<title>{BRAND_NAME}</title>
<style>
  @media only screen and (max-width: 600px) {{
    .email-container {{ width: 100% !important; max-width: 100% !important; }}
    .email-pad {{ padding-left: 20px !important; padding-right: 20px !important; }}
    .email-hero {{ font-size: 26px !important; line-height: 1.12 !important; }}
  }}
  @media (prefers-color-scheme: dark) {{
    body, .email-bg {{ background: #FAFAF8 !important; }}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:#FAFAF8;font-family:{FONT_STACK};-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;">
<div style="display:none;font-size:1px;color:#FAFAF8;line-height:1px;max-height:0px;max-width:0px;opacity:0;overflow:hidden;">{safe_preheader}</div>
<table role="presentation" class="email-bg" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#FAFAF8;margin:0;padding:40px 0;">
  <tr>
    <td align="center">
      <table role="presentation" class="email-container" cellpadding="0" cellspacing="0" border="0" width="600" style="background:{BG};box-shadow:0 4px 16px rgba(10,10,9,0.06);max-width:600px;width:100%;">
        {_logo_block()}
        {blocks}
        {_footer_block(unsubscribe_url)}
      </table>
    </td>
  </tr>
</table>
</body>
</html>"""


# ---------------------------------------------------------------------------
# Plain-text fallback (Resend's `text` field for clients that strip HTML)
# ---------------------------------------------------------------------------

_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"[ \t]+")
_BLANK_LINES_RE = re.compile(r"\n{3,}")
_STRIP_BLOCK_RE = re.compile(
    r"<(style|head|script|title|meta|!doctype)[^>]*>.*?</\1>",
    re.IGNORECASE | re.DOTALL,
)
_STRIP_VOID_RE = re.compile(
    r"<(meta|link|!doctype)[^>]*/?>",
    re.IGNORECASE,
)
_DOCTYPE_RE = re.compile(r"<!doctype[^>]*>", re.IGNORECASE)
_HEAD_RE = re.compile(r"<head[^>]*>.*?</head>", re.IGNORECASE | re.DOTALL)


def text_fallback(html_str: str) -> str:
    """Crude HTML -> plain text. Strips tags, decodes entities, collapses
    whitespace. For Resend's `text` field as a fallback when the client
    can't render HTML. The HTML version is the real email."""
    text = html_str
    # Strip <!doctype>, <head>...</head> (drops <style>, <meta>, <title> with one cut)
    text = _DOCTYPE_RE.sub("", text)
    text = _HEAD_RE.sub("", text)
    # Belt-and-braces: any stray style/script blocks elsewhere
    text = _STRIP_BLOCK_RE.sub("", text)
    text = _STRIP_VOID_RE.sub("", text)
    # Block-level boundaries become newlines
    for tag in ("</p>", "</tr>", "</h1>", "</h2>", "</h3>", "<br>", "<br/>", "<br />"):
        text = text.replace(tag, "\n")
    # Cell boundaries become a tabular gap so data_table rows read as
    # "label  value" instead of "labelvalue".
    text = text.replace("</td>", "  ")
    # Strip everything else
    text = _TAG_RE.sub("", text)
    # Decode HTML entities
    text = _html.unescape(text)
    # Collapse horizontal whitespace
    text = _WS_RE.sub(" ", text)
    # Strip per-line, drop excessive blank lines
    lines = [l.strip() for l in text.splitlines()]
    text = "\n".join(lines)
    text = _BLANK_LINES_RE.sub("\n\n", text).strip()
    return text
