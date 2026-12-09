---
template: {{year}}/generic.html
og:image: _static/conf/images/headers/{{shortcode}}-{{year}}-opengraph.jpg
banner: _static/conf/images/headers/2026/hike.jpg
---

# Hike & Urban Walk

Every year, we have a conference hike that kicks off the unofficial beginning of the conference. It has become a fantastic tradition and is a wonderful way to gather and meet people the day before the conference begins. Last year, we added an urban walk and are excited to bring this back.

- **Forest Park and Hoyt Arboretum hike:** A 5-mile uphill hike through the forest.
- **Urban walk:** A shorter 1.5-2 mile walk through the International Rose Test Garden, ending at Powell's Books.

Both are free, but please register so that we can confirm numbers and contact you in advance with day-of weather and logistics information.

## Hike
We will be hiking in the amazing [Forest Park](https://forestparkconservancy.org/), the largest urban forested park in the country. It is conveniently located in Northwest Portland, and has a beautiful walk along a creek. 

**The hike is around 5 miles long with 1,200 feet of elevation gain and is classified as a moderate hike. We’ll be going nice and slow so people can appreciate the views and forest.**

It's rained on us in the past, but we have faith it will be beautiful this year! We will hopefully see Mount Hood at the top :)

### Hike schedule & logistics

- **When:** {{ hike.date }}
- **Cost:** Free, registration required

Details and registration will be announced in the spring.

{% if hike.register_url %}
```{button-link} {{ hike.register_url }}
:year: {{ year }}
Register for the hike
```
{% endif %}

## Urban walk
The urban walk will begin with a tour of the [International Rose Test Garden](https://www.portland.gov/parks/washington-park-international-rose-test-garden) facilitated by the Portland Parks staff. From there, those who wish to continue exploring Portland will walk to [Powell's Books](https://www.powells.com/?srsltid=AfmBOoqGvD1ExMNAQw4tweSt03UvttKdGMwwWBprFH0Eqc7sZvRig7VK). Join us for the full walk or the rose garden tour only. 

The walk from the Rose Garden to Powell's is 1.5 miles long and has 400 feet of elevation gain. Please note that we'll also be walking in the garden and through Powell's books. 

### Urban walk schedule & logistics

- **When:** {{ hike.date }}
- **Length:** 1.5 miles from the Rose Garden to Powell's, with 400 feet of elevation gain
- **Cost:** Free, registration required

Details and registration will be announced in the spring.

{% if hike.walk_register_url %}
```{button-link} {{ hike.walk_register_url }}
:year: {{ year }}
Register for the urban walk
```
{% endif %}

## What to bring

The temperature will likely be in the upper 50s and 60s, with a chance of rain. There is no predicting Portland Spring weather! Please bring:

- **Comfortable shoes** that you are willing to get a bit muddy.
- **Water!** There is water available halfway through the hike.
- **Lightweight rain jacket** - it likely will not be too cold, but it might drizzle on you.
- **High spirits!**

We hope you will join us for one of these pre-conference activities!
