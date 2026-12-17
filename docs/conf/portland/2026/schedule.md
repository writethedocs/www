---
template: {{year}}/generic.html
banner: _static/conf/images/headers/2026/schedule.jpg
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
---

# Schedule

Write the Docs is more than a conference. Each year we organize a wide range of events so that people can come together, collaborate, and learn from each other in different ways.

{% if not flaghasschedule %}

**Full schedule will be released closer to the conference.** See the [schedule overview](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/#schedule-overview) for high level details.

{% else %}

All times are in [{{ tz }}](https://time.is/{{ tz | replace(' ', '_') }}).

```{contents}
:local:
:depth: 1
:backlinks: none
```

{% if flaghashike or flaghasboat %}

## {{date.hike.dotw}}, {{date.hike.date}}

{% if flaghasschedule %}

```{raw} html
{% with day_schedule=date.hike.sessions %}
{% include "include/schedule2026.md" %}
{% endwith %}
```

{% endif %}

{% endif %}

<hr>

## {{date.writing_day.dotw}}, {{date.writing_day.date}}

{% if flaghasschedule %}

```{raw} html
{% with day_schedule=date.writing_day.sessions %}
{% include "include/schedule2026.md" %}
{% endwith %}
```

{% else %}  
A detailed schedule will be announced soon.

{% endif %}

<hr>

## {{date.talk_days[0].dotw}}, {{date.talk_days[0].date}}

{% if flaghasschedule %}

```{raw} html
{% with day_schedule=date.talk_days[0].sessions %}
{% include "include/schedule2026.md" %}
{% endwith %}
```

{% else %}  
A detailed schedule will be announced soon.

{% endif %}

<hr>

## {{date.talk_days[1].dotw}}, {{date.talk_days[1].date}}

{% if flaghasschedule %}

```{raw} html
{% with day_schedule=date.talk_days[1].sessions %}
{% include "include/schedule2026.md" %}
{% endwith %}
```

{% else %}  
A detailed schedule will be announced soon.

{% endif %}

{% endif %}
