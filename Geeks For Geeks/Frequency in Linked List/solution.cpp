/*
 * Platform: GeeksforGeeks
 * Problem: Frequency in Linked List
 * URL: https://www.geeksforgeeks.org/problems/occurence-of-an-integer-in-a-linked-list/1
 * Language: C++
 * Difficulty: Easy
 * Topics: Linked List
 * Runtime: 0.11 s
 * Memory: N/A
 * Synced: 2026-12-08T05:18:16.709Z
 */

/* Structure of a linked list node
class Node {
  public:
    int data;
    Node* next;
    Node(int val) {
        data = val;
        next = nullptr;
    }
};
*/
class Solution {
  public:
    int count(Node* head, int key) 
    {
        int iCount = 0;
        
        Node* temp = head;
        
        while(temp != NULL)
        {
            if(temp->data == key)
            {
                iCount++;
            }
            temp=temp->next;
        }
        
        return iCount;
        
    }
};
