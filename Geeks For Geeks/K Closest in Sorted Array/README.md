# K Closest in Sorted Array

- Platform: GeeksforGeeks
- Language: Java
- Difficulty: Medium
- Topics: Amazon, OYO Rooms, Arrays, Binary Search, STL, Priority Queue
- Runtime: 1.08 s
- Memory: N/A
- Problem URL: https://www.geeksforgeeks.org/problems/k-closest-elements3619/1
- Synced: 2026-12-17T05:59:04.824Z

## Problem Description

<p data-start="0" data-end="183"><span style="font-size: 18.6667px;">Given a sorted array <strong>arr[]</strong> of unique integers, an integer <strong>k</strong>, and a target value <strong>x</strong>. Return exactly k elements from the array closest to x, excluding x if it exists.</span></p><p data-start="0" data-end="183"><span style="font-size: 18.6667px;">An element a is closer to x than b if:</span></p><ul><li data-start="0" data-end="183"><span style="font-size: 18.6667px;">|a - x| &lt; |b - x|, or</span></li><li data-start="0" data-end="183"><span style="font-size: 18.6667px;">|a - x| == |b - x| and a &gt; b (i.e., prefer the larger element if tied)</span></li></ul><p data-start="0" data-end="183"><span style="font-size: 18.6667px;">Return the k closest elements in order of closeness.</span></p><p><span style="font-size: 18px;"><strong>Examples:</strong></span></p><pre><span style="font-size: 18px;"><strong>Input: </strong>arr[] = [1, 3, 4, 10, 12], k = 2, x = 4 <strong>Output:</strong> [3, 1] <strong>Explanation:</strong> 4 is excluded from the consideration.<br />The closest element to 4 is 3 with a distance of 1.<br />The next closest element is 1 with a distance of 3.</span></pre><pre><span style="font-size: 18px;"><strong>Input: </strong>arr[] = [10, 20, 30, 40, 50], k = 3, x = 25 <strong>Output:</strong> [30, 20, 40] <strong>Explanation:</strong> </span><span style="font-size: 18px;">First closest element to 25 is 30, since 30 &gt; 20. Second closest element to 25 is 20. Third closest element to 25 is 40.</span></pre>

## Explanation

This solution was accepted on GeeksforGeeks using Java. The detected topics are Amazon, OYO Rooms, Arrays, Binary Search, STL, Priority Queue. Review the synced source file for the implementation details.
