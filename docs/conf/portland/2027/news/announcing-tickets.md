---
template: {{year}}/generic.html
banner: _static/conf/images/photos/badge-pickup-55245739972.jpg
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
---

```{post} December 9, 2026
:tags: {{shortcode}}-{{year}}, website, tickets, grants, volunteers, cfp, sponsors
```

# Tickets on Sale for Write the Docs {{city}} {{year}}

Happy December, documentarians!

We're thrilled to announce that tickets are now available, with [early bird pricing](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/tickets/), for Write the Docs {{city}} {{year}}!

We'd love to see you at our 15th annual conference in {{city}}, where you can meet fellow documentarians, learn new skills, and get inspired.

## Early bird pricing 

This year, we’re offering early bird pricing, and it's the same as last year's cost: 

- Corporate: {{ tickets.corporate.early_price }}
- Independent: {{ tickets.independent.early_price }}
- Student/unemployed: {{ tickets.student.early_price }}

On {{ tickets.early_bird_ends|without_year }}, prices will go up to:

- Corporate: {{ tickets.corporate.price }}
- Independent: {{ tickets.independent.price }}
- Student/unemployed: {{ tickets.student.price }}

Can't make it to {{city}}? [Virtual tickets](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/virtual/) are always the same price:

- Corporate: {{ tickets.virtual_corporate.price }}
- Independent: {{ tickets.virtual_independent.price }}
- Student/unemployed: {{ tickets.virtual_student.price }}

We always aim to keep ticket prices low to make the event accessible to as many people as possible.
We have kept prices the same for the past 3 years,
but the costs for venue, food, and many other things continue to go up.
We are experimenting with early bird pricing this year as a way to soften the price increase.

```{button-link} https://ti.to/writethedocs/write-the-docs-{{shortcode}}-{{year}}
:year: {{ year }}
Get your early bird ticket
```

## Our full website is live

Our [event website](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/) offers detailed information about our conference events - Speaker Talks, Community Day, Unconference, Lightning Talks, and more! We also offer opportunities to connect outside of the conference programming through our Welcome Reception and Conference Social.

The biggest change from last year is that we're renaming Writing Day to Community Day. It has grown from a single set of projects to a number of different activities over the years, so we wanted to expand the scope and concept. We're still working on how everything fits together, but we're excited to have even more happening on Sunday this year.

View our [event homepage](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/) for a schedule overview, and stay tuned for more updates.

## Opportunity Grants

Interested in attending but need extra financial support? We strive to provide an accessible conference for folks of all backgrounds to join. Our opportunity grant application is now open.

Visit our [Opportunity Grants page](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/opportunity-grants/) for more information, or [click here to apply](https://docs.google.com/forms/d/e/1FAIpQLSdHbn-q-PotOj243Fr8TDbKcEjx5wx6pMLzkhC0IJi1nTZvsQ/viewform).

## Volunteers

Want to help out and attend for free? Volunteer with us this year! Our volunteers make the conference possible. It's a great way to get more involved in Write the Docs with an amazing group of people.

Visit our [Volunteer page](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/volunteer/) to learn more, or [click here to sign up](https://docs.google.com/forms/d/e/1FAIpQLSfg4roGlnq-ekmzISy8Kea25gfL_psmgF8adLrGAidHuEn7Rw/viewform).

## Call for proposals

Our Call for Proposals is still open. We'd love to see you onstage this year!

The [Call for Proposals](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/cfp/) page has details, and all the information you need to submit a talk.

**Submit your talk by {{ cfp.ends }}!**

## Thanks to our sponsors

We appreciate the support of our sponsors. Thank you to the following companies:

```{eval-rst}
.. datatemplate::
   :source: /_data/{{shortcode}}-{{year}}-config.yaml
   :template: {{year}}/sponsors-simplelist.rst
```

Your company can [become a sponsor](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/sponsors/prospectus/) today!

We're excited to see everyone in {{city}} in May.
