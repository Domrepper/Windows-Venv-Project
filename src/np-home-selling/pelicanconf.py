# Metadata https://docs.getpelican.com/en/latest/settings.html#metadata
AUTHOR = "Norbert"
SITENAME = "Haus mitten in der Natur"
SITEURL = ""
PORT = 3000
THEME = "themes/strozda"

# Basic
# only in dev mode
DELETE_OUTPUT_DIRECTORY = True

PATH = "content"
ARTICLE_PATHS = ["blog"]
PAGE_PATHS = ["pages"]

PATH_METADATA = r'(blog|pages\/)(?P<path_no_ext>.*?)(\-(?P<lang>en|es))?\..*'
ARTICLE_URL = ARTICLE_SAVE_AS = 'blog/{path_no_ext}.html'
PAGE_URL = PAGE_SAVE_AS = '{path_no_ext}.html'
PAGE_LANG_URL = PAGE_LANG_SAVE_AS = '{lang}/{path_no_ext}.html'

TIMEZONE = "America/La_Paz"

DEFAULT_LANG = "de"

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

DIRECT_TEMPLATES = [] # "index"

# Blogroll
LINKS = None

# Social widget
SOCIAL = None

DEFAULT_PAGINATION = 10

# Uncomment following line if you want document-relative URLs when developing
RELATIVE_URLS = True

## Plugins

PLUGINS = [
    "linkclass",
    "photos",
    "image_process"
]

### I18N_SUBSITES

# mapping: language_code -> settings_overrides_dict
I18N_SUBSITES = {
    "es": {
        "SITENAME": "Casa en plena naturaleza",
    },
    "en": {
        "SITENAME": "House surrounded by nature"
    }
}
JINJA_ENVIRONMENT = {
    "extensions": ["jinja2.ext.i18n"],
}

### LINKCLASS

LINKCLASS = (('EXTERNAL_CLASS', 'external'),
               ('INTERNAL_CLASS', 'internal'))

### Image Process

IMAGE_PROCESS = {
    "img-strip": {
        "type": "image",
        "ops": ["scale_in 350 350 True"],
    },
    "large-photo": {
        "type": "responsive-image",
        "sizes": ("""
            (min-width: 1441px) 3200w,
            (min-width: 1280px) 1600w,
            (min-width: 768px) 800w,
            100vw
        """
        ),
        "srcset": [
            ("600w", ["scale_in 600 600 True"]),
            ("800w", ["scale_in 800 800 True"]),
            ("1600w", ["scale_in 1600 1600 True"]),
            ("3200w", ["scale_in 3200 3200 True"]),
        ],
        "default": "600w",
    },
}

### Photos

PHOTO_LIBRARY = "content/images"
PHOTO_INLINE_GALLERY_ENABLED = False
PHOTO_EXIF_REMOVE_GPS = True
PHOTO_WATERMARK = False

#PHOTO_ARTICLE = (760, 506, 80)
PHOTO_GALLERY = (1024, 1024, 80)
PHOTO_THUMB = (576, 576, 60)
