class Solution {
public:
    int uniquePaths(int m, int n) {
        int row[100];
        int next[100];
        for (int i = 0; i < n; i++) row[i] = 1;
        for (int i = m - 2; i >= 0; i--) {
            next[n - 1] = 1;
            for(int j = n - 2; j >= 0; j--) next[j] = next[j + 1] + row[j];
            for(int j = 0; j < n; j++) {
                row[j] = next[j];
                next[j] = 0;
            }
        }

        return row[0];
    }
};