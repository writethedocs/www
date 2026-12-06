.. _conf-web-resources:

.. highlight:: yaml

Conference websites
===================

Each conference has a section of the website, which is part of the same
repository as the main community website. Many parts of the conference
websites are data-driven, like the generation of the schedule.

.. note::
    This documentation applies only for conferences from 2020 onwards.

File locations
--------------

The important locations of files are:

* ``_data/<shortcode>-<year>-config.yaml`` contains the general config file
  for rendering a specific conference. This includes settings like the
  conference dates, sponsors, and ticket prices.
* ``_data/<shortcode>-<year>-sessions.yaml`` contains the conference sessions,
  the main talks on the agenda. For each session, it includes things like the
  title and abstract, and name and other info for the speaker(s).
* ``_data/<shortcode>-<year>-schedule.yaml`` contains the conference schedule.
  This includes the talks, but also peripheral activities like lightning talks, meals, the outing, and social event.
* ``conf/<shortcode>/<year>/`` contains the RST files used for rendering the
  conference website.
* ``include/conf/`` contains text snippets that are generally the same
  between conferences, or at least between conferences in the same location.
  Examples include the description of lightning talks, or the Portland hike.
* ``_templates/<year>/`` and ``_templates/include/`` contain HTML or RST
  templates used to render the conference pages. This includes the
  website design, navigation and snippets used in schedule rendering.
  From 2026 on, the design and the header menu live in
  ``_templates/conference/``. To start a new year, copy the previous year's
  ``_templates/<year>/`` folder.
* ``_data/community.yaml`` lists the upcoming conferences shown on the front
  page and the conferences page. Add a conference there once its site is up.

The YAML files are validated by the ``_scripts/validate-yaml.sh`` script, using
the schemas in ``_data/schema-*``. Every conference's files are checked.
Configs from 2026 on are checked against ``schema-config.yaml``; earlier
conferences keep the config they were written with, and are checked against
``schema-config-legacy.yaml``.


Typical conference workflow
---------------------------

The conference site changes as the conference goes through its stages. Most
of those changes are a flag in the general config file: the flags switch
pages on in the header menu, pick the buttons on the front page, and decide
which key dates the front page still shows. The lists below say what to do at
each stage, and what the site does in response.

* Create the initial conference website by copying the files from
  ``conf/<shortcode>/<year>/`` from the previous conference
  (chronologically, not the previous conference in the same location).
  You may need to update some reference to specific locations/years,
  and keep an eye on any FIXMEs or TODOs.
* In the initial conference website, set ``flaglanding``,
  to publish a simple landing page with the conference dates.
* Once decided, enter further details of the conference in the general config
  file, like sponsorship and ticket prices, and the dates under ``cfp`` and
  ``date``. Switch off ``flaglanding``.
  Review all conferences pages and activities first, to make sure they are
  correct, or TBA if not yet known. The front page now shows the key dates
  that are still to come: tickets on sale, call for proposals closing, talks
  and schedule announced, and the conference itself. Each one drops off the
  timeline once it has passed, so the dates need no further changes.
* When the sponsorship prospectus is ready, switch on ``flaghassponsors``.
  The front page offers "Sponsor the Conference".
* When the CFP opens, add the CFP details in the general conference config
  file, under ``cfp``, and switch on ``flagcfp``. This adds the Call for
  Proposals page to the menu, "Submit a Talk" to the front page buttons, and
  the closing date to the key dates. Once the CFP has closed, switch it off.
* As soon as tickets go on sale, switch on ``flagticketsonsale``. "Buy a
  Ticket" becomes the first button, and the tickets line leaves the key dates.
* When speakers have been selected, add their sessions to the
  ``_data/<shortcode>-<year>-sessions.yaml`` file.
  Then, switch on ``flagspeakersannounced`` for the Speakers page and button.
* When the schedule is ready, add it to the ``_data/<shortcode>-<year>-schedule.yaml``
  file and switch on ``flaghasschedule`` for the Schedule page and button.
* When the attendee guide is written, switch on ``flaghasattendeeguide``.
* At some point the conference sells out. Switch off ``flagticketsonsale``, and
  switch on ``flagsoldout``. The ticket button goes away.
* The day after ``date.ends``, the site switches to post-conference mode on
  its own: the key dates disappear and the buttons change to the recap, the
  videos and the photos. Set ``flagpostconf`` in the config only to override
  this, for example to keep the site in conference mode for a few days.
* When the photos are up, add the album URL to ``photos.album``. When the
  videos have been published on the Write the Docs YouTube channel, add the
  playlist URL to ``videos.playlist`` and switch on ``flagvideos``.

The site is rebuilt when a change is pushed, so a date-based change like the
switch to post-conference mode shows up at the next build.

Front page buttons
~~~~~~~~~~~~~~~~~~

The two buttons in the front page hero, and the two in the band above the
footer, are picked from the flags, so they follow the workflow above without
further edits. The template (``_templates/conference/buttons.html``) keeps two
ranked lists of candidate buttons, each shown only while its flag is on, and
shows the top two that apply.

Before and during the conference, in order:

1. Buy a Ticket (``flagticketsonsale`` on and ``flagsoldout`` off)
2. Submit a Talk (``flagcfp``)
3. See the Schedule (``flaghasschedule``)
4. See the Speakers (``flagspeakersannounced``)
5. Attendee Guide (``flaghasattendeeguide``)
6. Sponsor the Conference (``flaghassponsors``)
7. Date and ticket information (the welcome post; always available)

After the conference (``flagpostconf``), in order:

1. Watch the videos (``videos.playlist`` set)
2. Conference recap (the thanks post; always available)
3. Browse the photos (``photos.album`` set)

So a site with the CFP open and tickets not yet on sale shows "Submit a
Talk" and "Sponsor the Conference"; once tickets go on sale it shows "Buy a
Ticket" and "Submit a Talk"; and once the speakers are announced and the CFP
is closed, "Buy a Ticket" and "See the Speakers".

To choose the buttons by hand instead, add a ``buttons`` block to the config
(see below). Conferences up to 2026 do this.


General conference config file
------------------------------

The general conference config file contains most of the per-conference
settings, and is stored in ``_data/<shortcode>-<year>-config.yaml``
If you're setting up a new conference, the easiest may be to take a YAML
config file from the previous conference, and adjust it.

The items in the general conference config file are:

* ``name``: the dynamic part of the name of the conference, e.g. ``Portland``
  for Write the Docs Portland.
* ``shortcode``: the shortcode as used in file paths, config names, and other
  references to the conference, together with the year. Currently used are
  ``portland``, ``prague``, and ``australia``.
* ``year``: the conference year, e.g. ``2020``.
* ``city``: the city for the conference, e.g. ``Portland`` or ``Prague``.
* ``local_area``: the state or country for the conference, e.g. ``Oregon``
  or ``Czech Republic``.
* ``area``: the wider area for the conference. Currently used are
  ``North America``, ``Europe``, and ``Australia``.
* ``tz``: the timezone the conference is located in, e.g. ``PST`` or ``CEST``
  This is displayed in the website, so the format is free.
* ``tz_header`` and ``timezone``: only for a conference across timezones.
  ``tz_header`` lists more zones to show the schedule times in, e.g.
  ``CEST & EDT``, and ``timezone`` is the zone the schedule is written in, as
  a name computers know, e.g. ``America/Los_Angeles``.
* ``email``: general contact email for the conference.
* ``color``: the accent color for conference branding, e.g. ``blue`` for 2020.
* ``photos.default``: the default header image.
* ``photos.album``: the URL of the Flickr album with the conference photos,
  once they are up. Used for the "Browse the photos" button.
* ``buttons.top`` and ``buttons.bottom``: optional from 2027 on. Without
  them, the buttons on the top and bottom of the conference pages are picked
  from the flags, as described under `Front page buttons`_. With them, the
  lists are used as they are. Each button has two keys: ``text`` for
  the button text and ``link`` or ``link_absolute`` for a site-relative or
  an absolute link for the button. Top and bottom are often identical.
  Example::

    buttons:
      top:
         - text: Sponsor the conference
           link: /sponsors/prospectus
         - text: Submit a Talk
           link: /cfp
      bottom:
         - text: Sponsor the conference
           link: /sponsors/prospectus
         - text: Submit a Talk
           link: /cfp

* ``videos.playlist``: the URL of the YouTube playlist with the conference
  videos, once they are up. Used for the "Watch the videos" button.
* ``tickets``: the conference ticket prices. The keys, i.e. the names of the
  various sponsorship packages, are fixed and cannot be changed per conference.
  Example::

    tickets:
      corporate:
        price: $500
      independent:
        price: $275
      student:
        price: $100

* ``sponsorship``: the conference sponsorship prices. The keys are fixed and
  referred to in other places. Example::

    sponsorship:
      first:
        price: $900
      second:
        price: $2,500
      publisher:
        price: $5,000
      patron:
        price: $9,500
      keystone:
        price: $17,000

* ``sponsors``: confirmed conference sponsors, using the same keys as the
  pricing. Each sponsor has a name and a link to their website. Their logo
  must be stored in ``_static/img/sponsors/``. Leave out a tier that has no
  sponsors yet. Example::

    sponsors:
      patron:
        # logo must be in _static/img/sponsors/patron-sponsor.jpg/png
        - name: patron-sponsor
          link: http://www.example.com
      media:
        - name: media-sponsor-one
          link: http://www.example.com

* ``date``: the conference dates and days. Contains:
    * ``ends``: the last day of the conference as a date, e.g. ``2027-05-04``.
      Taken from the last of ``days`` when left out.
      The site switches to post-conference mode the day after.
    * ``tickets_live``: the month when tickets go on sale, e.g. ``2026-12``.
    * ``starts``: the date of the first of the ``days``, e.g.
      ``2027-05-01``.
    * ``days``: the conference days, in order, one per calendar day starting
      on ``starts``. Each day has a ``kind``: ``talks`` for a day of
      talks, or a name of its own for any other day, such as ``hike`` or
      ``community_day``. The schedule YAML lists the same days in the
      same order, each with its ``kind`` and its ``sessions``. Optional keys:

        * ``pre_conference``: set to ``true`` on a day before the conference
          proper, such as the hike, to leave it out of the conference dates.
        * ``summary``: a human readable summary of the event that day.
        * ``event``: the title shown on the index page. Defaults to the kind
          spelled out (``Community Day``), or ``Conference Day 1`` and so on
          for talk days.
        * ``icon``: the icon shown on the index page, e.g. ``hike``,
          ``writing``, ``conference`` or ``conversation``. Defaults to the
          icon named after the kind, or else the conference icon. The file
          ``_static/conf/images/icons/<icon>-<color>.svg`` must exist for
          the conference ``color``.
        * Times shown before the full schedule is published, as needed:
          ``hours``, ``unconference``, ``social``, ``reception`` and
          ``job_fair``.

      The site derives the weekday (``dotw``), the display date (``May 3``),
      the combined ``conference`` entry for the index page and ``ends`` from
      the list. It also derives the dates of the conference as a whole, so
      they are written nowhere else in the config: ``date.short``
      (``May 2-4, 2027``), ``date.main`` (the same in bold with the month
      spelled out) and ``date.month`` (``May``). Pages refer to days by kind rather than by position, so the
      same page works for every conference: ``date.hike``,
      ``date.community_day`` and ``date.talk_days[0]``,
      ``date.talk_days[1]`` and so on. For example,
      ``date.talk_days[0].dotw`` is the weekday of the first talk day. The
      schedule and virtual schedule pages include
      ``include/schedule-days.md`` and ``include/schedule-days-virtual.md``,
      which render every day from this list. A day in the list also turns on
      its page in the header menu, so there is no flag for the hike, the boat
      ride, Writing Day or Community Day.

      Conferences up to 2025 used positional ``day_one`` to ``day_four``
      keys, a hand-written ``conference`` entry and ``total_talk_days``
      instead; from 2026 on, ``days`` is required.
* ``about``: general conference background. Contains:
    * ``attendees``: the number of attendees.
    * ``summary``: a summary text for the conference.
    * ``venue``: a human readable textual description of the venue location.
    * ``photos``: a link to the conference photos (typically on Flickr).
    * ``mainroom``: the name of the main room.
    * ``unconfroom``: the name of the unconference room.
    * ``job_fair_room``: the location of the job fair.
    * ``projector_ratio``: the ratio for the projector, e.g. ``16:9``.
* ``cfp``: call for papers details. Contains:
    * ``url``: the URL to a google form with the CFP.
    * ``ends``: the date the CFP ends, e.g. ``2027-01-18``.
    * ``opens``: the month in which the CFP opens, e.g. ``2026-11``. Shown
      in the key dates until the CFP is open.
    * ``notification``: the date accepted speakers will be notified.
    * ``schedule_announced``: the date or month of the schedule
      announcement, e.g. ``2027-03``.

Dates in the config, here and under ``grants``, ``volunteer``, ``shirts`` and
the like, are written as ``2027-01-18``, and pages show them as
``January 18, 2027``. For something that has no day yet, such as when a form
opens, write the month as ``2026-12``, shown as ``December 2026``. To leave
out the year on a page, use ``{{ '{{' }} cfp.ends|without_year {{ '}}' }}``.

The file also includes a few true/false flags. Some of these don't change
as the conference is being planned. These are:

* ``flagwelcomewagon``: does the conference have a welcome wagon?

Others will change over time:

* ``flaglanding``: is the conference website only a landing page?
  Typically used for an early announcement of conference dates.
* ``flagticketsonsale``: are tickets on sale at this time?
* ``flagsoldout``: is the conference sold out?
* ``flagcfp``: is the CFP currently open?
* ``flagspeakersannounced``: have speakers been announced?
  This flag requires the ``_data/<shortcode>-<year>-sessions.yaml``
  file to exist, which lists the speakers/sessions.
* ``flaghasschedule``: is the schedule ready?
  This flag requires the``_data/<shortcode>-<year>-schedule.yaml``
  file to exist, which contains the schedule.
* ``flaghassponsors``: is the sponsorship prospectus ready?
* ``flaghasattendeeguide``: is the attendee guide written?
* ``flagpostconf``: has the conference ended? From 2027 on this is set from
  ``date.ends`` at build time; set it in the config only to override that.
* ``flagvideos``: are the conference videos published?


Sessions file
-------------

The sessions file contains the conference sessions, i.e. the talks, and
is stored in ``_data/<shortcode>-<year>-sessions.yaml``.

Each talk has the following attributes:

* ``title``: title of the talk
* ``abstract``: talk abstract
* ``slug``: talk slug - referenced in the schedule. Typically, the slug is
  a slugified version of the title, followed by the slugified speaker name.

* ``series``: the conference series, used for videos, e.g. ``Write the Docs PORTLAND``
* ``series_slug``: the slug of the series, used for videos
* ``year``: the year the talk was given, used for videos
* ``youtubeId``: the Youtube ID of the talk video, if published already
* ``speakers``: the speaker(s) for the talk, in a list of speakers with keys:
    * ``name``: full name of the speaker
    * ``slug``: slug of the speaker
    * ``twitter``: Twitter username
    * ``website``: URL of the speaker's website


Schedule file
-------------

The schedule file contains the conference schedule and is stored in
``_data/<shortcode>-<year>-schedule.yaml``. This is a mix of conference
talks, and other agenda items like "Switch Speakers" or "Lunch Break".

If you're writing a new conference schedule, it may be easier to start from
a copy of the schedule file of the same conference as last year, as they tend
to be quite similar.

From 2026 the file has one ``days`` list: the same days as ``date.days`` in
the config, in the same order, each with its ``kind`` and its ``sessions``:

.. code-block:: yaml

   days:
     - kind: community_day
       sessions:
         - time: "09:00"
           title: Doors open
     - kind: talks
       sessions:
         - time: "09:00"
           title: Welcome

Up to 2025, for conferences with a writing day, you must add a
``writing_day`` key. Then, a schedule for each main conference day, in the
form of ``talks_day1``, ``talks_day2``, and more if needed. There must be
one for each of the ``date.total_talk_days``.

Each item must have either a ``title`` or a ``slug``.
A title is used for free text schedule items, like "Snack Break". A slug is
used for conference talks, where the slug must match the slug of a session
in the ``_data/<shortcode>-<year>-sessions.yaml`` file. All sessions must
be in the schedule.

Timing
~~~~~~

The first item of every day must have a specific start time. The time of
other items can be provided in several ways:

* If an item has a specific time set, that is the time when the event is
  listed in the schedule.
* If an item does not have a specific time set, its start time is calculated
  from the duration of all previous items, up to the last item that had
  an explicit start time.

You can mix these methods in the schedule. An item without a duration or time
has a duration of zero. Note that all times in the config file must be written
as strings, i.e. with quotes around them, and in 24 hour time format.
The output format is determined by the ``time_format`` setting for the
conference, which can be ``24h`` or ``12h``. The first entry of the day will
include the conference timezone

In the example below, the talk days use explicit times for every item, the
writing day uses a mix. The writing day schedule would come out to:

* 8:00: Doors open: explicit time set
* 9:00: Helpdesk open: start of previous item (8:00) plus duration
  of previous item (1 hour)
* 9:00: Writing day introduction: start of previous item (9:00) plus duration
  of previous item, which is zero
* 9:15: Sponsor booths open: start of previous item (9:00) plus duration
  of previous item (15 minutes)
* 13:00: Lunch: explicit time set
* 17:00: Wrap up: explicit time set
* 17:15: End of Writing Day: start of previous item (17:00) plus duration
  of previous item (15 minutes)

In legacy conferences, only ``time`` was supported, always as a free form string.
The schedule generator uses legacy mode when ``time_format`` is not set in the
conference config.

Quick view of schedule
~~~~~~~~~~~~~~~~~~~~~~

The ``show-conf-schedule.py`` script in ``_scripts`` takes a shortcode and year,
and will show you the generated schedule. This can come in handy when adjusting
the schedule, to see all generated start times without building the
whole website.

Example
~~~~~~~

A schedule file for a very brief conference could look like::

    writing_day:
      - time: '8:00'
        duration: '1:00'
        title: Doors Open, Breakfast Served
      - title: 'Helpdesk open'
      - duration: '0:15'
        title: 'Writing day introduction'
      - title: 'Sponsor booths open'
      - time: '13:00'
        title: Lunch
      - time: '17:00'
        duration: '0:15'
        title: Wrap up
      - title: End of Writing Day

    talks-day1:
      - time: '8:00'
        title: Doors Open, Breakfast Served
      - time: '9:40'
        title: "<b>Unconference Starts (Lola's Room)</b>"
      - time: '9:40'
        slug: any-friend-of-the-docs-is-a-friend-of-mine-cultivating-a-community-of-documentation-advocates-heather-stenson
      - time: '10:40'
        title: '<b>Group Photo</b>'
      - time: '11:00'
        title: Day 1 wraps up

    talks-day2:
      - time: '8:00'
        title: Doors Open, Breakfast Served
      - time: '9:00'
        slug: draw-the-docs-alicja-raszkowska
      - time: '9:30'
        title: Switch Speakers
      - time: '9:40'
        title: "<b>Job Fair Starts (Lola's Room)</b>"
      - time: '9:40'
        slug: documentation-for-good-riona-macnamara
      - time: '10:00'
        title: "<b>Conference Ends</b> :("
