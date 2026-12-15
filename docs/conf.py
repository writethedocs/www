# -*- coding: utf-8 -*-
#

import os
import sys
import datetime

# Only for windows compatibility - Forces default encoding to UTF8, which it may not be on windows
if os.name == 'nt':
    # monkeypatches sphinxcontrib.datatemplates so it uses utf-8 as the encoding
    # instead of cp1252 when opening a file. using sys.setdefaultencoding does
    # not alter the encoding when opening a file for reading.

    from sphinxcontrib.datatemplates import directive
    from xml.etree import ElementTree as ET
    import mimetypes

    old_load_data = directive.DataTemplateLegacy._load_data

    def _load_data(self, env, data_source, encoding):
        rel_filename, filename = env.relfn2path(data_source)
        if data_source.endswith('.yaml'):
            return self._load_yaml(filename, 'utf-8')
        elif data_source.endswith('.json'):
            return self._load_json(filename, 'utf-8')
        elif data_source.endswith('.csv'):
            return self._load_csv(filename, 'utf-8')
        elif "xml" in mimetypes.guess_type(data_source)[0]:
            # there are many XML based formats
            return ET.parse(filename).getroot()
        else:
            raise NotImplementedError('cannot load file type of %s' %
                                      data_source)


    directive.DataTemplateLegacy._load_data = _load_data
    setattr(
        sys.modules['sphinxcontrib.datatemplates.directive'].DataTemplateLegacy,
        '_load_data',
        _load_data
    )


sys.path.append(os.getcwd())  # noqa


# Updates for RTD changes
# https://about.readthedocs.com/blog/2024/07/addons-by-default/

# Define the canonical URL if you are using a custom domain on Read the Docs
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "https://www.writethedocs.org/")

# Tell Jinja2 templates the build is running on Read the Docs
if os.environ.get("READTHEDOCS", "") == "True":
    if "html_context" not in globals():
        html_context = {}
    html_context["READTHEDOCS"] = True


from _ext.core import (
    render_rst_with_jinja, override_template_load_context, set_html_context, unset_html_context
)
from _ext.filters import add_jinja_filters_to_app
from _ext.utils import load_yaml
from _ext.meetups import MeetupListing
from _ext.atom_absolute import rewrite_atom_feed
from _ext.button import ButtonLink, add_jinja_globals_to_app
from _ext.community import load_community_data

exclude_patterns = [
    '_build',
    'include',
    #'_data',
    'node_modules',
]

# We use these *local* environment variables for private info like free ticket links

cfp_variables = {}
cfp_variables['upload'] = os.environ.get('WTD_CFP_UPLOAD')
cfp_variables['ticket'] = os.environ.get('WTD_CFP_SPEAKER_TICKET')
cfp_variables['feedback_form'] = os.environ.get('WTD_CFP_FEEDBACK_FORM')
cfp_variables['speaker_gift_form'] = os.environ.get('WTD_CFP_SPEAKER_GIFT_FORM')
cfp_variables['sketchnote_name'] = os.environ.get('WTD_CFP_SKETCHNOTE_NAME')
cfp_variables['sketchnote_email'] = os.environ.get('WTD_CFP_SKETCHNOTE_EMAIL')

if all(cfp_variables.values()):
    print('Private CFP environment variables set. ✅')
    cfp_variables['print_templates'] = True
else:
    print('Private CFP environment variables not set, not building CFP email templates.')

on_rtd = str(os.environ.get('READTHEDOCS')).lower() == 'true'
REWRITE_FEED = on_rtd

extensions = [
    'ablog',
    'sphinxcontrib.datatemplates',
    'notfound.extension',
    'sphinxemoji.sphinxemoji',
    'myst_parser',
    'sphinx.ext.autosectionlabel',
    'sphinxext.opengraph',
    'sphinx_sitemap',
    # Local build-speed fixes; must come after ablog, which it patches.
    '_ext.build_perf',
    # Header menu and banner photos for the community pages.
    '_ext.community',
    # Fixes for Markdown pages: '&' in links, classes on sections.
    '_ext.markdown',
]

autosectionlabel_prefix_document = True

myst_heading_anchors = 4
# linkify turns a bare email address or URL in Markdown into a link, as
# reStructuredText already does. Fuzzy links are off so that plain domain
# names in text, like writethedocs.org, stay text.
myst_enable_extensions = ['attrs_block', 'deflist', 'linkify']
myst_linkify_fuzzy_links = False
# Treat markdown links as plain URLs. Without this, myst tries to resolve
# relative links like `../foo/#anchor` as cross-references and mangles them.
myst_all_links_external = True


ogp_site_name = "Write the Docs"
# Must be an absolute URL: og:image and og:url are built by joining relative
# paths onto this, and scrapers ignore Open Graph URLs without a domain.
ogp_site_url = html_baseurl
ogp_image = 'https://www.writethedocs.org/_static/logo-opengraph.png'
ogp_use_first_image = True
ogp_enable_meta_description = True
# Inspired by https://github.com/executablebooks/MyST-Parser/pull/404/
ogp_custom_meta_tags = [
    '<meta name="twitter:card" content="summary_large_image" />',
]

# Sitemap for search engines, written to sitemap.xml at the root of the site.
# Read the Docs serves it in place of its own generated one. The site has no
# language or version in its URLs, so the scheme is the page path alone.
sitemap_url_scheme = "{link}"
sitemap_excludes = [
    "search/",
    "genindex/",
    "404/",
    # ablog's tag, author and year listings; the posts themselves are listed.
    "blog/archive/*",
]

blog_baseurl = 'https://www.writethedocs.org/'
blog_path = 'blog/archive'
blog_authors = {
    'Team': ('Write the Docs Team', 'https://www.writethedocs.org/team/'),
    'eric': ('Eric Holscher', 'http://ericholscher.com'),
    'kelly': ("Kelly O'Brien", 'https://twitter.com/OBrienEditorial'),

}
blog_default_author = 'Team'
blog_feed_archives = True
# Archive pages list titles rather than whole posts, which builds faster.
blog_archive_titles = True
blog_feed_fulltext = True
# Only show 1 blog so we don't overload Mailchimp
blog_feed_length = 1
blog_locations = {
    'PDX': ('Portland, Oregon', 'http://www.portlandhikersfieldguide.org/'),
}
blog_default_location = None
fontawesome_link_cdn = 'https://netdna.bootstrapcdn.com/font-awesome/4.0.3/css/font-awesome.min.css'

templates_path = ['_templates', 'include']
html_extra_path = ['_static_html']
source_suffix = ['.rst', '.md']

master_doc = 'index'
project = u'Write the Docs'
copyright = u'2016, The Write the Docs Community'
author = u'The Write the Docs Community'

version = '1.0'
release = '1.0'
language = 'en'
html_search_language = 'en'
pygments_style = 'sphinx'
primary_domain = None

# The community pages use the conference design rather than a Sphinx theme:
# _templates/layout.html builds on the bare "basic" theme. Conference pages
# pick their own templates from _templates/<year>/.
html_theme = 'basic'
html_theme_options = {
    'nosidebar': True,
    # basic.css caps the page body at 800px; the layout sets its own widths.
    'body_min_width': 0,
    'body_max_width': 'none',
    # _static/js/community.js handles "/" instead.
    'enable_search_shortcuts': False,
}

html_title = 'Write the Docs'
html_static_path = ['_static']
html_copy_source = False
# Output formats

htmlhelp_basename = 'WritetheDocsdoc'

latex_documents = [
    (master_doc, 'WritetheDocs.tex', u'Write the Docs Documentation',
     u'Eric Holscher \\& the Write the Docs Community', 'manual'),
]

man_pages = [
    (master_doc, 'writethedocs', u'Write the Docs Documentation',
     [author], 1)
]

texinfo_documents = [
    (master_doc, 'WritetheDocs', u'Write the Docs Documentation',
     author, 'WritetheDocs', 'One line description of project.',
     'Miscellaneous'),
]

suppress_warnings = ['image.nonlocal_uri', 'myst.header', 'autosectionlabel.*']

# Our additions

global_sponsors = load_yaml('_data/global-sponsors.yaml')

# Dynamic announcement message
announcement_message = None

if datetime.date.today() <= datetime.date(2026, 1, 19):
    announcement_message = "Portland 2026 CFP is open! <a href='/conf/portland/2026/cfp/'>Submit your talk</a>."
elif datetime.date(2026, 1, 20) <= datetime.date.today() <= datetime.date(2026, 5, 1):
    announcement_message = "Portland 2026 tickets are on sale! <a href='/conf/portland/2026/tickets/'>Get your ticket</a>."
elif datetime.date(2026, 5, 2) <= datetime.date.today() <= datetime.date(2026, 5, 5):
    announcement_message = "Portland 2026: May 3-5. <a href='/conf/portland/2026/'>View the conference site</a>."
elif datetime.date(2026, 5, 6) <= datetime.date.today() <= datetime.date(2026, 6, 1):
    announcement_message = "Berlin 2026 CFP is open! <a href='/conf/berlin/2026/cfp/'>Submit your talk</a>."
elif datetime.date(2026, 6, 2) <= datetime.date.today() <= datetime.date(2026, 9, 5):
    announcement_message = "Berlin 2026 tickets are on sale! <a href='/conf/berlin/2026/tickets/'>Get your ticket</a>."
elif datetime.date(2026, 9, 6) <= datetime.date.today() <= datetime.date(2026, 9, 9):
    announcement_message = "Berlin 2026: Sep 6-8. <a href='/conf/berlin/2026/'>View the conference site</a>."
elif datetime.date(2026, 9, 10) <= datetime.date.today() <= datetime.date(2026, 9, 18):
    announcement_message = "Australia 2026 CFP is open! <a href='/conf/australia/2026/cfp/'>Submit your talk</a>."
elif datetime.date(2026, 9, 19) <= datetime.date.today() <= datetime.date(2026, 12, 2):
    announcement_message = "Australia 2026 tickets are on sale! <a href='/conf/australia/2026/tickets/'>Get your ticket</a>."
elif datetime.date(2026, 12, 3) <= datetime.date.today() <= datetime.date(2026, 12, 4):
    announcement_message = "Australia 2026: Dec 3-4. <a href='/conf/australia/2026/'>View the conference site</a>."
elif datetime.date(2026, 12, 9) <= datetime.date.today() <= datetime.date(2027, 4, 30):
    announcement_message = "Portland 2027: May 2-4. Tickets are on sale! <a href='/conf/portland/2027/tickets/'>Get your ticket</a>."
elif datetime.date(2027, 5, 1) <= datetime.date.today() <= datetime.date(2027, 5, 4):
    announcement_message = "Portland 2027: May 2-4. <a href='/conf/portland/2027/'>View the conference site</a>."

# The salary survey, which is open for submissions for part of the year.
# Update these when the next survey opens; the front page swaps between
# asking people to take it and pointing at the published results.
_salary_survey_closes = datetime.date(2027, 1, 31)
salary_survey = {
    'year': 2026,
    'url': 'https://salary-survey.writethedocs.org/',
    'open': datetime.date.today() <= _salary_survey_closes,
    'closes': f'{_salary_survey_closes.day} {_salary_survey_closes:%B %Y}',
}

html_context = {
    'conf_py_root': os.path.dirname(os.path.abspath(__file__)),
    'salary_survey': salary_survey,
    'newsletter_subs': '12,000',
    'slack_members': '27,000',
    'website_visits': '20,000',
    'meetup_cities': '25',
    'conf_attendees': '600',
    'global_sponsors': global_sponsors,
    'cfp_variables': cfp_variables,
    'slack_join': "https://join.slack.com/t/writethedocs/shared_invite/zt-3uxp60m0w-4Ys1SrX798HMyIXpxyD6EQ",
    'slack_form': "https://docs.google.com/forms/d/e/1FAIpQLSdq4DWRphVt1qVqH8NsjNnS0Szu_NljjZRUvyYqR7mdc00zKQ/viewform?usp=sf_link",
    'announcement_message': announcement_message,
}
# After html_context, which fills in the placeholders in the front page text.
html_context['community'] = load_community_data(html_context)

notfound_urls_prefix = '/'


def setup(app):

    # add any metadata from the template into the page context
    def add_metadata(app, pagename, templatename, context, doctree):
        metadata = app.env.metadata.get(pagename, {})
        context.update(metadata)

    # Fix canonical URLs for the dirhtml builder (Sphinx 5.x generates .html suffixed URLs)
    def fix_canonical_url(app, pagename, templatename, context, doctree):
        pageurl = context.get('pageurl')
        if pageurl and pageurl.endswith('.html'):
            if pageurl.endswith('/index.html'):
                context['pageurl'] = pageurl[:-10]  # strip /index.html, keep trailing /
            else:
                context['pageurl'] = pageurl[:-5] + '/'  # strip .html, add /

    # sphinx-notfound-page links the front page as "#" on the 404 page,
    # because the dirhtml builder's URL for it is empty, so the logo and the
    # Home link went nowhere. Point them at the site root instead. This runs
    # after the extension swaps in its own pathto (priority 400).
    def fix_404_home_links(app, pagename, templatename, context, doctree):
        if pagename != app.config.notfound_pagename:
            return
        notfound_pathto = context['pathto']

        def pathto(*args, **kwargs):
            uri = notfound_pathto(*args, **kwargs)
            return '/' if uri == '#' else uri

        context['pathto'] = pathto

    app.connect("html-page-context", add_metadata)
    app.connect("html-page-context", fix_canonical_url)
    app.connect("html-page-context", fix_404_home_links, priority=600)

    # Set up our custom jinja filters
    app.connect("builder-inited", add_jinja_filters_to_app)
    app.connect("builder-inited", add_jinja_globals_to_app)

    # Transform RST with Jinja, using proper context
    app.connect("source-read", render_rst_with_jinja)

    # Adjust html_context properly for datatemplate processing
    app.connect("source-read", set_html_context)
    app.connect("doctree-read", unset_html_context)

    # Render HTML templates with proper HTML context
    app.connect('html-page-context', override_template_load_context)

    if on_rtd or REWRITE_FEED:
        app.connect('build-finished', rewrite_atom_feed)

    app.add_directive('meetup-listing', MeetupListing)
    app.add_directive('button-link', ButtonLink)
    app.add_css_file('css/global-customizations.css')
    app.add_css_file('css/survey.css')

    app.config.wtd_cache = {}
