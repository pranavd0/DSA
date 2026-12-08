/*
 * Platform: GeeksforGeeks
 * Problem: Remove duplicates from a sorted DLL
 * URL: https://www.geeksforgeeks.org/problems/remove-duplicates-from-a-sorted-doubly-linked-list/1
 * Language: C++
 * Difficulty: Easy
 * Topics: Linked List
 * Runtime: 0.11 s
 * Memory: N/A
 * Synced: 2026-12-08T05:04:39.453Z
 */

/* Structure of a link list node
class Node {
  public:
    int data;
    Node* next;
    Node* prev;
    Node(int value) {
        data = value;
        next = nullptr;
        prev = nullptr;
    }
};
*/
class Solution {
  public:
    Node* removeDuplicates(Node* headRef) {
        // code here
        if(headRef == NULL || headRef->next == NULL)
        {
            return headRef;
        }
        
        int curr = 0;
        
        curr= headRef->data;
        Node *temp = headRef;
        
        while(temp->next != NULL)
        {
            if(temp->next->data==curr)
            {
                if(temp->next->next == NULL)
                {
                    delete(temp->next);
                    temp->next=NULL;
                    break;
                }
                
                Node* Next = temp->next->next;
                Node* toDel = temp->next;
                temp->next = Next;
                Next->prev = temp;
                delete(toDel);
            }
            else
            {
                temp = temp->next;
                curr= temp->data;
            }
        }
        
        return headRef;
    }
};
