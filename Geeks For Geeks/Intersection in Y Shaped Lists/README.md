# Intersection in Y Shaped Lists

- Platform: GeeksforGeeks
- Language: Java
- Difficulty: Medium
- Topics: VMWare, Flipkart, Accolite, Amazon, Microsoft, Snapdeal, D-E-Shaw, FactSet
- Runtime: 0.57 s
- Memory: N/A
- Problem URL: https://www.geeksforgeeks.org/problems/intersection-point-in-y-shapped-linked-lists/1
- Synced: 2026-12-09T06:44:04.347Z

## Problem Description

<p><span style="font-size: 18px;">Given the heads of two non-empty singly linked lists, <strong>head1</strong> and <strong>head2</strong>, return the node where the two linked lists intersect. If the two lists do not intersect, return null.</span></p><p><span style="font-size: 18px;"><strong>Note:</strong> The custom input contains a non-empty singly linked list common. Initially, head1 and head2 do not share any node. The last node of each list is then connected to the head of common, creating an intersection at the first node of common. If common is empty, the two lists do not intersect at all.</span></p><p><strong style="font-size: 18px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;">Examples:</strong></p><pre><span style="font-size: 18px;"><strong>Input: </strong>head1 = 10 -&gt; 15 -&gt; 30, head2 = 3 -&gt; 6 -&gt; 9 -&gt; 15 -&gt; 30 <strong>Output:</strong> 15 <strong>Explanation: </strong>From the image, it is clear that the common part is 15 -&gt; 30, and its starting node is 15.<br /><img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/906399/Web/Other/blobid2_1756127894.webp" width="473" height="137" /><br /></span></pre><pre><span style="font-size: 18px;"><strong>Input: </strong>head1 = 4 -&gt; 1 -&gt; 8 -&gt; 5, head2 = 5 -&gt; 6 -&gt; 1 -&gt; 8 -&gt; 5<br /><strong>Output: </strong>1 <strong>Explanation: </strong>From the image, it is clear that the common part is 1 -&gt; 8 -&gt; 5, and its starting node is 1.<br /><img src="https://media.geeksforgeeks.org/img-practice/prod/addEditProblem/906399/Web/Other/blobid0_1756127732.webp" width="514" height="149" /></span></pre><p><strong style="font-size: 18px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;">Constraints:<br /></strong><span style="font-size: 18px;">2 &le; total number of nodes &le; 2*10<sup>5</sup><br />-10<sup>4</sup> &le; node-&gt;data &le; 10<sup>4</sup><br /></span></p>

## Explanation

This solution was accepted on GeeksforGeeks using Java. The detected topics are VMWare, Flipkart, Accolite, Amazon, Microsoft, Snapdeal, D-E-Shaw, FactSet. Review the synced source file for the implementation details.
