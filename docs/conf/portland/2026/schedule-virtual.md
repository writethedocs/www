---
template: {{year}}/generic-iframe.html
---

# Virtual Schedule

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

<hr>

## {{date.talk_days[0].dotw}}, {{date.talk_days[0].date}}

{{ date.talk_days[0].summary }}

{% if flaghasschedule %}

```{raw} html
{% with day_schedule=date.talk_days[0].sessions %}
{% include "include/schedule2026.md" %}
{% endwith %}
```

{% else %}  
A detailed schedule will be announced soon.

{% endif %}

### Conference Talks

Talks are around 30 minutes, with moderated 5 minute Q&A.

- **Where**: Venueless virtual platform
{% if not flaghasschedule %}
- **When**: **{{ date.talk_days[0].hours }} {{ tz }}**
{% endif %}
- **Details**: [Speakers and talks](/conf/{{shortcode}}/{{year}}/speakers/)

### Social space

You can socialize with other virtual attendees in the various hallway channels.

## {{date.talk_days[1].dotw}}, {{date.talk_days[1].date}}

{{ date.talk_days[1].summary }}

{% if flaghasschedule %}

```{raw} html
{% with day_schedule=date.talk_days[1].sessions %}
{% include "include/schedule2026.md" %}
{% endwith %}
```

{% else %}  
A detailed schedule will be announced soon.

{% endif %}

### Conference Talks

Talks are around 30 minutes, with moderated 5 minute Q&A.

- **Where**: Venueless virtual platform
{% if not flaghasschedule %}
- **When**: **{{ date.talk_days[1].hours }} {{ tz }}**
{% endif %}
- **Details**: [Speakers and talks](/conf/{{shortcode}}/{{year}}/speakers/)

### Social space

You can socialize with other virtual attendees in the various hallway channels.

{% endif %}
