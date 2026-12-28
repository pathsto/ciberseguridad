---
original: 153e43b60b4e
---
# Solution: the six-week report

The wrong ones are **2**, **4** and **7**.

## The three wrong ones

**2. The words do not say whether the model is right.** **Evidence:** in week C it failed on 14 of 60, and the sample raises an alert from 8. **Smallest test:** look at the failures column in that row. If the sentence were true, there would be few, as in week A. **Corrected:** “In week C the words did not change much, and the model failed on 14 of 60”. **What was needed:** not using the measure of the inputs to answer a question about the answers.

**4. What helped in one week may not help in another.** **Evidence:** with the same 60 requests from week E, the previous version failed on 15. Rolling back swaps 16 failures for 15. **Smallest test:** compare the last two columns in that row. If the sentence were true, the previous version would have few, as in week C, where it failed on 3. **Corrected:** “In week E neither version works: the new branch's requests have to be set aside, or the model switched off”. **What was needed:** trying the previous version with **that** week's cases.

**7. The higher threshold also silences a good alert.** **Evidence:** in week E the distance was 0.24, less than 0.30, and there were 16 failures. **Smallest test:** apply 0.30 to the distances column. If the sentence were true, weeks C and E, the ones with many failures, would raise an alert, and none does. **Corrected:** “With 0.30 the one in week B would not have gone off, and neither would the one in week E”. **What was needed:** counting what is lost when you raise a threshold, and not only which nuisance is avoided.

## The right ones

- **1** is right: 0.27 goes past 0.20, and 4 does not reach 8.
- **3** is right: 3 against 14, with the same requests. It says it is a good reason, not that it fixes everything.
- **5** is right: 0.24 and 16 go past their thresholds, and it is 12 of 16.
- **6** is right: the interval reaches 13.7%, and 10% is inside.
- **8** is right: the distance uses how many times each word appears, and nothing else.
- **9** is right: there were 2 and 3 failures. It is also the longest.

3 and 4 propose the same thing, rolling back, and one is right and the other is not: the last column settles it. 2 and 9 talk about weeks in which the words raised no alert; one concludes from that that all went well and the other warns that you cannot.
