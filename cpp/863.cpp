/**
 * Definition for a binary tree node->
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode(int x) : val(x), left(NULL), right(NULL) {}
 * };
 */
class Solution {
public:
    int getDist(TreeNode* root, TreeNode* target, int* memo, int cur_dist) {
        int local_res;

        if (cur_dist != -1) {
            memo[root->val] = cur_dist;
            if (root->left != nullptr && memo[root->left->val] == -1) {
                memo[root->left->val] = cur_dist + 1;
                getDist(root->left, target, memo, -1);
            }
            if (root->right != nullptr && memo[root->right->val] == -1) {
                memo[root->right->val] = cur_dist + 1;
                getDist(root->right, target, memo, -1);
            }

            return cur_dist;
        }
        else if (memo[root->val] > -1) {
            if (root->left != nullptr && memo[root->left->val] == -1) {
                getDist(root->left, target, memo, memo[root->val] + 1);
            }
            if (root->right != nullptr && memo[root->right->val] == -1) {
                getDist(root->right, target, memo, memo[root->val] + 1);
            }
            return memo[root->val];
        }
        else if(root->left != nullptr && getDist(root->left, target, memo, -1) != -1) {
            local_res = getDist(root->left, target, memo, -1) + 1;
            if (root-> right != nullptr) {
                getDist(root->right, target, memo, local_res + 1);
            }

            memo[root->val] = local_res;
            return local_res;
        }
        else if(root->right != nullptr && getDist(root->right, target, memo, -1) != -1) {
            local_res = getDist(root->right, target, memo, -1) + 1;
            if (root -> left != nullptr) {
                getDist(root->left, target, memo, local_res + 1);
            }

            memo[root->val] = local_res;
            return local_res;
        }
        else {
            return -1;
        }
    }

    vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
        int dist[501];
        for(int i = 0; i < 501; i++) {
            dist[i] = -1;
            if (i == target->val) {
                dist[i] = 0;
            }
        }
        dist[target->val] = 0;
        std::vector<int> res = vector<int>();
        getDist(root, target, dist, -1);

        for(int i = 0; i < 501; i++) {
            if (dist[i] == k) res.push_back(i);
        }

        return res;
    }
};