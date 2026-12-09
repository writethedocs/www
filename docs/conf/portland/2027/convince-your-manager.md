---
template: {{year}}/generic.html
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
banner: _static/conf/images/photos/git-workshop-55246478478.jpg
---

{% from "include/ticket-price.html" import price_until with context %}

# Convince Your Manager

Do you need help justifying why your manager should send you to Write the Docs? Do you need help convincing your community to submit a Community Day Project? Don’t worry – you’re not alone. Based on the experiences of some of our previous attendees, we’ve put together two sample emails and a list of resources below. Feel free to adapt and share with your employer and community to convince them that there are many benefits of attending!

<ul class="key-facts">
  <li><strong>{{ about.attendees }}</strong><span>attendees</span></li>
  <li><strong>{{ about.documentarians | round | int }}%</strong><span>write or manage docs</span></li>
  <li><strong>{{ about.manager_level | round | int }}%</strong><span>in a management role</span></li>
</ul>

## Sample email #1

### Convince your manager to send you to Write the Docs

Remember to change the things in [brackets]!

```text
FROM: [your name]

TO: [your employer or manager’s name]

SUBJECT: Professional Development: Documentation Community Conference

I’d like to attend Write the Docs {{ city }} from {{ date.short }}. This three-day event explores the art and science of documentation, and covers a diverse range of topics related to documentation in the software industry.

Write the Docs conferences bring together everyone who writes the docs – Tech Writers, Developers, Developer Relations, Customer Support – making the events an ideal networking opportunity. Each conference brings together around {{ about.attendees }} documentarians, most of them from companies in the software industry, and roughly 1 in 5 attendees holds a manager-level role.

There is a single track of talks, a parallel unconference event, and a Community Day with collaborative documentation projects. The sessions from last year (https://www.writethedocs.org/conf/{{shortcode}}/{{year-1}}/speakers/) will give you a good idea of the kinds of topics covered, many of which are relevant to my work. [Name two or three talks or topics that relate to our current projects.]

Costs:

- Conference ticket (https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/tickets/){% if flagticketsonsale or flagsoldout %} - {{ price_until(tickets.corporate) }}{% endif %}
- Virtual ticket (https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/virtual/), if travel isn't possible{% if flagticketsonsale or flagsoldout %} - {{ price_until(tickets.virtual_corporate) }}{% endif %}
- Flights - [amount]
- Hotel, [number] nights - [amount]
- Meals - [amount]
- Total - [amount]
{% if flagearlybird %}
Early bird prices go up on {{ tickets.early_bird_ends|without_year }}, so I’d like to book before then.
{% endif %}
Benefits:

- Discovering solutions to problems I’m facing at work
- Exposure to the latest ideas, techniques, and tools for software docs
- Opportunity to learn from the best doc teams in the industry
- Building professional connections with other documentarians

After the conference, I’ll share a write-up of what I learned with the team. All talks are published on the Write the Docs YouTube channel 2-3 weeks after the event, so the rest of the team can watch the ones that matter to us.

Thanks in advance, [your name]
```

### Corporate resources

When discussing how to pitch the conference, a few generally helpful tips emerged:

- Highlight specific talks that relate to ongoing projects at work (after talk line up has been announced).
- If your company is looking to hire another documentarian, the networking is an excellent resource.
- Attending raises the visibility of your company in the community. 
- Establishes your team's reputation for caring about their docs.
- Share info about previous conferences. View the [main page overview](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/) explaining Write the Docs, history, and schedule overview.

### Paying by invoice or purchase order

We offer a corporate concierge service if your company is unable to follow our regular ticket sales process through the website. We can offer payment by invoice, process purchase orders, bank transfers, fill in supplier registration forms, and offer other support. Your tickets will be issued after we have received payment.

The minimum purchase is three tickets{% if flagticketsonsale or flagsoldout %}, at {{ price_until(tickets.concierge) }} per ticket{% endif %}. Contact us at [{{email}}](mailto:{{email}}) for this service.

## Sample email #2

### Convince your manager or community to participate in Community Day



Remember to change the things in [brackets]!

```text
FROM: [your name]

TO: [your employer or community lead's name]

SUBJECT: Docs hackathon: Documentation Community Conference

I’d like to attend Write the Docs {{ city }} from {{ date.short }}. This three-day event explores the art and science of documentation, and covers a diverse range of topics related to documentation in the software industry. I am particularly interested in leading a project at Community Day. I believe this event can positively impact our project and community.

Community Day is modeled after the concept of “code sprints” or “hackathons”, which are common in open-source conferences. The primary goal is to bring interesting individuals into the same room and have them work towards a shared goal; in this case the goal is creating or improving documentation or other related projects.

Costs:

- Conference ticket (https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/tickets/){% if flagticketsonsale or flagsoldout %} - {{ price_until(tickets.corporate) }}{% endif %}
- Virtual ticket (https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/virtual/), if travel isn't possible{% if flagticketsonsale or flagsoldout %} - {{ price_until(tickets.virtual_corporate) }}{% endif %}

Community Day Benefits:

- Introduce our project and community to a new audience and demographic in our industry
- Get highlighted as a project in the conference blog and announcements (must submit online by {{ community_day.project_deadline }})
- Onboard documentation enthusiasts to increase the likelihood of post-conference contributions
- Strategically tackle documentation tickets and requests
- Update existing documentation
- Peer review new and existing documentation

Conference Benefits:

- Exposure to the latest ideas, techniques, and tools for software docs
- Opportunity to learn from the best doc teams in the industry
- Building professional connections with other documentarians

Bringing our project to Community Day benefits us as a community. It gives us the opportunity to improve our documentation and create a more inclusive project.

Thanks in advance, [your name]
```

### Community Day resources

When discussing how to pitch Community Day, a few helpful tips emerged:

- Highlight specific projects from [last year's project list.](https://www.writethedocs.org/conf/portland/{{year-1}}/writing-day/#project-list)
- If your community is looking for regular documentation contributions, this is a great place to onboard potential contributors and editors.
- Attending raises the visibility of your company in the community. 
- Establishes your team's reputation for caring about their docs.
- Review the [tips for leading a project](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/community-day/#lead-a-project) at Community Day.
- Share info about previous conferences. View the [main page overview](https://www.writethedocs.org/conf/{{shortcode}}/{{year}}/) explaining Write the Docs, history, and schedule overview.
