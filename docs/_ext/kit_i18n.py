"""Language navigation for three complete, independently searchable editions."""
from posixpath import relpath
import gettext
from pathlib import Path

from docutils import nodes
from sphinx.transforms import SphinxTransform


class TranslateMarkdownBlocks(SphinxTransform):
    """Translate raw HTML and code text directly, preserving their node type.

    Sphinx's normal locale transform reparses these as reStructuredText literal
    blocks; the MyST parser treats the RST ``::`` prefix as plain text instead.
    Apply the catalog to text leaves before that transform runs.
    """
    default_priority = 19

    def apply(self):
        if self.config.language == 'en':
            return
        domain = self.env.docname.split('/')[0]
        catalog = gettext.translation(domain,
            localedir=Path(self.env.srcdir)/'locales',
            languages=[self.config.language], fallback=True)
        for node in self.document.findall(lambda n: isinstance(n, (nodes.raw, nodes.literal_block))):
            original = node.astext()
            translated = catalog.gettext(original)
            node.children = [nodes.Text(translated)]
            node.rawsource = translated
            node['translated'] = True

LANGUAGES = (
    ('en', '', 'English'),
    ('ru', 'ru/', 'Русский'),
    ('pt_BR', 'pt/', 'Português'),
)
COPY = {
    'en': ('Choose your language', 'Complete tutorials for all four kits',
           'Screenshots show the original software interface. Button labels and firmware names stay as shown so you can find them on your device.'),
    'ru': ('Выберите язык', 'Полные руководства для всех четырёх наборов',
           'На снимках экрана показан исходный интерфейс программ. Названия кнопок и файлов прошивки сохранены, чтобы их было легко найти на устройстве.'),
    'pt_BR': ('Escolha seu idioma', 'Tutoriais completos para os quatro kits',
              'As capturas de tela mostram a interface original dos programas. Os nomes dos botões e dos arquivos de firmware foram mantidos para facilitar a identificação no dispositivo.'),
}


def page_context(app, pagename, templatename, context, doctree):
    language = app.config.language
    route = next((route for code, route, _ in LANGUAGES if code == language), '')
    filename = pagename + '.html'
    current_dir = (route + filename).rsplit('/', 1)[0] if '/' in route + filename else '.'
    context['kit_languages'] = [
        {'code': code, 'html_code': code.replace('_', '-'), 'name': name,
         'url': relpath(target + filename, current_dir), 'current': code == language}
        for code, target, name in LANGUAGES
    ]
    context['kit_language_title'], context['kit_language_subtitle'], context['kit_image_note'] = COPY.get(language, COPY['en'])
    context['kit_is_home'] = pagename == 'index'


def localized_title(app, config):
    config.project = {
        'ru': 'opendot — Наборы ESP32-S3 CAM',
        'pt_BR': 'opendot — Kits ESP32-S3 CAM',
    }.get(config.language, 'opendot ESP32-S3 CAM Kits')
    config.html_title = {
        'ru': 'opendot — Руководства по наборам ESP32-S3 CAM',
        'pt_BR': 'opendot — Tutoriais dos kits ESP32-S3 CAM',
    }.get(config.language, 'opendot ESP32-S3 CAM Kit Tutorials')


def setup(app):
    app.add_transform(TranslateMarkdownBlocks)
    app.connect('config-inited', localized_title)
    app.connect('html-page-context', page_context)
    return {'version': '1.1', 'env_version': 1, 'parallel_read_safe': True, 'parallel_write_safe': True}
