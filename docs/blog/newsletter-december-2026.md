---
og:image: _static/logo-opengraph.png
---

```{post} December 3, 2026
---
tags: newsletter
author: Aaron Collier
---
```

# Write the Docs Newsletter – December 2026

Greetings, documentarians. Aaron back with the rest of the newsletter team to bring you insights from the Write the Docs community. I hope you are all wrapping up your projects for the year to great success and finding time to spend with people you care about.

A participant in last year's [Salary Survey](https://salary-survey.writethedocs.org/) wrote, "I've been completing this survey for years, but the results for my country are not published, so I'm unable to use them to negotiate anything. Market the survey more, please!" We only publish a median for a country or US state when we have submissions from at least 10 full-time employees there, so the results are only as detailed as the number of people who respond. We'll keep promoting the survey, but we can't reach your local network the way you can: Please help us by sharing the link with your colleagues and any local groups or channels you participate in. It's open until 31 January: https://salary-survey.writethedocs.org/

In conference news, the Australia conference is happening as I write this and I can feel the ideas bubbling around (and see some hints in Slack) all the way over in Europe. If you too are feeling conference envy, we have more coming up next year. The Portland conference has released its [call for papers](/conf/portland/2027/news/announcing-cfp/), so get your ideas in by 28 January.

This month we have articles on communicating what you're doing to your manager, evaluating different documentation sets effectiveness for AI agents, using writing exercises when hiring, and using AI to automate your screenshot-taking process. I hope that you find something useful, that you have a wonderful close to the year, and that you come into 2027 full of energy to tackle documentation. The newsletter will be back again in February.

## Communicating your work to managers

A thread in [#career-advice](https://writethedocs.slack.com/archives/C6ADX1YVA) discussed how documentarians can make their work visible to a manager. Often, the issue is not about detail, but how to provide information in a form the manager can understand. Visibility to a manager is different from content you create: a manager may need evidence of your workload and not the actual work itself. 

Jira, meeting notes, Slack threads, agendas, and recordings may document your work, but if your manager can't access them, pointing to them won't help. Don't assume that because information exists somewhere, your manager has the context or the time to find and interpret it. Also, private Slack channels, multiple reporting structures, different teams, time zones, and organizational politics can make visibility difficult.

Some suggested reporting methods include:

- **Create a status summary**: Indicate accomplishments, work-in-progress, major issues and interactions, decisions that affect your workload, and any needs your manager has to address.
- **Maintain a shared manager document**: Create an on-going record rather than relying on DMs, meeting notes, or memory. 
- **Keep a running list of open work**: Update individual items as needed rather than reconstructing everything later. 
- **Use summaries rather than forwarding everything**: A summary converts activities into something a manager can use. But, when appropriate, create a paper trail by forwarding (or cc-ing) email messages that can establish who was asked to do what and what response was received. 
- **Make constraints visible**: If you cannot perform an action, document what you did, why it didn’t work, and suggest alternatives.

Your manager may be part of a different culture than you with different requirements for accountability, other metrics, distinct legal restrictions, and so forth. Translate your work to meet your manager's information needs. (For guidance, see this [Workbaby article](https://www.workbaby.com/p/execs-dont-hate-detail-they-hate).) Don't make your manager search around to figure out what you did. Provide enough information for your manager to understand the situation, trust the status, make necessary decisions, and find any supporting evidence if necessary.

See more Write the Docs resources about [working with other roles](/topics/#working-with-other-roles).

## Testing how much documentation helps AI agents

You may have written some resources to make it easier for people to get AI agents to successfully interact with your product. This might include example requests and responses and also skills. And you might be curious about whether such documentation has any effect. Does an AI agent perform differently when given various resources?

If this describes you, you would relate to a recent topic in [#ai](https://writethedocs.slack.com/archives/C1NEAD7D4) where one person was searching for potential frameworks or other existing work to help them set up tests. They were looking to evaluate especially the accuracy and efficiency (token use) of agent responses and wanted to see if it changed if they gave an agent different combinations of resources.

Most people reported the most success writing their own scripts. They emphasized that, for them, the evaluations needed a deterministic process – it was fine to hand off results to LLMs to judge, but they needed assurance that the tests would run the same way every time. Having tests they could run reliably saved them a lot of time they'd previously spent testing manually.

The main work came from defining what tasks to test against (such as specific questions to answer or trying to accomplish something specific with an API) and defining the "ground truth", meaning answers or responses that you know are true in advance to test against. Then you can change your docs or change what docs you share with an agent/model and test how much the answers change.

Other people mentioned tools such as [InspectAI](https://inspect.aisi.org.uk/) and [Harbor](https://www.harborframework.com/) for evaluation, with such tools able to provide information about the steps agents took, not just the end result. Some still stuck with custom scripts because it enabled them to customize the tests to their specific needs.

The available tools in this space change quickly, so whatever you choose, make sure to take the time to set up tasks you can reuse to test with whatever tool you happen to be using.

See more Write the Docs resources about [measuring docs success](/topics/#measuring-docs-success) and [AI and LLMs](/topics/#ai-and-llms).

## Using writing exercises when hiring 

Are writing tests good tools for hiring technical writers? Writing exercises can reveal information about a candidate beyond what a résumé or portfolio may indicate. A test can reveal how someone thinks, writes, edits, follows instructions, researches, and exercises judgment. 

Assignments can use an unrelated process or a moderately technical, but relevant topic without asking candidates to perform actual company work. Some people have used a limited part of existing documentation as a basis for an editing test or for analysis. Take-home tests should be clearly scoped and obviously not free consulting. (See [Extreme take home tests](/blog/newsletter-june-2023/#extreme-take-home-tests).) You may need to specify about AI usage. (See [Filtering out AI in hiring tests](/blog/newsletter-may-2025/#filtering-out-ai-in-hiring-tests).) With any test, provide explicit time expectations and clear instructions. 

Advantages of writing tests:

- Allow candidates, during the interview, space to discuss how they approached the assignment or how they would improve what they've written. 
- Give less-experienced candidates an opportunity to demonstrate ability.
- Test the ability to work with a style guide. 

With take-home tests, candidates can:

- Complete an assignment and then in the interview explain what they included, omitted, or changed. 
- Work on their own schedule without the pressure of a interview. 
- Think through a task and demonstrate results of their usual approach.

With in-house tests, candidates can:

- Establish that they did the test themselves. 
- Use the interviewer as a subject-matter expert to ask questions as they would during an actual documentation task. 
- Review a writing sample with members of the writing team to show that they can edit, explain proposed changes, and collaborate with peers. 

The value of a writing test is primarily diagnostic. The focus is on the candidate's process rather than completion. The best tests indicate a candidate's thinking, judgment, editorial reasoning, instruction-following, research skills, and ability to communicate.

See more Write the Docs resources about [hiring](/topics/#hiring).

## Using AI to automate screenshots

Can you use AI tools to automate screenshots for docs? One documentarian was considering this possibility when embarking on a screenshot-heavy assignment and invited the WTD community to share their experiences. AI tools (such as in-browser LLMs) are competent at navigating UIs and grabbing screenshots. But the community indicated that such tools require a certain investment in maintaining a tailored system to reach the desired quality outcome.

Generating a large volume of screenshots manually is a time-consuming process. Some respondents discussed the use of a frontend workshop environment tool to generate screenshots for QA purposes, thereby expediting the process.

AI may simplify the screenshot grabbing process through automation, but there are several challenges that you need to consider.

- Starting state: You need to verify and maintain the state the AI tool starts at. Tools and instructions have to be precisely set for the AI agent to be authenticated and ready.
- Screen resolution fidelity: This needs to be maintained and may require continuous
management.
- Handling changes: The system has to be set to update the screenshots and any pertinent data over time to prevent stale information.
- Translation: The workflow may need to accommodate translation into supporting
languages.
- Changing UIs: Finding the correct UI paths to base the working script on is tedious work.

A respondent shared how pasting screenshots and service manuals into an LLM led to successful results. vLLMs are effective at parsing rich media, while in-browser LLMs also have proven capability to perform well with screenshots.

To aid screenshot capture, respondents suggested an off-the-shelf tool might suffice or one could implement an open-source browser automation tool to support wireframe mode. There was also conversation about gauging the relevancy of UI screenshots and animations in a world where AI delivers products.

Computer/browser use (tools some LLMs use) can also drive screenshot capture. For example, some computer-use plugins allow users to set up a skill which then uses a screenshot tool to capture screen content. The LLM can write a image formatting script that can manipulate the image, thus tying screenshot grabs into the LLM’s language requests.

Overall, AI-assisted screenshots presents itself as a viable option that still requires experimentation and oversight to obtain accurate, up-to-date information conveyed visually to audiences.

See more Write the Docs resources about [screenshots](/topics/#screenshots).

## Write the Docs resources

Write the Docs offers lots of valuable resources related to documentation. See all of the Write the Docs [learning resources](/about/learning-resources/). To discuss any of these ideas or others related to documentation, join the conversation in the [Write the Docs Slack community](/slack/) in one of the many [channels](/slack/#channel-guide).

## Events coming up

- 10 Dec, 18:00 GMT (London, United Kingdom): [Write the Docs London Winter Social](https://www.meetup.com/write-the-docs-london/events/313761624/)
- 11 Dec, 08:30 EST (US East Coast Virtual): [Write the Docs East Coast Virtual Meetup](https://www.meetup.com/write-the-docs-east-coast/events/311760901/)
- 16 Dec, 18:30 PST (San Francisco, USA): [WTD Bay Area Holiday Talks & Community Awards 2026](https://www.meetup.com/write-the-docs-bay-area/events/317425484/)
