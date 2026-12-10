/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    void reorderList(ListNode* head) {
        if (!head || !head->next) return;

        ListNode* slow {head};
        ListNode* fast {head};
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }

        ListNode* reverse = nullptr;
        ListNode* curr = slow->next;
        slow->next = nullptr;
        while (curr) {
            ListNode* next = curr->next;
            curr->next = reverse;
            reverse = curr;
            curr = next;
        }

        ListNode* temp {head};
        while (reverse) {
            ListNode* l1Next = temp->next;
            ListNode* l2Next = reverse->next;
            temp->next = reverse;
            reverse->next = l1Next;
            temp = l1Next;
            reverse = l2Next;
        }
    }
};
