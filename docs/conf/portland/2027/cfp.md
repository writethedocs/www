---
template: {{year}}/generic.html
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
banner: _static/conf/images/photos/talk-stage-chart-55259717770.jpg
---

# Call for Proposals

{% if flagcfpclosed and not flagcfp %}The call for proposals for our {{ year }} **in-person** {{ city }} conference, on {{date.main}}, closed on {{ cfp.ends }}. Thanks to everyone who submitted a talk! We'll let speakers know by {{ cfp.notification }}, and announce the schedule in {{ cfp.schedule_announced }}.{% else %}It's that time of year again: We're now accepting talk proposals for our next **in-person** {{ city }} conference, on {{date.main}}. Like last year, we're also accepting a few pre-recorded talks by remote speakers.{% endif %}

Every year, Write the Docs invites people from all across our community to come up on stage to share their insights and experience. Whether you've worked on documentation for decades or you've just started this year, we want to hear from you! Read on to learn more about the goals of the conference and what we look for in talk proposals.

{% if flagcfp %}

Ready to submit your talk? You can do that here:

```{button-link} {{ cfp.url }}
:year: {{ year }}
Submit your proposal
```

## Key dates

Mark your calendars:

<div class="key-dates">
  <ol class="key-dates-list">
    <li>
      <span class="key-date">{{ cfp.ends|without_year }}</span>
      Proposals due by 11:59 PM {{ tz }}
    </li>
    <li>
      <span class="key-date">{{ cfp.notification|without_year }}</span>
      Speakers notified
    </li>
    {%- if cfp.schedule_announced %}
    <li>
      <span class="key-date">{{ cfp.schedule_announced|without_year }}</span>
      Schedule announced
    </li>
    {%- endif %}
    {%- if cfp.speaker_tickets_by == cfp.video_by %}
    <li>
      <span class="key-date">{{ cfp.speaker_tickets_by|without_year }}</span>
      Pre-recorded talks due
    </li>
    {%- else %}
    <li>
      <span class="key-date">{{ cfp.speaker_tickets_by|without_year }}</span>
      Additional speaker info due
    </li>
    <li>
      <span class="key-date">{{ cfp.video_by|without_year }}</span>
      Pre-recorded talks due
    </li>
    {%- endif %}
    <li>
      <span class="key-date">{{ cfp.slides_by|without_year }}</span>
      Slides due for our captioners
    </li>
    <li>
      <span class="key-date">{{ date.conference.date }}</span>
      Speaker talks
    </li>
  </ol>
</div>

{% elif not flagcfpclosed %}

We will announce the CFP dates soon.

{% endif %}

## Conference goals

Write the Docs conferences are our opportunity to get together to explore and celebrate the craft of documentation in a positive, inclusive environment. **Our goal is to give documentarians a chance to connect and learn from each other.**

Between the talks on stage, the discussions in the Unconference, the collaboration on Community Day and other conversations, 100% of the content for our conferences comes from our community! Your perspective on what makes good docs is what this conference is all about. You'll have the chance to compare notes on what's happening in the industry, dig into questions of convention and good practice, and generally nerd out about all the things we love about documentation.

## Writing your proposal

Make sure you read this entire page before putting your proposal together so we can help set you up for success. Resist the urge to keep your main points a surprise! Instead, highlight them for the selection committee, so we know what you're going to talk about and how you're going to fill your 30 minutes onstage. It's much easier to accept a talk when we know what it's going to entail.

:::{note}
Both the **title** and **abstract** of each talk appear in the conference schedule.
:::

### Title

This is your chance to make a great first impression on both the selection committee and the audience! Keep it simple, memorable, and appropriate. It can be tempting to write something shocking to get people's attention, but make sure you keep it friendly for a broad audience.

### Abstract

It should be publication ready, although conference staff might edit it for brevity and consistency.

Include a brief story, typically two to four paragraphs, describing your personal work experience with the topic. Write to appeal to our audience of documentarians. We work hard to include talks that are well suited to our audience.

Include a list of takeaways that our audience can learn from your talk, such as:

- Lessons the audience can apply in their own work
- Ideas the audience should research further

Avoid walls of text. The ideal length for an abstract is between 100 and 300 words.

### Who and why

Use this section to show the *selection committee* that you understand and empathize with your audience. Help them think: "Oh yes, this talk could help me when I do X in my work!"

Answer the questions:

- [Who is this talk for?](who_portland_2027)
- [Why is this helpful, applicable, important?](why_portland_2027)

(who_portland_2027)=
### Who is this talk for?

Our audience creates documentation primarily for software. Given the variety of tools used for software documentation, we rarely accept talks that focus on a specific software tool or set of tools. If a talk does include tools, you should also discuss the wider context, applications, and implications of implementing the tools.

Our audience goes beyond the technical writing community. Here’s a typical demographic distribution of people who attend our conferences:

- Technical Writers (60%)
- Developers (10%)
- Support Staff (10%)
- Managers (10%)
- Community Contributors, Enthusiasts, & Other Folks (10%)

(why_portland_2027)=
### Why is this helpful, applicable, important?

Share specifics about the content of your talk that will give us a better sense of its depth. These spoilers are for the *selection committee only* and won’t be shared publicly, but will help us ensure your session is a good fit.

Please include:

- Specific examples, case studies, or methodologies that you'll cover in your talk.
- In-depth explanations of technical processes or workflows.
- Key takeaways that you'll explore in detail, including any particular challenges or outcomes you’ll be addressing.
- Anything else that will give the selection committee a better understanding of the content you’ll be presenting.

We’d love to see how your talk will deliver real value to our audience. The more specific you can be about your content here, the better we’ll be able to assess whether it will resonate with our attendees.

### Other information

Based on your background, use this section to describe your qualifications to the selection committee, especially including community activities.

## Unsure about speaking?

Don't worry too much about whether we will accept your talk proposal. We encourage you to submit it anyway! You may be unsure if your topic is a good fit, whether you have enough speaking experience, or if someone else might give a better talk on your topic, but that does not mean you don't have valuable and awesome insights to share.

If you need a hand preparing or honing your talk proposal, there are lots of good places to start:

- **Community mentorship** – We have an ever-growing pool of previous Write the Docs speakers, many of whom are happy to be a second pair of eyes on talk proposals. If you're interested in working with a past speaker, let us know at {{ shortcode }}@writethedocs.org!
- **Meetup brainstorming** – For some in-person workshopping, check in on your [local meetup group](https://www.writethedocs.org/meetups/) and see if they have a talk brainstorming session on their calendar. If they don't... ask if they're planning one!
- **Slack hivemind** – You can also hit up the hivemind directly on the Write the Docs Slack, any time of day! (If you're not registered yet, you can at <https://www.writethedocs.org/slack/>.)

## Selection process

We have a small panel of proposal reviewers. We ensure that the diversity in the panel reflects who we aim to have as speakers. Proposals are rated on a scale of five, after which we meet and discuss the top-rated submissions in detail. To actively promote diversity, we choose not to review talks anonymously, allowing us to intentionally balance various perspectives and backgrounds.

### Who we're looking for

The short description here is "if you care about documentation and have something to say about it, we want you to speak"! That said, here are some things the selection committee keeps in mind when we're selecting speakers:

- **Diverse group of speakers**
  We welcome first-time speakers, industry experts, and everyone in between. We especially welcome talks from underrepresented groups within the tech community. We want to hear a variety of viewpoints, so we limit speakers to two talks in any four year period at each location.
- **Single-speaker talks**
  We prefer talks *presented* by one *single speaker*. If you're planning to submit with a co-speaker, please let us know why, and take note that it will affect the chances of your talk being selected. You are of course welcome to write the talk with other people, if only one person is presenting.
- **Mix of roles and perspectives**
  Talks from the scientific community, fiction writers, system administrators, and support staff – as well as technical writers and software developers – all are valuable to our attendees.

### What we’re looking for

- **Broad topics**
  The focus of Write the Docs is software documentation, and we actively seek talks that address a wide range of related subjects, at various levels of expertise. Documentation perspectives from other fields are welcome, as are topics from adjacent fields!
- **Practicality and positivity**
  We prefer talks backed by experience and experimentation to talks about theory, and we definitely don't like talks that bad-mouth technologies or approaches. Don't tell us why you hate something – tell us how you overcame the problems it was causing.
- **Process over tooling**
  We tend to avoid talks about specific tooling, which often turn into marketing pitches or tutorials. We would much rather hear about process, culture, data, people, or the metaphysical side effects of spending your life thinking about docs.
- **New ideas**
  This isn't a hard and fast rule, but we're more likely to include talks on topics that have not been covered before than talks that have been touched on in multiple recent conferences.
- **Benefit to the community**
  How does your talk help improve the quality of documentation everywhere? Are you trying a new approach? Are you solving a known problem? Have you done the research into how folks have tried to solve your issue before?
- **Audience awareness**
  When crafting talk proposals, remember that you're going to be speaking to a mix of levels of expertise, skill sets, and professions. Your talk doesn't have to be relevant to everyone, but it should be relevant to most people and shouldn't make too many assumptions about what people already know. If you are making assumptions about what your audience knows, state them up front explicitly.

Check out topics that might be related to your talk from previous years:

- [Portland {{year-1}}](https://www.writethedocs.org/conf/portland/{{year-1}}/speakers/)
- [Berlin {{year-1}}](https://www.writethedocs.org/conf/berlin/{{year-1}}/speakers/)
- [Portland {{year-2}}](https://www.writethedocs.org/conf/portland/{{year-2}}/speakers/)
- [Berlin {{year-2}}](https://www.writethedocs.org/conf/berlin/{{year-2}}/speakers/)

### AI

We're excited to have great AI-related talks on the programme, but cap the number of talks that focus on AI, to leave space for other topics. While AI is a subject in our community and therefore also at our conferences, we get a huge number of AI proposals. The challenge with those proposals is that the review team aims to select talks that can provide lasting value, but that is inherently difficult with rapidly developing technology. Additionally, we feel we have a responsibility to balance talking about the potential of AI with the very real ethical and environmental concerns that come with it.

For these reasons, submitting about an AI topic without showing us that you have considered these concerns might reduce your chances of being accepted. Conversely, demonstrating a community-centred attitude can help your chances if you choose to submit a talk about AI.


{% if flagcfp %}

## Speaker benefits

- Opportunity to share your views and perspectives with the community!
- Waived attendance fee. If you already have a ticket, we will of course refund it - just drop us an email at [{{email}}](mailto:{{email}}).
- Supplemental financial support for travel, accommodations, or other costs. If speaking incurs any costs that are difficult for you to cover, [contact us](mailto:{{email}}) and we'll do our best to help out.

## Speaker logistics

Both in-person and pre-recorded talks are 30 minutes long, and in-person talks are followed by a few minutes of moderated Q&A immediately after the presentation.

- We'll accept a **maximum of two** pre-recorded talks, which will need to be uploaded around one month before the conference. Because there are only two slots, submitting a remote proposal does reduce the likelihood of your talk being accepted.
- All other talks will be delivered **in-person, on-stage, live in {{city}}**.

All Speakers must read, understand, and agree to our [Code of Conduct](/code-of-conduct/). All talks and slides must follow our Code of Conduct. If you are unsure about any aspect of this, please ask us for clarification.

## Submit your proposal

Submit your proposal at [{{ cfp.url }}]({{ cfp.url }}). You'll need to sign up for a Pretalx account, unless you already have one from a previous conference.

```{button-link} {{ cfp.url }}
:year: {{ year }}
Submit your proposal
```

You'll be able to edit your proposal up until the submission deadline. Please be considerate of our reviewers when making changes to talks you've already submitted.

{% endif %}

## Questions?

Email any questions about this process to us at [{{email}}](mailto:{{email}}).
