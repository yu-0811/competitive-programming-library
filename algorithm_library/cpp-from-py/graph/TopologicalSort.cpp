#include <bits/stdc++.h>
using namespace std;

vector<int> TopologicalSort(int N, const vector<vector<int>>& G) {
    vector<int> sortedVertices, indegree(N + 1, 0);
    for (int v = 1; v <= N; v++)
        for (int v2 : G[v])
            indegree[v2]++;
    for (int v = 1; v <= N; v++)
        if (indegree[v] == 0) sortedVertices.push_back(v);
    for (int i = 0; i < (int)sortedVertices.size(); ++i) {
        for (int u : G[sortedVertices[i]])
            if (--indegree[u] == 0) sortedVertices.push_back(u);
    }
    if ((int)sortedVertices.size() != N) return {};
    return sortedVertices;
}
