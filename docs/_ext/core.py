import re

import pytz
from jinja2 import TemplateError
from yaml import YAMLError
from .utils import conference_config_path, load_yaml

import logging
import os
import sys
from datetime import date as datetime_date, datetime, time, timedelta

try:
    from pathlib import PurePath
except ImportError:
    from pathlib2 import PurePath

log = logging.getLogger(__name__)


def get_24hour_time(dt):
    return dt.strftime('%H:%M')


def get_12hour_time(dt):
    hour = dt.strftime('%I')
    hour = hour.lstrip('0')
    return f'{hour}:{dt.strftime("%M %p")}'


TIME_FORMATS = {
    '24h': get_24hour_time,
    '12h': get_12hour_time,
}


# Some DST timezones aren't "real" timezones.
TIMEZONE_TRANSLATION_PYTZ = {
    'CEST': 'CET',
    'EDT': 'US/Eastern',
}

# Default icon on the conference index page for a kind of day listed under
# ``date.days``. Any other kind uses the icon named after it, if there is one.
TALKS_ICON = 'conference'

CONFERENCE_SUMMARY = ('The main days of the conference. Listen to a diverse panel '
                      'of speakers share their insights and experience.')

ICON_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    '_static/conf/images/icons/%s-%s.svg')


def format_day(day, month='%B'):
    """Format a date as e.g. ``May 3``."""
    return '%s %d' % (day.strftime(month), day.day)


def format_days(first, last, month='%B'):
    """Format a run of days as e.g. ``May 3-5``, or ``May 31-June 2``."""
    if first == last:
        return format_day(first, month)
    if first.month == last.month:
        return '%s-%d' % (format_day(first, month), last.day)
    return '%s-%s' % (format_day(first, month), format_day(last, month))


class ConfigDate(str):
    """
    A date in a conference config, written ``2027-01-18``, or a month, written
    ``2026-12`` for something that has no day yet.

    It prints the way the site writes dates, ``January 18, 2027`` or
    ``December 2026``, so pages use it as text. Code that needs the date
    itself reads ``date`` (the first of the month, for a month), and ``month``
    is the month's name.
    """

    def __new__(cls, value):
        if isinstance(value, str):
            day = datetime.strptime(value, '%Y-%m').date()
            text = day.strftime('%B %Y')
        else:
            day = value
            text = '%s, %d' % (format_day(day), day.year)
        self = super().__new__(cls, text)
        self.value = value
        self.date = day
        self.month = day.strftime('%B')
        return self

    def __getnewargs__(self):
        return (self.value,)


def expand_config_dates(data):
    """
    Turn the dates written in a config's sections (``cfp.ends``,
    ``grants.notification``, ``date.tickets_live``...) into ``ConfigDate``.
    The days of the conference itself, ``date.starts`` and ``date.ends``,
    stay plain dates.
    """
    for name, section in data.items():
        if not isinstance(section, dict):
            continue
        for key, value in section.items():
            if name == 'date' and key in ('starts', 'ends'):
                continue
            is_month = isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}", value)
            if is_month or isinstance(value, datetime_date):
                section[key] = ConfigDate(value)


def expand_conference_config(data, page, year):
    """
    Fill in what pages need that a conference's config doesn't spell out:
    its dates as text, and everything about its days. Anything that loads
    a config for its pages calls this.
    """
    expand_config_dates(data)
    expand_conference_days(data, page, year)
    if year >= 2026:
        check_config_references(data, page)


def check_config_references(data, page):
    """
    Fail the build when a config names a sponsor or a day that isn't there,
    instead of a page quietly showing nothing: every ``sponsor`` or
    ``..._sponsor`` key must name an entry in the ``sponsors`` block, and the
    ``day`` of a Lightning Talks sponsor must be the weekday of a talk day.
    """
    names = {sponsor['name'] for tier in data['sponsors'].values() for sponsor in tier or []}
    talk_weekdays = [day['dotw'] for day in data['date']['talk_days']]
    lightning_sponsors = data.get('lightning_talks', {}).get('sponsors', [])
    for entry in lightning_sponsors:
        if entry['day'] not in talk_weekdays:
            raise Exception('ERROR: lightning_talks sponsor day %r for %s is not a talk day (%s)' % (
                entry['day'], page, ', '.join(talk_weekdays)))
    sections = [(name, section) for name, section in data.items() if isinstance(section, dict)]
    sections += [('lightning_talks.sponsors', entry) for entry in lightning_sponsors]
    for name, section in sections:
        for key, value in section.items():
            if (key == 'sponsor' or key.endswith('_sponsor')) and value and value not in names:
                raise Exception('ERROR: %s.%s for %s names %r, which is not in the sponsors block' % (
                    name, key, page, value))


def expand_conference_days(data, page, year):
    """
    Fill in everything pages need about the days listed under ``date.days``.

    The days follow each other from ``date.starts``. A day in the config
    is a ``kind``: ``talks`` for a day of talks, or any other name (``hike``,
    ``community_day``) for a day of its own. From those this derives, on each
    day:

    * ``day``, its date, with ``dotw`` (``Monday``) and a display ``date``
      (``May 3``).
    * ``event``, the title: the kind spelled out (``Community Day``), or
      ``Conference Day 1`` and so on for talk days.
    * ``icon``: the icon named after the kind, or the conference icon.

    Pages then refer to days by what they are instead of by position:
    ``date.hike``, ``date.community_day``, ``date.talk_days[0]``. Also sets
    ``date.total_talk_days``, ``date.ends``, ``date.conference`` (the talk
    days as one card) and ``date.overview``, the index page's cards.

    The dates of the conference as a whole come from the same days, leaving
    out any marked ``pre_conference``: ``date.short`` (``May 2-4, 2027``),
    ``date.main`` (the same in bold, with the month spelled out) and
    ``date.month``.

    Configs without ``days`` (2025 and earlier) are left untouched; from 2026
    on ``days`` is required.
    """
    date = data.get('date')
    if not isinstance(date, dict) or not date.get('days'):
        if year >= 2026:
            raise Exception(
                'ERROR: %s needs date.days in its config, see '
                'organizer-guide/confs/website.rst' % page)
        return
    days = date['days']
    color = data['color']
    talk_days = date['talk_days'] = []
    if 'starts' not in date:
        raise Exception('ERROR: %s lists date.days but has no date.starts' % page)
    for offset, day in enumerate(days):
        kind = day['kind']
        day['day'] = date['starts'] + timedelta(days=offset)
        day['date'] = format_day(day['day'])
        day['dotw'] = day['day'].strftime('%A')
        if kind == 'talks':
            talk_days.append(day)
            day.setdefault('event', 'Conference Day %d' % len(talk_days))
            day.setdefault('icon', TALKS_ICON)
        else:
            day.setdefault('event', kind.replace('_', ' ').title())
            has_own_icon = os.path.exists(ICON_PATH % (kind, color))
            day.setdefault('icon', kind if has_own_icon else TALKS_ICON)
            date[kind] = day
        if not os.path.exists(ICON_PATH % (day['icon'], color)):
            raise Exception('ERROR: no %s icon in %s for %s' % (day['icon'], color, page))

    date['total_talk_days'] = len(talk_days)
    date.setdefault('ends', days[-1]['day'])
    first = [day for day in days if not day.get('pre_conference')][0]['day']
    year = date['ends'].year
    date['short'] = '%s, %d' % (format_days(first, date['ends'], '%b'), year)
    date['main'] = '**%s, %d**' % (format_days(first, date['ends']), year)
    date['month'] = first.strftime('%B')
    if talk_days:
        date['conference'] = {
            'event': 'Speaker Talks',
            'date': format_days(talk_days[0]['day'], talk_days[-1]['day']),
            'summary': CONFERENCE_SUMMARY,
            'icon': TALKS_ICON,
        }
    # The index page's cards: each day that isn't a talk day, then the talk
    # days as one card. A conference with only talk days gets a card for each.
    other_days = [day for day in days if day['kind'] != 'talks']
    date['overview'] = other_days + [date['conference']] if other_days else talk_days


def load_conference_page_context(app, page):
    """
    Check whether this is a conference page, and if so, have the
    conference specific YAML data loaded.
    Conference data is cached, so only loaded once.

    Returns an empty dict if it isn't run on a proper conference page.
    """
    if page.startswith('conf'):
        p = PurePath(page)
        try:
            year = int(p.parts[2])
        except (ValueError, IndexError):
            # If the second part is not the year, this is a document
            # about sponsorship or similar generic pages, that need
            # no conference-specific context.
            return {}
        if year >= 2018:
            shortcode = p.parts[1]
            year_str = str(year)
            cache_key = 'conference-context-cache-' + shortcode + year_str
            if cache_key in app.config.wtd_cache:
                return app.config.wtd_cache[cache_key]
            context = load_conference_context_from_yaml(shortcode, year, year_str, page)
            context['year_str'] = year_str
            app.config.wtd_cache[cache_key] = context
            return context
    return {}


def load_conference_context_from_yaml(shortcode, year, year_str, page):
    """
    Perform the actual loading of conference-related context.

    For pre-2020, this means loading the config. For 2020 and later,
    the schedule is also loaded, enriched with context from the speakers data.
    """
    data = {}
    data.update(load_yaml_log_error(page, conference_config_path(shortcode, year)))
    expand_conference_config(data, page, year)

    # Single source for the conference home-page social/meta description (2026
    # onwards), so the same sentence doesn't have to be copy-pasted into the
    # index page's og:description and meta description. Used as {{ social_description }}.
    if year >= 2026:
        data['social_description'] = (
            f"Write the Docs {data['name']} {year} is a conference for "
            "documentarians and everyone who writes the docs. "
            f"Join us {data['date']['short']} in {data['city']}, {data['local_area']}."
        )

    # The site is "after the conference" from the day after its last day,
    # unless the config says otherwise. Only takes effect when the site is
    # rebuilt.
    if 'flagpostconf' not in data and 'ends' in data['date']:
        data['flagpostconf'] = datetime_date.today() > data['date']['ends']

    if year < 2020 or not data['flagspeakersannounced']:
        return data

    session_data = load_yaml_log_error(
        page, '_data/' + shortcode + '-' + year_str + '-sessions.yaml')

    if not data['flaghasschedule']:
        return data

    sessions_by_slug = {speaker['slug']: speaker for speaker in session_data}
    schedule_yaml_file = '_data/' + shortcode + '-' + year_str + '-schedule.yaml'
    schedule = load_yaml_log_error(page, schedule_yaml_file)

    # Do some additional contextual validation that can't be done by a YAML schema validator.
    # This aims to produce clear warnings rather than unexplained empty schedule output.
    if data['date'].get('days'):
        # The schedule lists the same days as the config, in the same order.
        days = data['date']['days']
        scheduled = schedule.get('days', [])
        if [d['kind'] for d in scheduled] != [d['kind'] for d in days]:
            raise Exception('ERROR: days in %s (%s) do not match date.days in the config (%s)' % (
                schedule_yaml_file,
                ', '.join(d['kind'] for d in scheduled),
                ', '.join(d['kind'] for d in days)))
        for day, scheduled_day in zip(days, scheduled):
            day['sessions'] = scheduled_day['sessions']
        # Keyed by day for show-conf-schedule.py; pages use day.sessions.
        schedule = {'%s, %s' % (day['dotw'], day['date']): day['sessions'] for day in days}
    else:
        # 2025 and earlier: a key per day.
        if data.get('flaghaswritingday') and 'writing_day' not in schedule and shortcode != 'australia':
            raise Exception('ERROR Missing key "writing_day" while reading schedule from %s' %
                            schedule_yaml_file)
        for day in range(1, data['date']['total_talk_days'] + 1):
            key = 'talks_day' + str(day)
            if key not in schedule:
                raise Exception('ERROR Missing key "%s" while reading schedule from %s' %
                                (key, schedule_yaml_file))

    # The schedule contains a time and a slug or title for each session.
    # Slugs reference the speakers/talk info (abstract, name, etc.), and that
    # info is added to the session info in the context.
    slugs_in_schedule = set()
    conf_date = None
    conf_timezone = None
    display_timezones = []
    if data.get('tz_header'):
        # If tz_header is present, this is assumed to be a multi-tz conference.
        # Does not need to be exact, hence we use first day - just for determining DST.
        if data['date'].get('days'):
            conf_date = data['date']['days'][0]['day']
        else:
            # 2025 and earlier: the short date is e.g. "Sep 10-12, 2023"
            conf_date = datetime.strptime(re.sub(r'-\d+', '', data['date']['short']), "%b %d, %Y")
        # tz is the label shown on pages ("Pacific Time"). Before 2026 it
        # also had to be a zone name; from 2026 the zone is `timezone`.
        if year >= 2026 and 'timezone' not in data:
            raise Exception('ERROR: %s sets tz_header, so its config also needs timezone, '
                            'for example America/Los_Angeles' % page)
        conf_timezone = pytz.timezone(data.get('timezone', data['tz']))
        display_timezone_names = re.split('[&,]', data['tz_header'])
        display_timezones = [(data['tz'], conf_timezone)] + [
            (n.strip(), pytz.timezone(TIMEZONE_TRANSLATION_PYTZ.get(n.strip(), n.strip())))
            for n in display_timezone_names
        ]
    for day_schedule in schedule.values():
        # "naive" refers to: datetime without timezone info
        naive_next_item_default_start = None
        for schedule_item in day_schedule:
            if data.get('time_format'):
                duration = timedelta()
                if 'duration' in schedule_item:
                    datetime_duration = datetime.strptime(schedule_item['duration'], '%H:%M')
                    duration = timedelta(hours=datetime_duration.hour, minutes=datetime_duration.minute)

                if 'time' in schedule_item:
                    naive_item_start = datetime.strptime(schedule_item['time'], '%H:%M')
                elif naive_next_item_default_start:
                    naive_item_start = naive_next_item_default_start
                else:
                    raise Exception('ERROR: found entry "%s" in schedule for %s with duration, but no previous entry with time' %
                        (schedule_item.get('slug', schedule_item.get('title')), page)
                    )
                if not display_timezones:
                    # In a single-tz schedule, render just naive time, first schedule item with TZ
                    schedule_item['time'] = TIME_FORMATS[data['time_format']](naive_item_start)
                    if not naive_next_item_default_start and not data.get('flaghasfood'):
                        schedule_item['time'] += ' ' + data['tz']
                if display_timezones:
                    # In multi-timezone, first convert to aware, then format for each timezone.
                    # Note that we need to combine with conf date to know whether there is DST.
                    aware_item_start = conf_timezone.localize(datetime.combine(conf_date, naive_item_start.time()))
                    schedule_item['time'] = '<br>'.join([
                        TIME_FORMATS[data['time_format']](aware_item_start.astimezone(tz)) + ' ' + tz_name
                        for tz_name, tz in display_timezones
                    ])
                naive_next_item_default_start = naive_item_start + duration

            if 'slug' in schedule_item:
                slug = schedule_item['slug']
                try:
                    session_data = sessions_by_slug[slug]
                    schedule_item['data'] = session_data
                    schedule_item['speaker_names'] = speaker_names_display(session_data['speakers'])
                    slugs_in_schedule.add(slug)
                except KeyError:
                    if data.get('flagscheduleincomplete'):
                        schedule_item['title'] = slug + ' (incomplete slug)'
                    else:
                        raise Exception(
                            'ERROR: Unable to find details for session %s while rendering page %s' % (slug, page))
            elif 'title' not in schedule_item:
                raise Exception(
                    'ERROR: Item %s in schedule rendered for %s has neither a slug nor title' % (schedule_item, page))

    missing_slugs_from_schedule = set(sessions_by_slug.keys()) - slugs_in_schedule
    if missing_slugs_from_schedule and not data.get('flagscheduleincomplete'):
        raise Exception('ERROR: Session slugs were found in the speakers YAML, '
                        'that are missing from the schedule: %s' % missing_slugs_from_schedule)

    data['schedule'] = schedule
    return data


def load_yaml_log_error(page, yaml_file):
    """
    Attempt to load a YAML file to render a conference page,
    logging an error if it fails.
    """
    try:
        yaml_config = load_yaml(yaml_file)
        return yaml_config
    except (YAMLError, OSError) as error:
        log.error('Unable to process conference YAML file %s while rendering %s: %s',
                  yaml_file, page, error)
        return {}


def speaker_names_display(speakers):
    """
    Flatten the names of one or more speakers into a single
    human-friendly string. Display for 3 speakers or more could
    be nicer, but this is a simple solution and we never have
    more than two so far.
    """
    names = [s['name'] for s in speakers]
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return '%s and %s' % (names[0], names[1])
    return ', '.join(names)


def render_rst_with_jinja(app, docname, source):
    """
    Pass our RST files through the jinja parser.
    This allows us to use all jinja features in all RST templates
    """
    if app.builder.format != 'html':
        return

    final_context = app.config.html_context.copy()
    conf_context = load_conference_page_context(app, docname)
    final_context.update(conf_context)
    src = source[0]
    try:
        rendered = app.builder.templates.render_string(src, final_context)
        source[0] = rendered
    except TemplateError as exc:
        message = exc.message + f' - while rendering {docname}'
        raise TemplateError(message=message)
    
def override_template_load_context(app, pagename, templatename, context, doctree):
    """
    Set the template to use when rendering the page.

    If a string is returned from this function,
    it will be the template used to render this page.
    Example::

        :template: 2018/conf.html

        Page title
        ==========

        Content
    """
    page_context = load_conference_page_context(app, pagename)
    context.update(page_context)

    # Markdown
    if (context and
            'page_source_suffix' in context and
            context['page_source_suffix'] == '.md'):
        txt = doctree[0].astext()
        if txt.startswith(':template:'):
            context['body'] = context['body'].replace(txt, '')
            return txt.split(':')[2].strip()
    # rst
    try:  # Sphinx was throwing a weird error here, and this is a workaround
        if (context and
                'meta' in context and
                'template' in context.get('meta', {})):
            return context['meta']['template']
    except TypeError:
        pass


def set_html_context(app, docname, source):
    # Store old context
    page_context = load_conference_page_context(app, docname)
    if page_context:
        app.config.old_html_context = app.config.html_context.copy()
        app.config.html_context.update(page_context)


def unset_html_context(app, doctree):
    if hasattr(app.config, 'old_html_context'):
        app.config.html_context = app.config.old_html_context.copy()
        del app.config.old_html_context
