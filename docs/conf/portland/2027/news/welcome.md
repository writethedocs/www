---
template: {{year}}/generic.html
banner: _static/conf/images/photos/group-2026-55264515839.jpg
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
---

```{post} September 15, 2026
:tags: {{shortcode}}-{{year}}
```

# Save the Date: Write the Docs {{ city }} {{ year }}

Greetings [documentarians](/documentarians/),

**Write the Docs {{ city }} {{ year }} will be held {{ date.short }}**, back at {{ about.venue }}. We hope you're getting excited -- we certainly are! It's going to be another wonderful year full of great conversations and interesting talks.

## Call for Proposals

Every year, Write the Docs invites people from all across our community to come up on stage to share their insights and experience. Whether you've been writing documentation for decades or you've just started this year, we want to hear from you!

**Our CFP opens in {{ cfp.opens }}.** In the meantime, start thinking about what you'd like to talk about, or take a look at [previous years' talks](/conf/{{ shortcode }}/{{ year - 1 }}/speakers/) for inspiration. If there's something you'd really like to see a talk on this year, submit a proposal on it, or encourage a documentarian you know to share their area of expertise.

## Tickets

Tickets will officially go on sale in {{ date.tickets_live }}. As with previous years, we have tiered pricing, and prices will be similar to last year.

We keep ticket prices low so the conference is accessible to the widest range of people possible. As always, we also offer options to get free or reduced tickets:
- We have many opportunities for volunteers who want to help make the conference happen and get a free ticket for their time.
- We will be running our Opportunity Grants program again for those who need financial assistance to attend. Note that you are not required to do volunteer tasks at the conference to be able to apply for an Opportunity Grant.

## Sponsorship

Our [sponsorship prospectus](/conf/{{ shortcode }}/{{ year }}/sponsors/prospectus/) is available now. Sponsoring is a great way to support the community and connect with documentarians.

We've updated the prospectus quite a bit this year,
making the plans easier to compare,
and adding some more information from the attendee survey last year.
Please do reach out if your company would be a good fit and we can work together to create a good experience for both your organization and our attendees.

```{button-link} /conf/{{ shortcode }}/{{ year }}/sponsors/prospectus/
:year: {{ year }}
View the sponsorship prospectus
```

## Stay Updated

Want to find out what's happening with the conference, or enjoy our monthly community newsletter? Sign up to one or more of our [mailing lists](/conf/{{ shortcode }}/{{ year }}/news/#join-our-mailing-list). Your information will never be shared with anyone, and you can unsubscribe at any time. If you got this via email, you're already subscribed :)

Want to connect with other documentarians in real-time? Join our [Slack](/slack/), and get excited with other attendees in the `#wtd-conferences` channel.

## Thanks to our sponsors

We appreciate the support of our sponsors. Thank you to the following companies:

```{eval-rst}
.. datatemplate::
   :source: /_data/{{shortcode}}-{{year}}-config.yaml
   :template: {{year}}/sponsors-simplelist.rst
```

## See you in {{ city }}

We hope you will join us in {{ city }} for the 15th (!!) annual Write the Docs {{ city }} conference. Whether as a speaker, attendee, or sponsor, you can bet it will be another delightful year. In the meantime, mark your calendars and start getting excited!
