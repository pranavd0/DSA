/*
 * Platform: GeeksforGeeks
 * Problem: Array to Linked List
 * URL: https://www.geeksforgeeks.org/problems/introduction-to-linked-list/1
 * Language: C++
 * Difficulty: Easy
 * Topics: Linked List
 * Runtime: 0.21 s
 * Memory: N/A
 * Synced: 2026-12-08T04:31:53.938Z
 */

/* Linked List Node Structure
class Node {
public:
    int data;
    Node* next;
    Node(int d) {
        data = d;
        next = nullptr;
    }
};
*/

class Solution {
  public:
    Node* arrayToList(vector<int>& arr) 
    {
        if(arr.size()==0)
        {
            return NULL;
        }
        
        Node *head = new Node(arr[0]);
        Node *curr = head;
        
        for(int iCnt = 1; iCnt < arr.size(); iCnt++)
        {
            Node *newN = new Node(arr[iCnt]);
            curr->next= newN;
            curr = curr->next;  
        }
        
        return head;
    }
};
