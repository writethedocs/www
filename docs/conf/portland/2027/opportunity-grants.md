---
template: {{year}}/generic.html
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
banner: _static/conf/images/photos/group-2026-55264515839.jpg
---

# Opportunity Grants

The Grant program for Write the Docs {{ city }} {{ year }} supports people who would otherwise not be able to attend the conference by covering ticket and/or attendance costs.
If you need support in paying for your ticket, travel or other costs, you can apply to our Opportunity Grant program.

All grants include a free conference ticket, and we can also help with typical costs such as travel and accommodation.
Applications are open to anyone who wants to attend Write the Docs, regardless of your experience level or background.
If you're unsure, please apply.

## Key dates

<div class="key-dates">
  <ol class="key-dates-list">
    {%- if grants.opens and not grants.url %}
    <li>
      <span class="key-date">{{ grants.opens|without_year }}</span>
      Grant applications open
    </li>
    {%- endif %}
    <li>
      <span class="key-date">{{ grants.ends|without_year }}</span>
      Grant applications due
    </li>
    <li>
      <span class="key-date">{{ grants.notification|without_year }}</span>
      Grant recipients notified
    </li>
    <li>
      <span class="key-date">{{ date.short|without_year }}</span>
      Conference in {{ city }}
    </li>
  </ol>
</div>

## Eligibility

Applications are open to anyone who wants to attend Write the Docs. We encourage anyone to apply who would otherwise have difficulty attending.

You are welcome to apply regardless of your experience level, background, or reason making it difficult for you to cover the cost.

You are welcome to apply, even if you have received a grant before from our conferences or any others.

We prioritize applications based on the overall impact that granting an application will have on the applicant, the Write the Docs community, and the applicant’s wider community and country. However, there are no requirements for you to meet. In other words, if you’re unsure, please apply.

Grant applicants, like all other participants in the Write the Docs community, are required to follow the [Code of Conduct](/conf/{{shortcode}}/{{year}}/code-of-conduct/).

{% if grants.url %}
```{button-link} {{ grants.url }}
:year: {{ year }}
Apply for an Opportunity Grant
```
{% endif %}

## What is Covered

**All grants include a free conference ticket.** This is the most common and possible grant for us to award. View our [ticket page](/conf/{{shortcode}}/{{year}}/tickets/) for what is included with a conference ticket.

We can assist with typical costs such as travel and accommodation, but you may request other costs you need covered to attend.

This list can include, but is not limited to:

- Travel (flights, gas, rideshare, etc.)
- Accommodations
- Meals
- Additional expenses (childcare, loss of wages, etc.)

The application form will ask for an estimate of your costs.

## Grant Amounts

The total amount of grant funds to be distributed is based upon sponsors and number of tickets sold. We will not know the full amount until we near the deadline. {% if grants.total %}For {{ year }}, we have {{ grants.total }} total to distribute for grant funds.{% else %}We'll announce the {{ year }} total closer to the deadline.{% endif %} There is no limit on the amount you request, but please consider this amount when making your request. We rarely fund only one individual and aim to use our budget for two or more people. We do not award partial grants.

## Are you part of a marginalized or underrepresented group in tech?

We encourage and may prioritize applications from people who are part of a marginalized or underrepresented group in tech. 

These groups include, but are not limited to:

- Women and other gender minorities of all expressions and identities; for example trans, agender, and non-binary people 
- People of color
- Sexuality minorities, including asexual people
- People with disabilities, both visible and invisible
- Neurodivergent people
- People with chronic illnesses or diseases
- Religious and ethnic minorities
- Age minorities (under ~21, over ~50)
- People experiencing poverty
- Homeless and home/food insecure people
- Caregivers of children or other dependents
- People who have experienced trauma and its aftermath (PTSD, anxiety, etc)
- People living with or recovering from substance abuse

You do not have to tell us which underrepresented group(s) you belong to.

**Note:** Grant applications will be seen only by the conference team, and we will never publish grant applications or publicly name grant recipients. You are of course free to share if you applied or received a grant yourself.

## Application

{% if grants.url %}
<iframe src="{{ grants.url }}?embedded=true" title="Opportunity grant application form" width="100%" height="850" frameborder="0" marginheight="0" marginwidth="0">Loading...</iframe>

You can also view [the application form]({{ grants.url }}) in its own page.
{% else %}
Grant applications are not yet open. Check back closer to the conference.
{% endif %}
