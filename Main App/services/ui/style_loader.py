import os
import base64
import streamlit as st
import streamlit.components.v1 as components


def load_css(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def inject_local_font(font_path, font_name):
    if not os.path.exists(font_path):
        return

    with open(font_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("ascii")

    ext = os.path.splitext(font_path)[1].lstrip(".").lower()
    fmt = {"otf": "opentype", "ttf": "truetype"}.get(ext, ext)
    mime = {"otf": "font/otf", "ttf": "font/ttf"}.get(ext, f"font/{ext}")

    st.markdown(
        f"""
        <style>
        @font-face {{
            font-family: '{font_name}';
            src: url('data:{mime};base64,{encoded}') format('{fmt}');
            font-weight: 100 900;
            font-style: normal;
            font-display: swap;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def inject_webrtc_styles():
    font_path = os.path.join(os.getcwd(), "static", "AdobeClean.otf")
    if not os.path.exists(font_path):
        return

    with open(font_path, "rb") as font_file:
        encoded_font = base64.b64encode(font_file.read()).decode("ascii")

    components.html(
        f"""
        <script>
        (function patchWebRTCStyles() {{
            function injectIntoIframe(iframe) {{
                try {{
                    const doc = iframe.contentDocument || (iframe.contentWindow && iframe.contentWindow.document);
                    if (!doc || !doc.head) return;
                    if (doc.head.querySelector('#webrtc-custom-styles')) return;

                    const style = doc.createElement('style');
                    style.id = 'webrtc-custom-styles';
                    style.textContent = `
                        @font-face {{
                            font-family: 'AdobeClean';
                            src: url('data:font/otf;base64,{encoded_font}') format('opentype');
                            font-weight: 100 900;
                            font-style: normal;
                            font-display: swap;
                        }}
                        html, body {{
                            background-color: #080A0F !important;
                            color: #F8FAFC !important;
                            font-family: 'AdobeClean', sans-serif !important;
                        }}
                        video, canvas {{
                            border-radius: 4px !important;
                            background-color: #000000 !important;
                            border: 1px solid rgba(198, 255, 0, 0.25) !important;
                        }}
                        .MuiButtonBase-root,
                        .MuiButton-root,
                        .MuiButton-contained,
                        .MuiButton-text,
                        button {{
                            border-radius: 4px !important;
                            font-family: 'AdobeClean', sans-serif !important;
                            letter-spacing: 0.04em !important;
                            background-color: #C6FF00 !important;
                            color: #080A0F !important;
                            font-weight: 700 !important;
                            border: 1px solid #C6FF00 !important;
                            box-shadow: none !important;
                            text-transform: none !important;
                        }}
                        .MuiButtonBase-root:hover,
                        .MuiButton-root:hover {{
                            background-color: #D9FF4D !important;
                        }}
                        .MuiBox-root,
                        .MuiPaper-root {{
                            border-radius: 4px !important;
                            background-color: transparent !important;
                            box-shadow: none !important;
                        }}
                    `;
                    doc.head.appendChild(style);
                }} catch (e) {{}}
            }}

            function findAndPatch() {{
                try {{
                    const parentDoc = window.parent.document;
                    const iframes = parentDoc.querySelectorAll('iframe');
                    iframes.forEach(iframe => {{
                        const src = (iframe.src || '').toLowerCase();
                        const title = (iframe.title || '').toLowerCase();
                        if (src.includes('webrtc') || title.includes('webrtc')) {{
                            if (iframe.contentDocument && iframe.contentDocument.readyState === 'complete') {{
                                injectIntoIframe(iframe);
                            }} else {{
                                iframe.addEventListener('load', () => injectIntoIframe(iframe), {{ once: true }});
                            }}
                        }}
                    }});
                }} catch (e) {{}}
            }}

            findAndPatch();
            let attempts = 0;
            const timer = setInterval(() => {{
                findAndPatch();
                if (++attempts >= 12) clearInterval(timer);
            }}, 400);
        }})();
        </script>
        """,
        height=0,
    )
