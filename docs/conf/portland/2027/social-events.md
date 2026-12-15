---
template: {{year}}/generic.html
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
banner: _static/conf/images/photos/reception-table-55248577768.jpg
---

# Social Events

Write the Docs is a community conference,
which means a big part of the experience is meeting and getting to know other documentarians.
Along with the talks and Unconference sessions,
we have a few social events planned to help you connect with other attendees.

## Sunday reception

We encourage everyone to drop by on Sunday evening for the conference reception.
This is a great chance to meet other attendees,
and make sure you know your way around the conference venue.

- **When:** {{ date.community_day.dotw }}, {{ date.community_day.date }}, in the evening
- **Where:** {{about.venue}}, 1st floor
- **Cost:** Included in your in-person ticket

*Both alcoholic and non-alcoholic drinks and snacks will be provided.*

{% if social_events.reception_sponsor %}
{% set sponsor = sponsors|find_sponsor(social_events.reception_sponsor) %}
### Sponsored by

{% with sponsored = "The Sunday Reception is" %}{% include "include/sponsored-by.md" %}{% endwith %}
{% endif %}

## Monday night social

Join us for our Monday night social event! This is a great chance to meet more of your fellow documentarians 
and chat about the conference in a relaxed atmosphere.

- **When:** {{ date.talk_days[0].dotw }}, {{ date.talk_days[0].date }}, in the evening
- **Where:** {% if about.social_venue and about.social_venue != 'TBD' %}{{about.social_venue}}{% else %}Venue announced closer to the conference{% endif %}
- **Cost:** Included in your in-person ticket

*Both alcoholic and non-alcoholic drinks and snacks will be provided.*

{% if social_events.social_sponsor %}
{% set sponsor = sponsors|find_sponsor(social_events.social_sponsor) %}
### Sponsored by

{% with sponsored = "The Monday Night Social is" %}{% include "include/sponsored-by.md" %}{% endwith %}
{% endif %}
