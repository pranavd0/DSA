# Kth Largest in Stream

- Platform: GeeksforGeeks
- Language: Java
- Difficulty: Medium
- Topics: Flipkart, Amazon, Microsoft, OYO Rooms, Hike, Walmart, Cisco, Adobe
- Runtime: 1.22 s
- Memory: N/A
- Problem URL: https://www.geeksforgeeks.org/problems/kth-largest-element-in-a-stream2220/1
- Synced: 2026-12-17T06:35:23.256Z

## Problem Description

<p><span style="font-size: 14pt;">Given an input stream <strong>arr[] </strong>and a number <strong>k</strong>. Find the K<sup>th</sup> largest element (not <strong>K</strong><sup>th</sup> largest unique element) after insertion of each element in the stream. </span></p><p><span style="font-size: 14pt;">If the K<sup>th</sup> largest element doesn't exist, then answer will be -1 for that insertion.&nbsp; </span></p><p><span style="font-size: 14pt;">Return a list of same size as arr[] where each element represents the Kth largest value after the corresponding insertion.</span></p><p><span style="font-size: 14pt;"><strong>Examples :</strong></span></p><pre><span style="font-size: 14pt;"><strong>Input:</strong> arr[]<strong> </strong>=<strong> </strong>[1, 2, 3, 4, 5, 6], k = 4 <strong>Output: </strong>[-1, -1, -1, 1, 2, 3] <strong>Explanation: </strong></span><span style="font-size: 18px;"><span style="font-size: 14pt;"><span style="font-size: 14pt;"><br /></span></span></span><span style="font-size: 18.6667px; text-wrap-mode: nowrap;">After 1, the steam is [1]. The 4th largest does not exist. Output is -1. After 2, the stream is [1, 2]. The 4th largest does not exist. Output is -1. After 3, the stream is [1, 2, 3]. The 4th largest does not exist. Output is -1. After 4, the stream is [1, 2, 3, 4]. The 4th largest is 1. After 5, the stream is [1, 2, 3, 4, 5]. The 4th largest is 2. After 6, the stream is [1, 2, 3, 4, 5, 6]. The 4th largest is 3.</span></pre><pre><span style="font-size: 14pt;"><strong>Input:</strong> arr[] = [3, 2, 1, 3, 3], k = 2 <strong>Output: </strong>[-1, 2, 2, 3, 3] <strong>Explanation:</strong> After 3, the steam is [3]. Tthe 2nd largest does not exist. Output is -1.<br />After 2, the stream is [3, 2]. The 2nd largest is 2.<br />After 1, the stream is [3, 2, 1]. The 2nd largest is 2.<br />After 3, the stream is [3, 2, 1, 3]. The 2nd largest is 3.<br />After 3, the stream is [3, 2, 1, 3, 3]. The 2nd largest is 3.</span></pre><p><span style="font-size: 18px;"><strong>Constraints:</strong></span><br /><span style="font-size: 18px;">1 &le; k &le; n &le; 10<sup>5</sup><br />1 &le; arr[i] &le; 10<sup>5</sup></span></p>

## Explanation

This solution was accepted on GeeksforGeeks using Java. The detected topics are Flipkart, Amazon, Microsoft, OYO Rooms, Hike, Walmart, Cisco, Adobe. Review the synced source file for the implementation details.
