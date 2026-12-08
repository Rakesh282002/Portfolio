import base64
import ast
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from jinja2 import Environment, FileSystemLoader, select_autoescape

BASE_DIR = Path(__file__).resolve().parent


def load_portfolio_data():
    source = (BASE_DIR / "app.py").read_text(encoding="utf-8")

    # Evaluate only the data assignments we need, without importing Flask.
    parsed = ast.parse(source, filename=str(BASE_DIR / "app.py"))
    namespace = {"__builtins__": __builtins__}

    for node in parsed.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {"professional_roles", "portfolio_data"}:
                    code = compile(ast.Module(body=[node], type_ignores=[]), str(BASE_DIR / "app.py"), "exec")
                    exec(code, namespace)
                    break

    if "portfolio_data" not in namespace:
        raise ValueError("portfolio_data not found in app.py")

    return namespace["portfolio_data"]


def file_data_uri(relative_path, mime_type):
    path = BASE_DIR / relative_path
    if not path.exists():
        return ""
    return f"data:{mime_type};base64,{base64.b64encode(path.read_bytes()).decode('utf-8')}"


data = load_portfolio_data()

st.set_page_config(
    page_title=f"{data['name']} | {data['seo']['title_roles']}",
    page_icon="👨‍💻",
    layout="wide",
)

st.markdown("""
<style>
[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none; }
[data-testid="stAppViewContainer"] { background: #0f172a; }
[data-testid="stMainBlockContainer"] { max-width: none; padding: 0; }
.block-container { max-width: none; padding: 0; }
[data-testid="stVerticalBlock"] { gap: 0; }
</style>
""", unsafe_allow_html=True)

# Load the exact Flask template and original assets, changed only to embed local PDF/photo files.
loader = Environment(
    loader=FileSystemLoader(str(BASE_DIR / "templates")),
    autoescape=select_autoescape(["html", "xml"]),
)
template = loader.get_template("index.html")

css = (BASE_DIR / "static" / "css" / "style.css").read_text(encoding="utf-8")
js = (BASE_DIR / "static" / "js" / "script.js").read_text(encoding="utf-8")
photo_uri = file_data_uri("static/profile-photo.jpeg", "image/jpeg")
resume_uri = file_data_uri("static/Rakesh_Resume.pdf", "application/pdf")


def streamlit_url_for(endpoint, filename=None, **kwargs):
    if endpoint == "static" and filename:
        return f"/static/{filename}"
    return "#"


rendered_template = template.render(data=data, url_for=streamlit_url_for)
rendered_template = rendered_template.replace(
    '<link rel="stylesheet" href="',
    '<link rel="stylesheet" href="" data-original="',
)
rendered_template = rendered_template.replace(
    '<script src="',
    '<script src="" data-original="',
)
rendered_template = rendered_template.replace(
    '{{ data.resume_link }}',
    resume_uri,
)

# Direct URL rendering is unavailable here; replace Flask static image URLs with embedded image data.
rendered_template = rendered_template.replace(
    'src="/static/profile-photo.jpeg"',
    f'src="{photo_uri}"',
)

# Inject original assets directly so Streamlit renders the Flask UI byte-for-byte in structure and CSS.
asset_injection = f"""
<style>{css}</style>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&amp;family=Fira+Code:wght@400;500&amp;display=swap">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
"""

# Jinja output still contains Flask's url_for only in asset attributes; remove those while preserving markup.
rendered_template = rendered_template.replace(
    '<img src="{{ url_for(\'static\', filename=data.profile_photo) }}"',
    f'<img src="{photo_uri}"',
)

photo_src = f'<img src="{photo_uri}"'
if photo_src not in rendered_template:
    rendered_template = rendered_template.replace(
        'alt="Rakesh Nakka profile photo">',
        f'alt="Rakesh Nakka profile photo">',
    )

full_page = asset_injection + rendered_template
full_page = full_page.replace(
    '<a href="/static/Rakesh_Resume.pdf"',
    f'<a href="{resume_uri}"',
)
full_page = full_page + f"<script>{js}</script>"

# Execute the original Flask HTML, CSS, and JavaScript in an isolated page.
components.html(full_page, height=900, scrolling=True)
