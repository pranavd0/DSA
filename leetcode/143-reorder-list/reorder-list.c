/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
typedef struct ListNode node;

void reorderList(struct ListNode* head) {
    if (head == NULL || head->next == NULL) {
        return;
    }

    node* slow = head;
    node* fast = head;

    while (fast->next != NULL && fast->next->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;
    }

    node* curr = slow->next;
    node* Next = slow->next->next;
    node* prev = NULL;

    slow->next = NULL;
    curr->next = NULL;

    while (Next != NULL) {
        prev = curr;
        curr = Next;
        Next = Next->next;
        curr->next = prev;
    }

    node* thead = head;
    node* temp = head;
    int iCnt = 0;

    while (curr != NULL && thead != NULL) {
        if (iCnt % 2 == 0) {
            temp = thead;
            thead = thead->next;
            temp->next = curr;
        } else {
            temp = curr;
            curr = curr->next;
            temp->next = thead;
        }
        iCnt++;
    }
}
