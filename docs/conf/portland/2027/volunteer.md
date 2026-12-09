---
template: {{year}}/generic.html
banner: _static/conf/images/photos/registration-desk-55266531275.jpg
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
---

# Volunteer Information

We are looking for volunteers to provide support with a variety of conference roles - registration, Community Day, Unconference, and talk timer.

Each individual must volunteer for two or more 3-4 hour shifts to receive a **free ticket** to the conference.

{% if volunteer.form_url %}
Complete the form below to sign up to volunteer. We will close the form once volunteer capacity is reached. Another form will be sent out once the speaker schedule is released.

```{button-link} {{ volunteer.form_url }}
:year: {{ year }}
Sign up to volunteer
```
{% else %}
Our volunteer sign up form will open soon. We will close the form once volunteer capacity is reached. Another form will be sent out once the speaker schedule is released.
{% endif %}

## Key dates

<div class="key-dates">
  <ol class="key-dates-list">
    {%- if volunteer.opens and not volunteer.form_url %}
    <li>
      <span class="key-date">{{ volunteer.opens|without_year }}</span>
      Volunteer applications open
    </li>
    {%- endif %}
    <li>
      <span class="key-date">{{ volunteer.applications_close }}</span>
      Volunteer applications close
    </li>
    <li>
      <span class="key-date">{{ volunteer.schedule_signup_close }}</span>
      Volunteer schedule sign up closes
    </li>
    <li>
      <span class="key-date">End of March</span>
      Volunteer schedule emailed
    </li>
    <li>
      <span class="key-date">{{ date.short|without_year }}</span>
      Conference in {{ city }}
    </li>
  </ol>
</div>

## Volunteer roles

Community Day
: Assist the Community Day coordinator, direct attendees to specific tables, and support project leads with logistical questions.

Registration
: Check in attendees, provide general information inquiries, answer venue questions, and field other requests or direct individuals to the correct staff member who can provide support.

Unconference
: Assist the Unconference coordinator, help folks sign up to host a session, maintain an updated schedule, direct individuals and groups to their tables, and keep tables looking neat.

Talk Timer
: Keep time for the speaker. Sit in the audience and use signs to signal remaining time.

## Will travel assistance be provided?

Unfortunately, we cannot offer travel assistance to volunteers. We encourage you to apply for the Opportunity Grant. [View grant application here!](https://www.writethedocs.org/conf/{{ shortcode }}/{{ year }}/opportunity-grants/) 

Contact <katie@writethedocs.org> with any additional questions.

## Volunteer sign up form

{% if volunteer.form_url %}
<iframe src="{{ volunteer.form_url }}?embedded=true" width="100%" height="850" frameborder="0" marginheight="0" marginwidth="0">Loading...</iframe>

You can also view [the volunteer form]({{ volunteer.form_url }}) in its own page.
{% else %}
The volunteer sign up form is not yet open. Check back closer to the conference.
{% endif %}
