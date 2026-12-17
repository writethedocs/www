---
template: {{year}}/generic.html
banner: _static/conf/images/headers/2025/aus/au24-attendees.jpg
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
---

# Schedule

Write the Docs is more than a conference. Each year we organize a wide range of events so that people can come together, collaborate, and learn from each other in different ways.

{% if not flaghasschedule %}

**Full schedule will be released closer to the conference.** See the [schedule overview](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/#schedule-overview) for high level details.

{% else %}

All times are in [{{ tz }}](https://time.is/{{ tz }}).

```{contents}
:local:
:depth: 1
:backlinks: none
```

### Welcome Wagon introduction

Is this your first time at Write the Docs? Join us for an informal Introduction to Write the Docs, to the Welcome Wagon, and to other first-time conference attendees. We'll pass on some information about the conference specifically for first-timers and give everyone a chance to meet someone new.

- **Where**: {{about.unconfroom}}
- **Details**: [Attendee guide](/conf/{{shortcode}}/{{year}}/attendee-guide/)

<hr>

## {{date.talk_days[0].dotw}}, {{date.talk_days[0].date}}

<p>
{{ date.talk_days[0].summary }}
</p>

- Conference talks are held in {{about.venue}}
- Networking events is held in {{about.venue}}, {{about.unconfroom}}

{% if flaghasfood %}

*Morning tea, boxed lunch, and afternoon tea will be provided.*

{% endif %}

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

## Social Event

The official Write the Docs social! Expect a relaxed atmosphere where you can chat and network with your fellow documentarians.

Snacks and drinks (non-alcoholic & alcoholic) will be provided.

* **Where**: {{ about.social_venue }}
{% if not flaghasschedule %}
* **When**: **{{ date.talk_days[0].social }} {{ tz }}**
{% endif %}

<hr>

## {{date.talk_days[1].dotw}}, {{date.talk_days[1].date}}

<p>
{{ date.talk_days[1].summary }}
</p>

- Conference talks are held in {{about.venue}}
- Networking events is held in {{about.venue}}, {{about.unconfroom}}

{% if flaghasfood %}

*Morning tea, boxed lunch, and afternoon tea will be provided.*

{% endif %}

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
