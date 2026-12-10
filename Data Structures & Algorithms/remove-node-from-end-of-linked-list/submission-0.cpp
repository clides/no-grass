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
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        int len {0};
        ListNode* temp {head};
        while (temp) {
            ++len;
            temp = temp->next;
        }
        std::cout << len;

        int count {0};
        ListNode* curr = new ListNode();
        curr->next = head;
        ListNode* ans = curr;
        
        while (true) {
            if (count + n == len) {
                curr->next = curr->next->next;
                break;
            }
            curr = curr->next;
            ++count;
        }

        return ans->next;
    }
};
