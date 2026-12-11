{#- A sponsor's logo and credit line on a conference event page. Set
    `sponsor` (from sponsors|find_sponsor) and `sponsored`, the start of
    the credit line such as "The Unconference is", then include this. -#}
<p style="text-align: center; margin-top: 1em;">
<a href="{{ sponsor.link }}" style="border-bottom: none;"><img src="{{ sponsor.name|sponsor_photo }}" alt="{{ sponsor.brand }}" style="max-width: 250px;"></a>
</p>

*{{ sponsored }} sponsored by [{{ sponsor.brand }}]({{ sponsor.link }}).*
