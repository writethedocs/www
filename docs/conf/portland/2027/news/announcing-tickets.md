---
template: {{year}}/generic.html
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
---

```{post} December 9, 2026
:tags: {{shortcode}}-{{year}}, website, tickets, grants, volunteers, cfp, sponsors
```

# Tickets on Sale for Write the Docs {{city}} {{year}}

Happy December, documentarians!

We're thrilled to announce that tickets are now available, with [early bird pricing](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/tickets/), for Write the Docs {{city}} {{year}}!

We'd love to see you at our 15th annual conference in {{city}}, where you can meet fellow documentarians, learn new skills, and get inspired.

## Early Bird Pricing 

This year, we’re offering early bird pricing, and it's the same as last year's cost: 

- Corporate: {{ tickets.corporate.early_price }}
- Independent: {{ tickets.independent.early_price }}
- Student/unemployed: {{ tickets.student.early_price }}

On {{ tickets.early_bird_ends|without_year }}, prices will go up to:

- Corporate: {{ tickets.corporate.price }}
- Independent: {{ tickets.independent.price }}
- Student/unemployed: {{ tickets.student.price }}

We always aim to keep ticket prices low to make the event accessible to as many people as possible.
We have kept prices the same for the past 3 years,
but the costs for venue, food, and many other things continue to go up.
We are experimenting with early bird pricing this year as a way to soften the price increase.


<div style="margin: 2em 0;">
<table border="0" cellpadding="0" cellspacing="0" style="background-color:rgb({{ rgb }}); border:1px solid #4a4a4a; border-radius:5px;">
<tr>
   <td align="center" valign="middle" style="color:#FFFFFF; font-family:Helvetica, Arial, sans-serif; font-size:16px; font-weight:bold; letter-spacing:-.5px; line-height:150%; padding-top:15px; padding-right:30px; padding-bottom:15px; padding-left:30px;">
      <a href="https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/tickets/" target="_blank" style="color:#FFFFFF; text-decoration:none; border-bottom: none;">Get your early bird ticket</a>
   </td>
</tr>
</table>
</div>

## Website is Live

Our [event website](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/) offers detailed information about our conference events - Speaker Talks, Community Day, Unconference, Lightning Talks, and more! We also offer opportunities to connect outside of the conference programming through our Welcome Reception and Conference Social.

View our [event homepage](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/) for a schedule overview, and stay tuned for more updates.

## Opportunity Grants

Interested in attending but need extra financial support? We strive to provide an accessible conference for folks of all backgrounds to join. Our opportunity grant application is now open.

Visit our [Opportunity Grants page](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/opportunity-grants/) for more information, or [click here to apply](https://docs.google.com/forms/d/e/1FAIpQLSdHbn-q-PotOj243Fr8TDbKcEjx5wx6pMLzkhC0IJi1nTZvsQ/viewform).

## Volunteers

Want to help out and attend for free? Volunteer with us this year! Our volunteers make the conference possible. It's a great way to get more involved in Write the Docs with an amazing group of people.

Visit our [Volunteer page](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/volunteer/) to learn more, or [click here to sign up](https://docs.google.com/forms/d/e/1FAIpQLSfg4roGlnq-ekmzISy8Kea25gfL_psmgF8adLrGAidHuEn7Rw/viewform).

## Call for Proposals

Our Call for Proposals is still open. We'd love to see you onstage this year!

The [Call for Proposals](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/cfp/) page has details, and all the information you need to submit a talk.

**Submit your talk by {{ cfp.ends }}!**

## Thanks to our Sponsors

We appreciate the support of our sponsors. Thank you to the following companies:

```{eval-rst}
.. datatemplate::
   :source: /_data/{{shortcode}}-{{year}}-config.yaml
   :template: {{year}}/sponsors-simplelist.rst
```

Your company can [become a sponsor](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/sponsors/prospectus/) today!

We're excited to see everyone in {{city}} in May.
