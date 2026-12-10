/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
private:
    bool isValidBSTHelper(TreeNode* root, int currMin, int currMax) {
        if (!root) return true;
        if (root->val <= currMin || root->val >= currMax) return false;

        return isValidBSTHelper(root->left, currMin, std::min(root->val, currMax)) && isValidBSTHelper(root->right, std::max(root->val, currMin), currMax);
    }
public:
    bool isValidBST(TreeNode* root) {
        return isValidBSTHelper(root, INT_MIN, INT_MAX);
    }
};
