---
template: {{year}}/generic.html
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
banner: _static/conf/images/photos/auditorium-day-1-55249270408.jpg
---

{% from "include/ticket-price.html" import ticket_row with context %}

# Tickets

{% if flagticketsonsale %}

{.ticket-status}
Tickets are on sale now! We're excited to invite you to our {{ year }} conference in {{ city }}, on {{ date.main }}.{% if flagearlybird %} Early bird prices go up on {{ tickets.early_bird_ends|without_year }}.{% endif %} Virtual tickets are always the same price.

```{button-link} https://ti.to/writethedocs/write-the-docs-{{shortcode}}-{{year}}
:year: {{ year }}
Buy your ticket
```

{% if shirts and flaghasshirts %}

Conference shirts are also available. See the [Official conference shirts](#official-conference-shirts) section below for details.

{% endif %}

{% elif flagsoldout %}

{.ticket-status}
Tickets are sold out! Thank you to everyone who is joining us for our {{ year }} conference in {{ city }}, on {{ date.main }}.

{% if tickets.waiting_list %}

If someone cancels, we release their ticket to the waiting list:

```{button-link} {{ tickets.waiting_list }}
:year: {{ year }}
Join the waiting list
```

{% endif %}

{% else %}

{.ticket-status}
**Tickets are not on sale yet.** They will be available in {{ date.tickets_live }}, for our {{ year }} conference in {{ city }} on {{ date.main }}.

```{button-link} /conf/{{shortcode}}/{{year}}/news/#join-our-mailing-list
:year: {{ year }}
Join our mailing list for ticket updates
```

{% endif %}

Write the Docs {{ name }} {{ year }} is a hybrid conference, which you can attend in person or virtually.

**In-person tickets include:**

- Entry to all conference events and activities
- Snacks and drinks on event days (Sunday-Tuesday)
- Welcome Reception and Social Event with light snacks and drinks
- Wifi throughout the event
- Meeting lots of fantastic people in a spacious, inviting venue
- Access to the virtual platform

**Virtual tickets include:**

- Watching all talks and Q&A sessions on the main stage live
- Submitting live Q&A questions for speakers
- A virtual hallway track and chat so you can network with other remote attendees
- A virtual Unconference track

Learn more about the [virtual attendance experience](/conf/{{shortcode}}/{{year}}/virtual/).

All attendees, in person or virtual, are required to abide by our [Code of Conduct](https://www.writethedocs.org/code-of-conduct/).

{% if not flagticketsonsale and not flagsoldout %}
**Tickets will be available in {{ date.tickets_live }}.**
{% endif %}

## Ticket types

{% set price_columns = 3 if flagearlybird else 2 %}
<table class="benefit-matrix ticket-table">
{% if flagticketsonsale or flagsoldout %}
<thead>
  <tr>
    <th scope="col">Ticket</th>
    {% if flagearlybird %}<th scope="col">Early bird</th><th scope="col">From {{ tickets.early_bird_ends|without_year }}</th>{% else %}<th scope="col">In-person</th>{% endif %}
    <th scope="col">Virtual</th>
    {% if flagticketsonsale %}<th scope="col"></th>{% endif %}
  </tr>
</thead>
{% endif %}
<tbody>
{% call ticket_row('student-unemployed', 'Student/Unemployed', tickets.student, tickets.virtual_student) %}
Purchase this ticket if you are currently enrolled as a student, or don't currently have a source of income.
{% endcall %}
{% call ticket_row('independent', 'Independent', tickets.independent, tickets.virtual_independent) %}
Purchase this ticket if you are paying for yourself, or if you work at a non-profit, a government, or a company with fewer than 10 employees.
{% endcall %}
{% call ticket_row('corporate', 'Corporate', tickets.corporate, tickets.virtual_corporate) %}
Purchase this ticket if a company is paying for your attendance. Companies interested in sponsorship can also receive tickets to the conference with a sponsorship package.
If your company needs to pay by invoice or purchase order, see <a href="/conf/{{shortcode}}/{{year}}/convince-your-manager/#paying-by-invoice-or-purchase-order">how to buy tickets as a company</a>.
{% endcall %}
<tr id="opportunity-grants">
  <th scope="row">
    <strong>Opportunity Grants</strong>
    <p>If you need support in paying for your ticket, travel or other costs, you can apply to our Opportunity Grant program.</p>
  </th>
  {% if flagticketsonsale or flagsoldout %}
  {% if grants and grants.ends and grants.url %}
  <td class="apply" colspan="{{ price_columns }}">You can apply until <strong>{{ grants.ends }}, 11:59 PM {{ tz }}</strong>.</td>
  {% if flagticketsonsale %}<td class="buy">{{ button_link('/conf/' ~ shortcode ~ '/' ~ year ~ '/opportunity-grants/', 'Apply', year, wrap=False, new_tab=False) }}</td>{% endif %}
  {% else %}
  <td class="apply" colspan="{{ price_columns + (1 if flagticketsonsale else 0) }}">Grant applications will open soon.</td>
  {% endif %}
  {% endif %}
</tr>
</tbody>
</table>

{% if shirts and flaghasshirts %}

<div class="ticket" id="official-conference-shirts">
  <h2>
    <strong>Official conference shirts</strong>
  </h2>
  <p>
    You can now visit our Write the Docs {{ name }} {{ year }} Pop-Up Shop and order this year's branded shirt. The campaign will run until <strong>{{ shirts.ends }}</strong>.
  </p>
  <p>{{ button_link(shirts.url, 'Buy ' ~ name ~ ' ' ~ year ~ ' Shirt', year, wrap=False) }}</p>
</div>
{% endif %}

## Refund policy

Refunds are offered with a 10% processing fee, up to 2 weeks before the conference.
This includes changing your in-person ticket to virtual, where we will refund the price difference,
minus the processing fee.

If you need to cancel your ticket for health or visa reasons, we will offer a 100% refund.

## Frequently asked questions

### Can I transfer my ticket to someone else?

Yes, at any time. Email us at [{{email}}](mailto:{{email}}) with their name and email address.

### Can my company pay by invoice or purchase order?

Yes. See [paying by invoice or purchase order](/conf/{{shortcode}}/{{year}}/convince-your-manager/#paying-by-invoice-or-purchase-order) on the Convince Your Manager page.

### Can I get a certificate of attendance?

We provide a certificate of attendance on request after the conference. Email us at [{{email}}](mailto:{{email}}) and we will send you one.

### Do I need a visa to attend?

{{ city }} is in the United States, so you may need a visa or an ESTA depending on where you are travelling from. Check the [U.S. Department of State website](https://travel.state.gov/content/travel/en/us-visas.html) for what applies to you, and apply early. If you need an invitation letter for your application, email us at [{{email}}](mailto:{{email}}) after buying your ticket. If your visa is refused, we refund your ticket in full.
