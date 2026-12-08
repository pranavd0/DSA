/*
 * Platform: GeeksforGeeks
 * Problem: Delete Alternate Nodes
 * URL: https://www.geeksforgeeks.org/problems/delete-alternate-nodes/1
 * Language: C++
 * Difficulty: Easy
 * Topics: Morgan Stanley, Linked List
 * Runtime: 0.04 s
 * Memory: N/A
 * Synced: 2026-12-08T05:16:07.965Z
 */

/* Structure of Linked List Node
class Node
{
    int data;
    Node *next;

    Node(int x){
        int data = x;
        next = nullptr;
    }
};
*/

class Solution {
  public:
    void deleteAlt(Node *head) 
    {
        if(head == NULL || head->next == NULL)
        {
            return;
        }
        
        int iCnt = 0;
        
        Node* temp = head;
        iCnt = 2;
        
        while(temp->next != NULL)
        {
            
            if(iCnt%2 == 0)
            {
                if(temp->next->next==NULL)
                {
                    Node* toDel = temp->next;
                    temp->next=NULL;
                    delete(toDel);
                    break;
                }
                Node* toDel = temp->next;
                temp->next=temp->next->next;
                delete(toDel);
            }
            else
            {
                temp=temp->next;
            }
            iCnt++;
        }
        
    }
};
