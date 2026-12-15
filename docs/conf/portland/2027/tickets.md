---
template: {{year}}/generic.html
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
banner: _static/conf/images/photos/auditorium-day-1-55249270408.jpg
---

{% from "include/ticket-price.html" import price, heading_price, early_bird_line, price_until with context %}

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


<div class="ticket" id="student-unemployed">
  <h2>
    <strong>Student/Unemployed{% if flagticketsonsale or flagsoldout %}:{% endif %}</strong>{% if flagticketsonsale or flagsoldout %} <span class="ticket-price">{{ heading_price(tickets.student) }} in-person</span> <span class="ticket-price">{{ heading_price(tickets.virtual_student) }} virtual</span>{% endif %}
  </h2>
  {% if flagticketsonsale or flagsoldout %}
  {{ early_bird_line(tickets.student, tickets.virtual_student) }}
  {% endif %}
  <p>
    Purchase this ticket if you are currently enrolled as a student, or don't currently have a source of income.
  </p>
  {% if flagticketsonsale %}
  <p>{{ button_link('https://ti.to/writethedocs/write-the-docs-' ~ shortcode ~ '-' ~ year, 'Buy Student or Unemployed Ticket', year, wrap=False) }}</p>
  {% endif %}
</div>

<div class="ticket" id="independent">
  <h2>
    <strong>Independent{% if flagticketsonsale or flagsoldout %}:{% endif %}</strong>{% if flagticketsonsale or flagsoldout %} <span class="ticket-price">{{ heading_price(tickets.independent) }} in-person</span> <span class="ticket-price">{{ heading_price(tickets.virtual_independent) }} virtual</span>{% endif %}
  </h2>
  {% if flagticketsonsale or flagsoldout %}
  {{ early_bird_line(tickets.independent, tickets.virtual_independent) }}
  {% endif %}
  <p>
    Purchase this ticket if you are paying for yourself, or if you work at a non-profit, a government, or a company with fewer than 10 employees.
  </p>
  {% if flagticketsonsale %}
  <p>{{ button_link('https://ti.to/writethedocs/write-the-docs-' ~ shortcode ~ '-' ~ year, 'Buy Independent Ticket', year, wrap=False) }}</p>
  {% endif %}
</div>

<div class="ticket" id="corporate">
  <h2>
    <strong>Corporate{% if flagticketsonsale or flagsoldout %}:{% endif %}</strong>{% if flagticketsonsale or flagsoldout %} <span class="ticket-price">{{ heading_price(tickets.corporate) }} in-person</span> <span class="ticket-price">{{ heading_price(tickets.virtual_corporate) }} virtual</span>{% endif %}
  </h2>
  {% if flagticketsonsale or flagsoldout %}
  {{ early_bird_line(tickets.corporate, tickets.virtual_corporate) }}
  {% endif %}
  <p>
    Purchase this ticket if a company is paying for your attendance. Companies interested in sponsorship can also receive tickets to the conference with a sponsorship package.
    If your company needs to pay by invoice or purchase order, see <a href="/conf/{{shortcode}}/{{year}}/convince-your-manager/#paying-by-invoice-or-purchase-order">how to buy tickets as a company</a>.
  </p>
  {% if flagticketsonsale %}
  <p>{{ button_link('https://ti.to/writethedocs/write-the-docs-' ~ shortcode ~ '-' ~ year, 'Buy Corporate Ticket', year, wrap=False) }}</p>
  {% endif %}
</div>

<div class="ticket">
  <h2>
    <strong>Opportunity Grants</strong>
  </h2>
  <p>
    If you need support in paying for your ticket, travel or other costs, you can apply to our Opportunity Grant program.
  </p>
  {% if grants and grants.ends and grants.url %}
  <p>
    You can apply until <strong>{{ grants.ends }}, 11:59 PM {{ tz }}</strong> on <a href="https://www.writethedocs.org/conf/{{ shortcode }}/{{ year }}/opportunity-grants/">our website</a>.
  </p>
  {% else %}
  <p>
    Grant applications will open soon.
  </p>
  {% endif %}
</div>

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
