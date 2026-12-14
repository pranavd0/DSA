# Sort Llinked List of 0s, 1s and 2s

- Platform: GeeksforGeeks
- Language: Java
- Difficulty: Medium
- Topics: Amazon, Microsoft, MakeMyTrip, NPCI, Linked List
- Runtime: 1.85 s
- Memory: N/A
- Problem URL: https://www.geeksforgeeks.org/problems/given-a-linked-list-of-0s-1s-and-2s-sort-it/1
- Synced: 2026-12-14T07:04:29.165Z

## Problem Description

<p><span style="font-size: 14pt;">Given a&nbsp;linked list where nodes can contain values </span><strong style="font-size: 14pt;">0s</strong><span style="font-size: 14pt;">,&nbsp;</span><strong style="font-size: 14pt;">1s,</strong><span style="font-size: 14pt;">&nbsp;and&nbsp;</span><strong style="font-size: 14pt;">2s&nbsp;</strong><span style="font-size: 14pt;">only. Your</span><span style="font-size: 18.6667px;">&nbsp;task is to&nbsp;rearrange&nbsp;the list so that all&nbsp;<strong>0s</strong>&nbsp;appear at the beginning, followed by all&nbsp;<strong>1s</strong>, and all&nbsp;<strong>2s</strong>&nbsp;are placed at the end.</span></p><p><span style="font-size: 14pt;"><strong>Examples:</strong></span></p><pre><span style="font-size: 14pt;"><strong style="font-size: 14pt;">Input: </strong><span style="font-size: 14pt;">head =</span><strong style="font-size: 14pt;"> </strong><span style="font-size: 14pt;">1 &rarr; 2 &rarr; 2 &rarr; 1 &rarr; 2 &rarr; 0 &rarr; 2 &rarr; 2<br /> <img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/908245/Web/Other/blobid0_1756113569.jpg" width="691" height="67" /><br /></span></span><span style="font-size: 14pt;"><strong style="font-size: 14pt;">Output: </strong><span style="font-size: 18.6667px;">0 &rarr; 1 &rarr; 1 &rarr; 2 &rarr; 2 &rarr; 2 &rarr; 2 &rarr; 2<br /></span></span><span style="font-size: 14pt;"><strong style="font-size: 14pt;">Explanation: </strong><span style="font-size: 14pt;">All the 0s are segregated to the left end of the linked list, 2s to the right end of the list, and 1s in between. The final list will be:<br /> <img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/908245/Web/Other/blobid1_1756113598.jpg" width="680" height="66" /></span></span></pre><pre><span style="font-size: 14pt;"><strong>Input: </strong>head = 2 &rarr; 2 &rarr; 0 &rarr; 1<br /> <img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/908245/Web/Other/blobid2_1756113607.jpg" width="457" height="75" /><br /><strong>Output: </strong>0 &rarr; 1 &rarr; 2 &rarr; 2<br /></span><span style="font-size: 14pt;"><strong>Explanation: </strong>After arranging all the 0s, 1s and 2s in the given format, the output will be:<br /> <img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/908245/Web/Other/blobid3_1756113615.jpg" width="457" height="75" /></span></pre>

## Explanation

This solution was accepted on GeeksforGeeks using Java. The detected topics are Amazon, Microsoft, MakeMyTrip, NPCI, Linked List. Review the synced source file for the implementation details.
