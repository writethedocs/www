---
template: {{year}}/generic.html
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
banner: _static/conf/images/photos/unconference-circle-55273867859.jpg
---

# Unconference

The Unconference consists of attendee-driven sessions that provide the opportunity for anyone who is attending the conference to lead, contribute, share ideas, and discuss problems in an organized setting away from the main stage talks. Many attendees consider this one of their favorite aspects of the conference.

The Unconference is a second track: sessions run at the same time as the talks, so throughout the day you can choose whichever you prefer.

## Schedule & logistics

- **When:** {{date.talk_days[0].dotw}}, {{date.talk_days[0].date}} and {{date.talk_days[1].dotw}}, {{date.talk_days[1].date}}, all day
- **Length:** 35-minute sessions
- **Format:** Two separate Unconferences, based on whether you're attending in-person or virtually
  - In-person: 4-6 concurrent sessions
  - Virtual: 1 track
- **Who can take part:** Anyone can lead or attend a session.
- **Cost:** Included in your ticket, in person or virtual
- **Please note:** Unconference sessions are not recorded or streamed.

See the [Schedule](/conf/{{shortcode}}/{{year}}/schedule/) page for exact times.

{% if unconf.url %}
```{button-link} {{ unconf.url }}
:year: {{ year }}
View the Unconference schedule
```
{% endif %}

{% if unconf.sponsor %}
{% set sponsor = sponsors|find_sponsor(unconf.sponsor) %}
### Sponsored by

{% with sponsored = "The Unconference is" %}{% include "include/sponsored-by.md" %}{% endwith %}
{% endif %}

## How it works

<div class="steps">
  <ol class="steps-list">
    <li>
      <img src="/_static/conf/images/photos/git-workshop-55246478478.jpg" alt="">
      <span class="step-number">Step 1</span>
      <h3>Pick a topic</h3>
      <p>Anyone can lead a session: a group discussion, a show and tell, or a short presentation that leads into a discussion.</p>
    </li>
    <li>
      <img src="/_static/conf/images/photos/unconference-board-55266138806.jpg" alt="">
      <span class="step-number">Step 2</span>
      <h3>Sign up</h3>
      <p>Write your session title and name on a sticky note, choose a time slot and table number, and place the note on the large schedule. The schedule is also posted online.</p>
    </li>
    <li>
      <img src="/_static/conf/images/photos/writing-day-laptops-55246770841.jpg" alt="">
      <span class="step-number">Step 3</span>
      <h3>Find the table</h3>
      <p>Sessions take place at tables and focus on small group interaction. There is no stage or slides.</p>
    </li>
    <li>
      <img src="/_static/conf/images/photos/unconference-circle-55273867859.jpg" alt="">
      <span class="step-number">Step 4</span>
      <h3>Talk for 35 minutes</h3>
      <p>Most sessions are 5-12 people. Listen or contribute to the discussion.</p>
    </li>
    <li>
      <img src="/_static/conf/images/photos/roof-deck-chat-55245881952.jpg" alt="">
      <span class="step-number">Step 5</span>
      <h3>Come and go</h3>
      <p>You can join mid-session, and change sessions mid-slot if you like. Just leave politely.</p>
    </li>
    <li>
      <img src="/_static/conf/images/photos/reception-patio-55248833655.jpg" alt="">
      <span class="step-number">Step 6</span>
      <h3>When it's over, it's over</h3>
      <p>Finish early or continue the discussion elsewhere. Virtual attendees follow the same steps in the Venueless platform.</p>
    </li>
  </ol>
</div>

## Virtual Unconference

[Virtual attendees](/conf/{{shortcode}}/{{year}}/virtual/) can join and lead sessions in the virtual Unconference. From the Venueless platform, look for the virtual Unconference track. View [Leading a session](#leading-a-session) below for helpful tips on structuring your Unconference.

**Lead a session:**

- **Sign up in advance:** Monday sessions open one week before the conference, or
- **Sign up during the conference:** Monday and Tuesday sessions are open the entire conference
- Choose a time slot and type your title and name on the schedule

**Attend a virtual session:**

- View the {% if unconf.url %}[virtual Unconference schedule]({{ unconf.url }}){% else %}virtual Unconference schedule{% endif %}
- Join the virtual Unconference track in the Venueless platform

## In-person Unconference

In-person sessions take place at tables and focus on small group interaction. There is no stage or slides at an Unconference session.

**Lead a session:**

- **Sign up in advance:** {% if unconf.url %}[online]({{ unconf.url }}){% else %}online{% endif %}, Monday sessions open one week before the conference, or
- **Sign up during the conference:** Monday and Tuesday sessions are open the entire conference
- Write your session title and name on a sticky note, choose a time slot and table number, and place the note on the large schedule.
- Organizers will update the online schedule regularly during the conference.

**Attend an in-person session:**

- View the {% if unconf.url %}[session schedule]({{ unconf.url }}){% else %}session schedule{% endif %}, posted online and in the Unconference room.
- Find the table and have a seat. You can join mid-session.
- Listen or contribute to the discussion.
- You're welcome to change sessions mid-slot! Please make sure you leave politely.

## Leading a session

**How do I structure my Unconference session?**

- **Group discussion:** Pick a topic and facilitate a discussion
- **The semi-talk:** Use a short presentation to lead into a group discussion on a topic
- **Show and tell:** Share your latest project, a new tool, or anything else that excites you
- **Presentation:** Sessions are meant to be small and inclusive, so a presentation can be a difficult format. You will not have access to a large screen, so you cannot rely on slides. You may present a longer talk, but expect more interaction from others joining the session, and break often for questions and discussion.

These ideas were borrowed from Scott Berkun. Read more of his [post on Unconference sessions](https://scottberkun.com/2006/how-to-run-a-great-unconference-session/).

**Tips to keep in mind:**

- **Good sessions emphasize group participation.** However, if you choose a format that includes a lot of your own ideas or material, be prepared to dial it back and use what you have as a starting point, not as the focal point.
- **Aim to keep your sessions manageably small.** Most sessions are typically 5-12 people. 
     - If your group is larger than this, split it into two groups if possible, reconfigure, or remove tables. Ask Unconference staff/volunteers for assistance. 
     - If you’re leading a session on a popular topic (notably API docs in the past), consider scheduling an early time so there’s the possibility to schedule overflow sessions later in the day, or the following day.
- **Whoever attends are the right people.** You can get great results with 5 or 30 people, and sometimes it’s better to have a smaller, but more engaged group.
- **People may come and go during the session and that’s okay!**
- **Keep an open mind.** Even though the session starts out with a topic, you may end up with a different outcome.
- **Ask Unconference staff/volunteers for support to wrangle logistics.** The room can get crowded especially when a popular topic is scheduled.
- **When it’s over, it’s over.** There are time slots to help organize the sessions but you can finish early or continue the discussion elsewhere.

Enjoy the Unconference!
