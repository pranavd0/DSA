/*
 * Platform: GeeksforGeeks
 * Problem: Reverse a Doubly Linked List
 * URL: https://www.geeksforgeeks.org/problems/reverse-a-doubly-linked-list/1
 * Language: C++
 * Difficulty: Easy
 * Topics: D-E-Shaw, Adobe, NPCI, Doubly Linked List
 * Runtime: 0.13 s
 * Memory: N/A
 * Synced: 2026-12-09T06:06:16.905Z
 */

/* Structure of Doubly Linked List Node
class Node {
  public:
    int data;
    Node *next;
    Node *prev;

    Node(int val) {
        data = val;
        next = nullptr;
        prev = nullptr;
    }
};

*/
class Solution {
  public:
    Node *reverse(Node *head) {
        // code here
        if(head==NULL || head->next==NULL)
        {
            return head;
        }
        
        Node *dummy = head->next;
        Node *Prev = NULL;
        Node *curr = head;
        
        curr->prev=dummy;
        curr->next=NULL;
        
        while(dummy!=NULL)
        {
            Prev=curr;
            curr=dummy;
            dummy=dummy->next;
            curr->next=Prev;
            curr->prev=dummy;
        }
        
        return curr;
    }
};
