# Curriculum

One Markdown file per section of the book, ready to teach from. Each unit has:

- **Key points:** the section's rules in plain English.
- **Examples from the book:** French sentences copied from the book, with English.
- **Lesson plan (50 minutes):** the [lesson template](lesson-template.md) filled in for that topic.
- **Quick quiz** and **Answers:** fill-in-the-blank items made from book sentences. Use them as the next day's opening quiz and as the exit assignment.

## Checked against the book

Every French sentence a unit puts in front of students comes from the book. Run

```
python3 scripts/check_curriculum.py
```

It fails if an example, or a quiz item with its answer filled in, does not appear in the unit's source section under `sections/`. Where a scanned sentence had a typo that a unit corrects, the line keeps the scanned text in an `<!-- ocr-fix: ... -->` comment so the change stays visible. The English and the key points are written for these units and are not checked by the script.

## Suggested order

The book is arranged alphabetically. This is one teaching order, simplest topics first; change it freely.

1. [Subject Pronouns](units/42-subject-pronouns.md)
2. [Present Tense](units/35-present-tense.md)
3. [Articles](units/03-articles.md)
4. [Adjectives](units/01-adjectives.md)
5. [Jours de la Semaine](units/20-jours-de-la-semaine.md)
6. [Months of the Year](units/23-months-of-the-year.md)
7. [Seasons](units/41-seasons.md)
8. [Ordinal Numbers](units/26-ordinal-numbers.md)
9. [Language & Nationality](units/21-language-nationality.md)
10. [Jouer à / Jouer de](units/19-jouer-a-jouer-de.md)
11. [C'est vs. Il est](units/04-c-est-vs-il-est.md)
12. [Possessive Adjectives](units/31-possessive-adjectives.md)
13. [Demonstrative Adjectives](units/07-demonstrative-adjectives.md)
14. [Question Formation](units/37-question-formation.md)
15. [Interrogative Adjectives](units/17-interrogative-adjectives.md)
16. [Interrogative Pronouns](units/18-interrogative-pronouns.md)
17. [Negative Expressions](units/24-negative-expressions.md)
18. [Quantitative Expressions](units/36-quantitative-expressions.md)
19. [Prepositions of Place](units/32-prepositions-of-place.md)
20. [Prepositions with Geographical Locations](units/33-prepositions-with-geographical-locations.md)
21. [Imperative](units/13-imperative.md)
22. [Idiomatic Expressions](units/12-idiomatic-expressions.md)
23. [Savoir & Connaître](units/40-savoir-connaitre.md)
24. [Adverbs](units/02-adverbs.md)
25. [Comparative and Superlative](units/05-comparative-and-superlative.md)
26. [Passé Composé](units/27-passe-compose.md)
27. [Imperfect](units/14-imperfect.md)
28. [Reflexive / Reciprocal Verbs](units/38-reflexive-reciprocal-verbs.md)
29. [Object Pronouns](units/25-object-pronouns.md)
30. [Devoir](units/08-devoir.md)
31. [Future](units/10-future.md)
32. [Future Perfect](units/11-future-perfect.md)
33. [Conditional (Present)](units/06-conditional-present.md)
34. [Pluperfect](units/30-pluperfect.md)
35. [Infinitives Preceded by Prepositions](units/16-infinitives-preceded-by-prepositions.md)
36. [Relative Pronouns](units/39-relative-pronouns.md)
37. [Present Participle](units/34-present-participle.md)
38. [Faire Causative Construction](units/09-faire-causative-construction.md)
39. [Indirect Discourse](units/15-indirect-discourse.md)
40. [Passive Voice](units/28-passive-voice.md)
41. [Subjunctive](units/43-subjunctive.md)
42. [Past Subjunctive](units/29-past-subjunctive.md)
43. [Literary Tenses](units/22-literary-tenses.md)

## All units, in book order

| Unit | Book section |
| :---- | :---- |
| [Adjectives](units/01-adjectives.md) | [01-adjectives](../sections/01-adjectives.md) |
| [Adverbs](units/02-adverbs.md) | [02-adverbs](../sections/02-adverbs.md) |
| [Articles](units/03-articles.md) | [03-articles](../sections/03-articles.md) |
| [C'est vs. Il est](units/04-c-est-vs-il-est.md) | [04-c-est-vs-il-est](../sections/04-c-est-vs-il-est.md) |
| [Comparative and Superlative](units/05-comparative-and-superlative.md) | [05-comparative-and-superlative](../sections/05-comparative-and-superlative.md) |
| [Conditional (Present)](units/06-conditional-present.md) | [06-conditional-present](../sections/06-conditional-present.md) |
| [Demonstrative Adjectives](units/07-demonstrative-adjectives.md) | [07-demonstrative-adjectives](../sections/07-demonstrative-adjectives.md) |
| [Devoir](units/08-devoir.md) | [08-devoir](../sections/08-devoir.md) |
| [Faire Causative Construction](units/09-faire-causative-construction.md) | [09-faire-causative-construction](../sections/09-faire-causative-construction.md) |
| [Future](units/10-future.md) | [10-future](../sections/10-future.md) |
| [Future Perfect](units/11-future-perfect.md) | [11-future-perfect](../sections/11-future-perfect.md) |
| [Idiomatic Expressions](units/12-idiomatic-expressions.md) | [12-idiomatic-expressions](../sections/12-idiomatic-expressions.md) |
| [Imperative](units/13-imperative.md) | [13-imperative](../sections/13-imperative.md) |
| [Imperfect](units/14-imperfect.md) | [14-imperfect](../sections/14-imperfect.md) |
| [Indirect Discourse](units/15-indirect-discourse.md) | [15-indirect-discourse](../sections/15-indirect-discourse.md) |
| [Infinitives Preceded by Prepositions](units/16-infinitives-preceded-by-prepositions.md) | [16-infinitives-preceded-by-prepositions](../sections/16-infinitives-preceded-by-prepositions.md) |
| [Interrogative Adjectives](units/17-interrogative-adjectives.md) | [17-interrogative-adjectives](../sections/17-interrogative-adjectives.md) |
| [Interrogative Pronouns](units/18-interrogative-pronouns.md) | [18-interrogative-pronouns](../sections/18-interrogative-pronouns.md) |
| [Jouer à / Jouer de](units/19-jouer-a-jouer-de.md) | [19-jouer-a-jouer-de](../sections/19-jouer-a-jouer-de.md) |
| [Jours de la Semaine](units/20-jours-de-la-semaine.md) | [20-jours-de-la-semaine](../sections/20-jours-de-la-semaine.md) |
| [Language & Nationality](units/21-language-nationality.md) | [21-language-nationality](../sections/21-language-nationality.md) |
| [Literary Tenses](units/22-literary-tenses.md) | [22-literary-tenses](../sections/22-literary-tenses.md) |
| [Months of the Year](units/23-months-of-the-year.md) | [23-months-of-the-year](../sections/23-months-of-the-year.md) |
| [Negative Expressions](units/24-negative-expressions.md) | [24-negative-expressions](../sections/24-negative-expressions.md) |
| [Object Pronouns](units/25-object-pronouns.md) | [25-object-pronouns](../sections/25-object-pronouns.md) |
| [Ordinal Numbers](units/26-ordinal-numbers.md) | [26-ordinal-numbers](../sections/26-ordinal-numbers.md) |
| [Passé Composé](units/27-passe-compose.md) | [27-passe-compose](../sections/27-passe-compose.md) |
| [Passive Voice](units/28-passive-voice.md) | [28-passive-voice](../sections/28-passive-voice.md) |
| [Past Subjunctive](units/29-past-subjunctive.md) | [29-past-subjunctive](../sections/29-past-subjunctive.md) |
| [Pluperfect](units/30-pluperfect.md) | [30-pluperfect](../sections/30-pluperfect.md) |
| [Possessive Adjectives](units/31-possessive-adjectives.md) | [31-possessive-adjectives](../sections/31-possessive-adjectives.md) |
| [Prepositions of Place](units/32-prepositions-of-place.md) | [32-prepositions-of-place](../sections/32-prepositions-of-place.md) |
| [Prepositions with Geographical Locations](units/33-prepositions-with-geographical-locations.md) | [33-prepositions-with-geographical-locations](../sections/33-prepositions-with-geographical-locations.md) |
| [Present Participle](units/34-present-participle.md) | [34-present-participle](../sections/34-present-participle.md) |
| [Present Tense](units/35-present-tense.md) | [35-present-tense](../sections/35-present-tense.md) |
| [Quantitative Expressions](units/36-quantitative-expressions.md) | [36-quantitative-expressions](../sections/36-quantitative-expressions.md) |
| [Question Formation](units/37-question-formation.md) | [37-question-formation](../sections/37-question-formation.md) |
| [Reflexive / Reciprocal Verbs](units/38-reflexive-reciprocal-verbs.md) | [38-reflexive-reciprocal-verbs](../sections/38-reflexive-reciprocal-verbs.md) |
| [Relative Pronouns](units/39-relative-pronouns.md) | [39-relative-pronouns](../sections/39-relative-pronouns.md) |
| [Savoir & Connaître](units/40-savoir-connaitre.md) | [40-savoir-connaitre](../sections/40-savoir-connaitre.md) |
| [Seasons](units/41-seasons.md) | [41-seasons](../sections/41-seasons.md) |
| [Subject Pronouns](units/42-subject-pronouns.md) | [42-subject-pronouns](../sections/42-subject-pronouns.md) |
| [Subjunctive](units/43-subjunctive.md) | [43-subjunctive](../sections/43-subjunctive.md) |

## Reading it from a program

`index.json` in this folder lists every unit's `id`, `title`, `path` and `source`.
