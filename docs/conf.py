project = 'opendot ESP32-S3 CAM Kits'
author = 'opendot'
copyright = '2026, opendot'
release = '1.6.0'
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / '_ext'))
extensions = ['myst_parser', 'sphinx_design', 'kit_i18n']
source_suffix = {'.md': 'markdown'}
root_doc = 'index'
language = 'en'
locale_dirs = ['locales/']
gettext_compact = True
gettext_additional_targets = ['raw', 'literal-block']
exclude_patterns = ['_build', 'locales']
templates_path = ['_templates']
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_css_files = ['custom.css']
html_theme_options = {'navigation_depth': 2, 'collapse_navigation': True, 'style_nav_header_background': '#132c35'}
html_context = {'display_github': True, 'github_user': 'leo266', 'github_repo': 'esp32-s3-all-in-one-shield', 'github_version': 'main', 'conf_py_path': '/docs/'}
myst_enable_extensions = ['colon_fence', 'deflist']
nitpicky = True
html_title = 'opendot ESP32-S3 CAM Kit Tutorials'

# Preserve earlier shared links without keeping shared instructions/search results.
kit_redirects = {
    'guides/assembly': 'index', 'guides/web-flash': 'index',
    'guides/flash': 'index', 'guides/xiaozhi': 'index',
    'guides/vision': 'index', 'guides/troubleshooting': 'index', 'downloads': 'firmware-downloads',
    'kits/kit3/basics': 'kits/kit3/functions',
    'kits/kit4/preview': 'kits/kit4/functions',
    'kits/kit7/conversation': 'kits/kit7/functions',
    **{f'kits/kit11/{old}': 'kits/kit11/functions' for old in ['mcp','servo','environment','distance','rgb','combined']},
}
html_context['kit_redirects'] = kit_redirects
html_additional_pages = {page: 'redirect.html' for page in kit_redirects}
