import json

import streamlit.components.v1 as components


def speak_button(text, label="🔊 Listen"):
    """Button that reads `text` aloud using the browser's built-in speech voice."""
    safe_text = json.dumps(text)
    components.html(
        f"""
<button id="speak-btn" style="
    background: linear-gradient(135deg, #E0BE4F, #B8921E);
    color: #0E0E10; border: none; border-radius: 999px;
    padding: 8px 22px; font-family: Inter, sans-serif;
    font-weight: 600; letter-spacing: 0.06em; cursor: pointer;">
  {label}
</button>
<script>
  const btn = document.getElementById("speak-btn");
  btn.onclick = () => {{
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance({safe_text});
    utterance.lang = "en-US";
    utterance.rate = 0.95;
    window.speechSynthesis.speak(utterance);
  }};
</script>
""",
        height=60,
    )
